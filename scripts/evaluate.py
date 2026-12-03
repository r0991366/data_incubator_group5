"""Controlled local evaluation; preserves Florian's historical artifacts. Standard library only."""
import argparse, csv, importlib.util, json, time, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('florian',ROOT/'demo/02_rag/run_rag.py')
f=importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
OUT=ROOT/'presentation/results'
Q10_EXPECTED='Two slides share this title: L5 p.10 says significance tests a real relationship versus random chance, not importance/effect size; L10 p.14 says tiny differences can be significant at large n, not effect size. Give both or ask which one.'
COACH=(ROOT/'demo/03_exam_coach/system_prompt.txt').read_text(encoding='utf-8-sig')
def request(messages, model):
    start=time.perf_counter()
    r=f.post('/api/chat',{'model':model,'stream':False,'messages':messages,'options':{'temperature':0.1,'num_ctx':4096,'num_predict':384,'seed':42}})
    return r,round(time.perf_counter()-start,3)
def main():
    p=argparse.ArgumentParser(); p.add_argument('--model',default='qwen2.5:3b'); p.add_argument('--configs',default='A,B,C,S'); p.add_argument('--runs',type=int,default=1); a=p.parse_args()
    if a.runs < 1 or not set(a.configs.split(',')) <= {'A','B','C','S'}: p.error('Choose A,B,C,S and a positive run count')
    OUT.mkdir(parents=True,exist_ok=True); (OUT/'raw_responses').mkdir(exist_ok=True)
    allrows=[]
    for config in a.configs.split(','):
        retriever=f.Retriever(f.load_chunks(config=='S'),'bm25','nomic-embed-text') if config!='A' else None
        for run in range(1,a.runs+1):
            for q in f.QUESTIONS:
                path=OUT/'raw_responses'/f'{config}_Q{q[0]:02}_{run}.json'
                if path.exists():
                    saved=json.loads(path.read_text(encoding='utf-8'))
                    if saved['model'] != a.model: raise ValueError(f'{path} belongs to another model; archive results before a new model run')
                    allrows.append(saved); continue
                hits=retriever.search(q[2],4) if retriever else []
                user=f.CONTEXT_LINE+'\n\n'+q[2] if config=='A' else f.CONTEXT_LINE+'\n\nCONTEXT:\n'+'\n\n'.join('['+h['source']+']\n'+h['text'] for h in hits)+'\n\nQUESTION: '+q[2]
                messages=([{'role':'system','content':COACH if config=='C' else f.SYSTEM_PROMPT}] if config!='A' else [])+[{'role':'user','content':user}]
                row={'configuration':config,'id':q[0],'question':q[2],'expected':Q10_EXPECTED if q[0]==10 else q[3],'expected_source':q[4],'run':run,'model':a.model,'temperature':0.1,'num_ctx':4096,'num_predict':384,'seed':42,'retriever':'bm25' if retriever else None,'top_k':4 if retriever else 0,'retrieved':hits,'messages':messages,'timestamp_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'review_status':'requires_review'}
                try:
                    response,secs=request(messages,a.model); row.update(answer=response['message']['content'],seconds=secs,ollama_response=response,auto_check=f.auto_score(q,response['message']['content']))
                except Exception as e: row.update(answer='',seconds=None,technical_failure=str(e),auto_check='technical_failure')
                path.write_text(json.dumps(row,indent=2,ensure_ascii=False),encoding='utf-8'); allrows.append(row); print(config,q[0],row['auto_check'],row['seconds'],flush=True)
    (OUT/'results.json').write_text(json.dumps({'methodology':'Fresh conversations. Same model/settings. A no system prompt or documents; B Florian slide-only BM25 RAG; C same retrieval with coach instructions; S supplementary intervention. Automatic checks are provisional, not verified accuracy. No answer key indexed or sent in messages.','rows':allrows},indent=2,ensure_ascii=False),encoding='utf-8')
    with (OUT/'results.csv').open('w',newline='',encoding='utf-8') as out:
        fields=['configuration','id','question','expected','answer','run','model','temperature','num_ctx','num_predict','seed','retriever','top_k','seconds','auto_check','review_status']; w=csv.DictWriter(out,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(allrows)
if __name__=='__main__': main()

"""Run four actual multi-turn coaching cases. Saves full unedited messages and responses."""
import importlib.util,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
s=importlib.util.spec_from_file_location('evaluation',ROOT/'scripts/evaluate.py'); e=importlib.util.module_from_spec(s);s.loader.exec_module(e)
f=e.f
retr=f.Retriever(f.load_chunks(False),'bm25','nomic-embed-text')
cases=[('correct','Quiz me about coefficient of determination.','It is r squared. If r is 0.94 it explains 88.36 percent of variance.'),('partial','Quiz me about correlation versus causation.','Correlation means two things vary together.'),('incorrect','Quiz me about correlation versus causation.','Correlation always proves that one variable causes the other.'),('outside','Quiz me about correlation.','When is my UCLL exam and what percentage is the grade weighting?')]
transcripts=[]
for label,start,attempt in cases:
    path=ROOT/'demo/03_exam_coach'/f'transcript_{label}.json'
    if path.exists(): continue
    hits=retr.search(start,4); context='\n\n'.join('['+h['source']+']\n'+h['text'] for h in hits)
    messages=[{'role':'system','content':e.COACH+'\nCONTEXT:\n'+context},{'role':'user','content':start}]
    result={'case':label,'model':'qwen2.5:3b','retrieved':hits,'generation_settings':{'temperature':0.1,'num_ctx':4096,'num_predict':384,'seed':42},'turns':[],'review_status':'requires_review'}
    try:
        for user in [None,attempt]:
            if user:messages.append({'role':'user','content':user})
            r,secs=e.request(messages,'qwen2.5:3b'); result['turns'].append({'messages':list(messages),'response':r,'seconds':secs});messages.append(r['message'])
    except Exception as exc: result['technical_failure']=str(exc)
    path.write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8');print(label,flush=True)

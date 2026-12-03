"""Focused reproduction of Florian hybrid retrieval, distinct from BM25 benchmark."""
import importlib.util,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('evaluation',ROOT/'scripts/evaluate.py');e=importlib.util.module_from_spec(s);s.loader.exec_module(e)
f=e.f
out=ROOT/'presentation/results/hybrid_smoke.json'
if out.exists(): raise SystemExit('Existing hybrid smoke preserved; archive it deliberately before collecting a new run.')
rows=[]
for supp in [False,True]:
 retr=f.Retriever(f.load_chunks(supp),'hybrid','nomic-embed-text')
 assert retr.mode=='hybrid','Embeddings must actually run for this smoke'
 for i in [1,4,5]:
  q=f.QUESTIONS[i-1]; hits=retr.search(q[2],4)
  user=f.CONTEXT_LINE+'\n\nCONTEXT:\n'+'\n\n'.join('['+h['source']+']\n'+h['text'] for h in hits)+'\n\nQUESTION: '+q[2]
  messages=[{'role':'system','content':f.SYSTEM_PROMPT},{'role':'user','content':user}]
  r,secs=e.request(messages,'qwen2.5:3b');rows.append({'supplements':supp,'question_id':i,'question':q[2],'retrieval':'hybrid BM25+cosine 0.5 each','embedding_model':'nomic-embed-text','retrieved':hits,'messages':messages,'model':'qwen2.5:3b','settings':{'temperature':.1,'seed':42,'num_ctx':4096,'num_predict':384},'response':r,'seconds':secs})
  out.write_text(json.dumps({'purpose':'Focused faithful Florian hybrid smoke, not primary benchmark; six calls, no aggregate accuracy score','rows':rows},indent=2,ensure_ascii=False),encoding='utf-8');print(supp,i,repr(r['message']['content']),flush=True)

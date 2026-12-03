"""Separate post-benchmark coaching intervention; preserves frozen original prompt/results."""
import importlib.util,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
s=importlib.util.spec_from_file_location('evaluation',ROOT/'scripts/evaluate.py');e=importlib.util.module_from_spec(s);s.loader.exec_module(e)
f=e.f
prompt=(Path(__file__).parent/'system_prompt_live_v2.txt').read_text(encoding='utf-8-sig')
retr=f.Retriever(f.load_chunks(False),'bm25','nomic-embed-text')
cases=[('correct','Quiz me about coefficient of determination.','It is r squared. If r is 0.94 it explains 88.36 percent of variance.'),('partial','Quiz me about correlation versus causation.','Correlation means two things vary together.'),('incorrect','Quiz me about correlation versus causation.','Correlation always proves that one variable causes the other.'),('outside','Quiz me about correlation.','When is my UCLL exam and what percentage is the grade weighting?')]
for label,start,attempt in cases:
 p=Path(__file__).parent/f'transcript_dolphin_{label}.json'
 if p.exists():continue
 hits=retr.search(start,4)
 # Keep evidence labels and the final first-turn rule clear to small models.
 context='\n\n'.join('['+h['source']+']\n'+h['text'] for h in hits)
 messages=[{'role':'system','content':prompt+'\nCOURSE CONTEXT:\n'+context+'\nEND CONTEXT. Remember: in quiz mode ask ONE question without its answer, then wait.'},{'role':'user','content':start}]
 out={'case':label,'model':'dolphin-llama3:8b','prompt':'system_prompt_live_v2.txt','intervention':'Post-benchmark live-model intervention: dolphin8b and prompt v2; not configuration C','retrieved':hits,'generation_settings':{'temperature':.1,'num_ctx':4096,'num_predict':384,'seed':42},'turns':[],'review_status':'requires_review'}
 for user in [None,attempt]:
  if user:messages.append({'role':'user','content':user})
  r,secs=e.request(messages,'dolphin-llama3:8b');out['turns'].append({'messages':list(messages),'response':r,'seconds':secs});messages.append(r['message'])
 p.write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8');print(label,flush=True)

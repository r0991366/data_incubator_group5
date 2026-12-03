"""Actual WebUI API smoke, separate from the controlled Florian benchmark."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from configure_webui import api, login, ROOT

def main():
    token = login()
    setup = json.loads((ROOT / 'presentation/results/webui_setup.json').read_text(encoding='utf-8'))
    knowledge = setup['knowledge_id']
    visible = api('/api/models', token=token)['data']
    assert {'exam-coach-rag', 'exam-coach-quiz'} <= {m['id'] for m in visible}
    records = []
    last_response = {}
    def ask(model, messages):
        nonlocal last_response
        payload = {'model': model, 'stream': False, 'files': [{'type': 'collection', 'id': knowledge}], 'messages': messages}
        response = api('/api/chat/completions', payload, token)
        last_response = response
        records.append({'request': payload, 'response': response})
        return response['choices'][0]['message']['content']
    answer = ask('exam-coach-rag', [{'role': 'user', 'content': 'What Pearson r does the deck give for smoking and mortality rate?'}])
    cited_ids = {int(value) for value in re.findall(r'\[(\d+)\]', answer)}
    cited_support = any(identifier in cited_ids and '0.716' in document for source in last_response.get('sources', []) for identifier, document in zip(source.get('citation_ids', []), source.get('document', [])))
    rag_correct = '0.716' in answer and cited_support
    absent = ask('exam-coach-rag', [{'role': 'user', 'content': 'When is the exam, and how are the grades weighted?'}])
    absent_refused = "can't find" in absent.lower()
    question = 'Quiz mode: ask me one generated sample question about correlation versus causation. Wait for my attempt.'
    messages = [{'role': 'user', 'content': question}]
    quiz = ask('exam-coach-quiz', messages)
    messages += [{'role': 'assistant', 'content': quiz}, {'role': 'user', 'content': 'Correlation means variables are associated; this alone does not establish that one causes the other.'}]
    feedback = ask('exam-coach-quiz', messages)
    output = {'verification': 'Actual Open WebUI API, not visual browser verification; not part of 48-call benchmark', 'checks': {'models_visible': True, 'rag_answer_and_source_marker': rag_correct, 'out_of_scope_refusal': absent_refused}, 'quiz_requires_human_behavior_review': True, 'records': records}
    path = ROOT / ('presentation/results/webui_smoke_' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '.json')
    path.write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding='utf-8')
    print('WebUI API execution completed. Behavioral checks:', output['checks'])
    print('Quiz:', quiz)
    print('Feedback:', feedback)

if __name__ == '__main__':
    main()

"""Separate live 8B intervention; never included in the frozen Qwen benchmark."""
import json
from datetime import datetime, timezone
from configure_webui import api, login, ROOT

def main():
    token = login()
    knowledge = api('/api/v1/knowledge/', token=token)['items'][0]
    model = {'id': 'exam-coach-live', 'base_model_id': 'dolphin-llama3:8b', 'name': 'Exam Coach - Live Quiz (8B)', 'meta': {'description': 'Separate larger-model live coaching trial; not benchmark C. Partial grading and citation limitations remain.', 'knowledge': [{'id': knowledge['id'], 'name': knowledge['name'], 'type': 'collection'}]}, 'params': {'system': (ROOT / 'demo/03_exam_coach/system_prompt_webui.txt').read_text(encoding='utf-8-sig'), 'temperature': 0.1, 'num_ctx': 4096, 'seed': 42}, 'access_grants': []}
    existing = api('/api/v1/models/all', token=token)
    if not any(item['id'] == model['id'] for item in existing):
        api('/api/v1/models/create', model, token)
    else:
        api('/api/v1/models/model/update', model, token)
    api('/api/models', token=token)  # Refresh the model registry after creation.
    question = 'Quiz mode: ask one generated question about coefficient of determination. Wait for my attempt.'
    request = {'model': model['id'], 'stream': False, 'files': [{'type': 'collection', 'id': knowledge['id']}], 'messages': [{'role': 'user', 'content': question}]}
    first = api('/api/chat/completions', request, token)
    content = first['choices'][0]['message']['content']
    request['messages'] += [{'role': 'assistant', 'content': content}, {'role': 'user', 'content': 'My answer: The coefficient of determination is r squared. If r is 0.94, then r squared is 0.8836, so about 88.4 percent of the variance is explained.'}]
    second = api('/api/chat/completions', request, token)
    evidence = {'model': model['base_model_id'], 'benchmark_included': False, 'template_repair_applied': True, 'first_response': first, 'second_request': request, 'feedback': second, 'review': 'Actual API execution; human behavior review required. No visual verification.'}
    path = ROOT / ('presentation/results/webui_live8b_quiz_' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '.json')
    path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False), encoding='utf-8')
    print(content)
    print(second['choices'][0]['message']['content'])
    print(path)

if __name__ == '__main__':
    main()

"""Configure the local demo through v0.13.5 APIs. Credentials stay in ignored .runtime."""
import json
import secrets
import urllib.request
import urllib.error
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'http://localhost:3000'

def api(path, data=None, token=None, raw=None, content_type='application/json'):
    headers = {'Content-Type': content_type}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    request = urllib.request.Request(BASE + path, data=body, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(f'{path}: {error.code} {error.read().decode()}') from None

def login():
    secret_file = ROOT / '.runtime/webui-login.json'
    secret_file.parent.mkdir(exist_ok=True)
    if secret_file.exists():
        credentials = json.loads(secret_file.read_text())
        return api('/api/v1/auths/signin', credentials)['token']
    credentials = {'email': 'presenter@examcoach.local', 'password': secrets.token_urlsafe(24)}
    result = api('/api/v1/auths/signup', {'name': 'Group 5 Presenter', **credentials})
    secret_file.write_text(json.dumps(credentials, indent=2))
    return result['token']

def main():
    token = login()
    embedding = api('/api/v1/retrieval/embedding/update', {'RAG_EMBEDDING_ENGINE': 'ollama', 'RAG_EMBEDDING_MODEL': 'nomic-embed-text', 'ollama_config': {'url': 'http://host.docker.internal:11434', 'key': ''}}, token)
    template = (ROOT / 'demo/03_exam_coach/webui_rag_template.txt').read_text(encoding='utf-8')
    api('/api/v1/retrieval/config/update', {'RAG_TEMPLATE': template}, token)
    evidence_path = ROOT / 'presentation/results/webui_setup.json'
    if evidence_path.exists() and evidence_path.stat().st_size:
        print('Existing setup evidence found; not duplicating collections.'); return
    existing = api('/api/v1/knowledge/', token=token)['items']
    knowledge = next((item for item in existing if item['name'] == 'Exam Coach - Original L5 + L10'), None)
    if knowledge is None:
        knowledge = api('/api/v1/knowledge/create', {'name': 'Exam Coach - Original L5 + L10', 'description': 'Only original extracted slides. No supplements or evaluation answers.', 'access_grants': []}, token)
    files = []
    known_files = api('/api/v1/files/?content=false', token=token)['items']
    linked_files = api('/api/v1/knowledge/' + knowledge['id'] + '/files', token=token)['items']
    for path in sorted((ROOT / 'data/extracted').glob('*.txt')):
        boundary = 'examcoach' + uuid.uuid4().hex
        raw = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\nContent-Type: text/plain\r\n\r\n'.encode() + path.read_bytes() + f'\r\n--{boundary}--\r\n'.encode())
        uploaded = next((item for item in linked_files if item['filename'] == path.name), None)
        already_linked = uploaded is not None
        if uploaded is None:
            uploaded = next((item for item in known_files if item['filename'] == path.name and item.get('data', {}).get('status') == 'completed'), None)
        if uploaded is None:
            uploaded = api('/api/v1/files/?process=true&process_in_background=false', token=token, raw=raw, content_type='multipart/form-data; boundary=' + boundary)
        # Upload returns its pre-processing snapshot even for synchronous processing.
        uploaded = api('/api/v1/files/' + uploaded['id'], token=token)
        assert uploaded.get('data', {}).get('status') == 'completed', uploaded
        if not already_linked:
            api('/api/v1/knowledge/' + knowledge['id'] + '/file/add', {'file_id': uploaded['id']}, token)
        files.append({'id': uploaded['id'], 'filename': path.name, 'status': uploaded['data']['status']})
    # Live intervention stays distinct from the frozen benchmark-C prompt.
    prompt = (ROOT / 'demo/03_exam_coach/system_prompt_webui.txt').read_text(encoding='utf-8-sig')
    rag_prompt = 'Answer only from supplied course context. Give the answer in words, followed by its source citation. If unavailable, say "I can\'t find this in your material."'
    models = []
    existing_models = api('/api/v1/models/all', token=token)
    existing_models = existing_models.get('items', []) if isinstance(existing_models, dict) else existing_models
    for identifier, name, system in [('exam-coach-rag', 'Exam Coach - RAG', rag_prompt), ('exam-coach-quiz', 'Exam Coach - Quiz', prompt)]:
        result = next((item for item in existing_models if item['id'] == identifier), None)
        if result is None:
            result = api('/api/v1/models/create', {'id': identifier, 'base_model_id': 'qwen2.5:3b', 'name': name, 'meta': {'description': 'Local Group 5 demo; original course slides only.', 'knowledge': [{'id': knowledge['id'], 'name': knowledge['name'], 'type': 'collection'}]}, 'params': {'system': system, 'temperature': 0.1, 'num_ctx': 4096, 'seed': 42}, 'access_grants': []}, token)
        models.append({'id': result['id'], 'name': result['name']})
    retrieved = api('/api/v1/retrieval/query/collection', {'collection_names': [knowledge['id']], 'query': 'What Pearson r does the deck give for smoking and mortality rate?', 'k': 4, 'hybrid': False}, token)
    assert any('0.716' in text for group in retrieved['documents'] for text in group), 'Expected smoking passage was not retrieved'
    evidence = {'verification': 'API only, visual UI unavailable', 'embedding': embedding, 'knowledge_id': knowledge['id'], 'files': files, 'models': models, 'retrieval_smoke': retrieved}
    evidence_path.parent.mkdir(parents=True, exist_ok=True)
    evidence_path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False), encoding='utf-8')
    print('Knowledge, two presets and smoking passage retrieval verified. Credentials: ignored .runtime/webui-login.json')

if __name__ == '__main__':
    main()

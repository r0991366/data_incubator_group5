"""Read-only service smoke checks; no credentials or private app data exported."""
import json
import urllib.request

def get(url):
    with urllib.request.urlopen(url, timeout=15) as response:
        return json.load(response)

if __name__ == '__main__':
    print('Ollama:', get('http://localhost:11434/api/version'))
    names = [m['name'] for m in get('http://localhost:11434/api/tags')['models']]
    assert 'qwen2.5:3b' in names, 'Missing benchmark chat model'
    print('Models:', ', '.join(names))
    health = get('http://localhost:3000/health')
    assert health.get('status') is True, health
    print('Open WebUI:', health)

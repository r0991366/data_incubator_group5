param([switch]$Stop)
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
if ($Stop) {
    docker compose down
    if ($LASTEXITCODE -ne 0) { throw 'Docker shutdown failed' }
    exit
}
try { $null = Invoke-RestMethod http://localhost:11434/api/version -TimeoutSec 5 }
catch { throw 'Start the installed Ollama app, then rerun this script.' }
docker info --format '{{.ServerVersion}}'
if ($LASTEXITCODE -ne 0) { throw 'Start Docker Desktop and wait for its engine to become ready.' }
docker compose up -d
if ($LASTEXITCODE -ne 0) { throw 'Open WebUI failed to start; inspect docker compose logs.' }
if (Test-Path '.venv-mcp/Scripts/python.exe') {
    $probe = New-Object System.Net.Sockets.TcpClient
    try { $probe.Connect('127.0.0.1', 8765); $mcpRunning = $true }
    catch { $mcpRunning = $false }
    finally { $probe.Dispose() }
    if (-not $mcpRunning) {
        New-Item -ItemType Directory -Force .runtime | Out-Null
        Start-Process -FilePath '.venv-mcp/Scripts/python.exe' -ArgumentList 'demo/04_mcp/server.py --transport streamable-http' -WorkingDirectory (Get-Location).Path -WindowStyle Hidden -RedirectStandardOutput '.runtime/mcp.stdout.log' -RedirectStandardError '.runtime/mcp.stderr.log'
    }
    Write-Host 'Read-only MCP endpoint: http://127.0.0.1:8765/mcp'
}
Write-Host 'Open http://localhost:3000. First startup may take several minutes.'
Write-Host 'Evaluation: python scripts/evaluate.py --help'

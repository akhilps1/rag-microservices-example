$projectPath = Get-Location

$services = @(
    "services.retrieval.server",
    "services.reranker.server",
    "services.llm.server",
    "services.chat.server" 
)

foreach ($service in $services) {
    Start-Process powershell -ArgumentList @(
        "-NoExit",
        "-Command",
        "cd '$projectPath'; .\.venv\Scripts\Activate.ps1; python -m $service"
    )
}

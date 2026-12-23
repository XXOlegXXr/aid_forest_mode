$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    Compress-Archive -Path pack.mcmeta, data -DestinationPath hades_realm.zip -Force
    python normalize.py
    if ($LASTEXITCODE -ne 0) { throw 'ZIP verification failed' }
} finally {
    Pop-Location
}

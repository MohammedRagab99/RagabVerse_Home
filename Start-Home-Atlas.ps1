$atlasPython = 'C:\Users\Mohammed Ragab\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
$atlasScript = Join-Path $PSScriptRoot 'serve-mobile.py'
$atlasProcess = Start-Process -FilePath $atlasPython -ArgumentList ('"' + $atlasScript + '"') -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $PSScriptRoot 'server-output.log') -RedirectStandardError (Join-Path $PSScriptRoot 'server-error.log')
$atlasProcess.Id | Set-Content (Join-Path $PSScriptRoot 'server.pid')
Write-Output 'Home Atlas: http://127.0.0.1:8766/ — phone: use this computer Wi-Fi IP on port 8766.'

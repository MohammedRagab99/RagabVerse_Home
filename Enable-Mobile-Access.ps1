$ErrorActionPreference = 'Stop'
if (-not (Get-NetFirewallRule -Name 'RagabHomeAtlasLAN8766' -ErrorAction SilentlyContinue)) {
New-NetFirewallRule -Name 'RagabHomeAtlasLAN8766' -DisplayName 'Ragab Home Atlas - home LAN only' -Direction Inbound -Action Allow -Protocol TCP -LocalPort 8766 -RemoteAddress 192.168.1.0/24 -LocalAddress 192.168.1.10 -Profile Any -Program 'C:\Users\Mohammed Ragab\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' | Out-Null
}

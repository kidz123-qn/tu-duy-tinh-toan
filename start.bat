@echo off
rem Chay may chu on tap o che do nen roi mo trinh duyet.
rem May chu song doc lap voi cua so nay: dong cua so van hoc tiep duoc. Dung bang stop.bat.
chcp 65001 >nul
cd /d "%~dp0"
python server.py --background %*
if errorlevel 1 (
  echo.
  echo Khong khoi dong duoc. Kiem tra da cai Python 3.10+ va xem data\server.log.
  pause
  exit /b 1
)
timeout /t 4 >nul

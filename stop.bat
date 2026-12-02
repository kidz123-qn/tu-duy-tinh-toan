@echo off
rem Dung may chu on tap dang chay nen.
chcp 65001 >nul
cd /d "%~dp0"
python server.py --stop
timeout /t 3 >nul

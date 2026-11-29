@echo off
cd /d "%~dp0"
echo Open http://127.0.0.1:8769/ in Chrome. Leave this window open.
python serve.py
pause

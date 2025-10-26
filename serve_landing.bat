@echo off
echo Starting Landing Page Server...
echo.
cd ../landing
python -m http.server 8080
pause
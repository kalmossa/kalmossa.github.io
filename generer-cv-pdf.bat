@echo off
rem Regenere assets\cv-elias-lallouet.pdf a partir de cv.html (a lancer apres avoir modifie cv.html)
cd /d "%~dp0"
"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --user-data-dir="%TEMP%\cv-edge-profile" --print-to-pdf="%~dp0assets\cv-elias-lallouet.pdf" "%~dp0cv.html"
echo.
echo CV regenere : assets\cv-elias-lallouet.pdf
pause

@echo off
set count=0
:loop
if %count% GEQ 50 goto end
tasklist /fo csv >> tasks.csv
set /a count+=1
timeout /t 5 >nul
goto loop
:end
echo done
pause

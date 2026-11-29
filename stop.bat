@echo off
title Placement Portal Stopper
color 0C

echo.
echo ======================================================
echo             STOPPING PLACEMENT PORTAL
echo ======================================================
echo.

:: --------------------------------------------------------
:: STOP PYTHON PROCESSES
:: --------------------------------------------------------

echo [1/3] Stopping Flask, Celery Worker and Celery Beat...

taskkill /F /IM python.exe >nul 2>&1

echo [OK] Python Processes Stopped.
echo.

:: --------------------------------------------------------
:: STOP NODE PROCESS
:: --------------------------------------------------------

echo [2/3] Stopping Vue Frontend...

taskkill /F /IM node.exe >nul 2>&1

echo [OK] Frontend Stopped.
echo.

:: --------------------------------------------------------
:: OPTIONAL REDIS STATUS
:: --------------------------------------------------------

echo [3/3] Redis Windows Service is NOT stopped.
echo Redis continues running as a Windows Service.
echo.

echo ======================================================
echo            PROJECT STOPPED SUCCESSFULLY
echo ======================================================
echo.
echo Stopped:
echo   - Flask Backend
echo   - Celery Worker
echo   - Celery Beat
echo   - Vue Frontend
echo.
echo Redis Service is still running.
echo (This is normal and recommended.)
echo.

pause
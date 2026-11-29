@echo off
title Placement Portal Launcher
color 0A

echo.
echo ======================================================
echo            PLACEMENT PORTAL LAUNCHER
echo ======================================================
echo.

:: --------------------------------------------------------
:: PROJECT ROOT
:: --------------------------------------------------------
cd /d "%~dp0"

:: --------------------------------------------------------
:: REDIS CHECK
:: --------------------------------------------------------
echo [1/5] Checking Redis...

if not exist "C:\Program Files\Redis\redis-cli.exe" (
    echo.
    echo [ERROR] redis-cli.exe not found!
    echo Please make sure Redis is installed.
    echo.
    pause
    exit /b
)

"C:\Program Files\Redis\redis-cli.exe" ping

if errorlevel 1 (
    echo.
    echo [ERROR] Redis is NOT running!
    echo Please start the Redis Windows Service first.
    echo.
    pause
    exit /b
)

echo.
echo [OK] Redis is Running.
echo.

:: --------------------------------------------------------
:: FLASK BACKEND
:: --------------------------------------------------------
echo [2/5] Starting Flask Backend...

start "Flask Backend" cmd /k "cd /d "%~dp0backend" && python app.py"

timeout /t 2 >nul

echo [OK] Flask Started.
echo.

:: --------------------------------------------------------
:: CELERY WORKER
:: --------------------------------------------------------
echo [3/5] Starting Celery Worker...

start "Celery Worker" cmd /k "cd /d "%~dp0backend" && celery -A app:celery worker --pool=solo --loglevel=info"

timeout /t 2 >nul

echo [OK] Celery Worker Started.
echo.

:: --------------------------------------------------------
:: CELERY BEAT
:: --------------------------------------------------------
echo [4/5] Starting Celery Beat...

start "Celery Beat" cmd /k "cd /d "%~dp0backend" && celery -A app:celery beat --loglevel=info"

timeout /t 2 >nul

echo [OK] Celery Beat Started.
echo.

:: --------------------------------------------------------
:: FRONTEND
:: --------------------------------------------------------
echo [5/5] Starting Vue Frontend...

start "Vue Frontend" cmd /k "cd /d "%~dp0frontend" && npm run dev"

timeout /t 2 >nul

echo [OK] Frontend Started.
echo.

:: --------------------------------------------------------
:: DONE
:: --------------------------------------------------------
echo ======================================================
echo            PROJECT STARTED SUCCESSFULLY
echo ======================================================
echo.
echo Redis        : PONG
echo Backend      : http://127.0.0.1:5000
echo Frontend     : http://localhost:5173
echo CeleryWorker : Running
echo Celery Beat  : Running
echo.
echo Project Root : %~dp0
echo.
echo Close this launcher window anytime.
echo Backend, Frontend, Worker and Beat
echo will continue running in their own terminals.
echo.
pause
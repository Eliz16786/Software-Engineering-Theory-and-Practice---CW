@echo off

echo Creating Python virtual environment...

py -m venv .venv

if errorlevel 1 (
    echo Failed to create virtual environment.
    pause
    exit /b 1
)

echo Activating virtual environment...

call .venv\Scripts\activate.bat

echo Installing dependencies...

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Setup completed successfully!
echo.
echo To activate your environment later, run:
echo .venv\Scripts\activate

pause
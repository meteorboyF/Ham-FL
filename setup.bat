@echo off
setlocal

echo HAM-FL Windows setup
python --version
if errorlevel 1 (
  echo Python 3.10+ is required. Install Python and rerun setup.bat.
  exit /b 1
)

if not exist .venv (
  python -m venv .venv
)

call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if exist requirements-dev.txt pip install -r requirements-dev.txt

if not exist data mkdir data
if not exist results mkdir results
if not exist artifacts mkdir artifacts
if not exist checkpoints mkdir checkpoints
if not exist paper\figures mkdir paper\figures
if not exist paper\tables mkdir paper\tables

echo.
echo Setup complete. Dataset download is not automatic.
echo Next steps:
echo   python scripts\smoke_test.py
echo   pytest
echo   python scripts\prepare_data.py --dataset fed_isic2019 --data-root data\fed_isic2019
endlocal

@echo off
setlocal
cd /d "%~dp0"

if not exist venv (
    python -m venv venv
)

call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pip install pyinstaller cairosvg

python -c "import cairosvg; cairosvg.svg2png(url='icon.svg', write_to='icon.png', output_width=256, output_height=256)"
python -c "from PIL import Image; Image.open('icon.png').save('icon.ico', sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])"

python -m PyInstaller --noconfirm --clean --onefile --windowed --name EpisodePickr --icon icon.ico --add-data "templates;templates" --add-data "static;static" --add-data "icon.png;." app.py

del /q icon.png icon.ico

echo.
echo Build complete: dist\EpisodePickr.exe
echo Run build_installer.bat next to create an installer.
pause

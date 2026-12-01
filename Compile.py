#This is Script to Auto Compile the App 
#You need Only to Run it
#If You Must Have Installed Requirements To run The Compiler ! 
# NOTE : I Use Some AI for The Compiling processed ! 
import PyInstaller.__main__
import shutil
import os

# Configs
SCRIPT_NAME = "app.py"
EXE_NAME = "Calculator"
ICON_FILE = "icon.ico"



####################
#      Main Code   #
####################
import PyInstaller.__main__
import shutil
import os

for folder in ["build", "dist"]:
    if os.path.exists(folder):
        shutil.rmtree(folder)


separator = os.pathsep

PyInstaller.__main__.run([
    SCRIPT_NAME,
    f"--name={EXE_NAME}",
    "--onefile",
    "--noconsole",
    f"--icon={ICON_FILE}",
    "--collect-all=ttkbootstrap",
    "--hidden-import=PIL._tkinter_finder",
    f"--add-data={ICON_FILE}{separator}.",
    "--clean"
])

#Alert
print(f"\nBuild complete! Your executable is located in: dist/{EXE_NAME}.exe")
 
import sys
import os
import subprocess
from thefuzz import process
import winsound
import time
import re
import winreg
from voice_engine import speak

USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

# sys.argv[0] is the filename, sys.argv[1:] is the message from the parent
transcript = " ".join(sys.argv[1:]) 

#determines script directory
script_dir = os.path.dirname(os.path.abspath(__file__))

trigger_words = ["open", "launch", "start", "run", "execute"]

#stripper
cleaned_command = transcript.lower()
for word in trigger_words:
    if cleaned_command.startswith(word):
        cleaned_command = cleaned_command.replace(word, "", 1).strip()
        break

def get_all_steam_games():
    all_games = {}
    
    # 1. Find Steam's main installation folder via Registry
    try:
        hkey = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam")
        steam_base_path = winreg.QueryValueEx(hkey, "InstallPath")[0]
        winreg.CloseKey(hkey)
    except:
        # Fallback to default if registry fails
        steam_base_path = r"C:\Program Files (x86)\Steam"

    # 2. Path to the main library map file
    library_vdf = os.path.join(steam_base_path, "steamapps", "libraryfolders.vdf")
    
    library_paths = [steam_base_path] # Always start with the main folder

    # 3. Parse the map file to find other drives
    if os.path.exists(library_vdf):
        with open(library_vdf, 'r', encoding='utf-8') as f:
            content = f.read()
            # This regex finds all paths listed in the VDF file
            paths = re.findall(r'"path"\s+"(.*?)"', content)
            for p in paths:
                # Clean up double backslashes
                clean_path = p.replace("\\\\", "\\")
                if clean_path not in library_paths:
                    library_paths.append(clean_path)

    # 4. Scan every discovered library folder for games
    for path in library_paths:
        apps_path = os.path.join(path, "steamapps")
        if os.path.exists(apps_path):
            for file in os.listdir(apps_path):
                if file.startswith("appmanifest_") and file.endswith(".acf"):
                    with open(os.path.join(apps_path, file), 'r', encoding='utf-8') as f:
                        manifest = f.read()
                        name = re.search(r'"name"\s+"(.*?)"', manifest)
                        appid = re.search(r'"appid"\s+"(.*?)"', manifest)
                        if name and appid:
                            all_games[name.group(1)] = f"steam://rungameid/{appid.group(1)}"
    
    return all_games

def get_launchable_apps():
    cmd = 'powershell "Get-StartApps | Select-Object Name, AppID | ConvertTo-Csv -NoTypeInformation"'
    output = subprocess.check_output(cmd, shell=True).decode('utf-8')
    apps = {}
    lines = output.strip().split('\r\n')[1:]
    for line in lines:
        try:
            name, app_id = [item.strip('"') for item in line.split(',')]
            apps[name] = app_id
        except ValueError: continue
    return apps
    
search_term = cleaned_command
apps_dict = get_launchable_apps()
results = process.extractOne(search_term, list(apps_dict.keys()))

apps_dict = get_launchable_apps()
steam_dict = get_all_steam_games() # Now finds games on ALL drives
apps_dict.update(steam_dict)

if results and results[1] > 90:
    app_name = results[0]
    # DEFINE IT HERE so it's ready for the next step
    app_id = apps_dict[app_name] 
    
    print(f"{SYSTEM}Detected: {RESET}{app_name}")

    # Now it is safe to use app_id
    if app_id.startswith("steam://"):
        import os
        winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        os.startfile(app_id)
        speak(f"Launching {app_name} on Steam.")
    else:
        winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        subprocess.run(f'explorer.exe shell:AppsFolder\\{app_id}', shell=True)
        speak(f"Launching {app_name}.")
        
else:
    print(f"{SYSTEM}System: {RESET}No matching app found.")
    sys.exit(1)


    
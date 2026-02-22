import sys
import keyboard
import os
import speech_recognition as sr
import subprocess
import winsound
from voice_engine import speak

USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

#trigger words for each child program
open_triggers = ["open", "launch", "start", "run", "execute"]
lookup_triggers = ["google", "look up","search","look for","find"]
url_triggers = ["go to", "navigate to","visit"]
ai_triggers = ["ask", "talk to", "use","talk to jarvis","ask jarvis","use jarvis","chat with jarvis","activate ai","open ai chat","open jarvis chat","jarvis chat","chat jarvis","activate jarvis"]

#Activation Hotkey
activationHotkey = 'home+scroll lock' # Change this to your desired hotkey combination (e.g., 'ctrl+shift+a')

#determines script directory
script_dir = os.path.dirname(os.path.abspath(__file__))

transcript = ""

print(f"{SYSTEM}System: {RESET}Program initialized. " + activationHotkey + " to give a command.")

def get_transcript():
    global transcript
    #gets audio
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.1)
        print(f"{SYSTEM}System: {RESET}Listening for command...")
        #plays sound to indicate recording has started
        winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\prompt.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        #converts audio to text
        try:
            audio = r.listen(source, timeout=5)
            transcript = r.recognize_google(audio).lower()
            print(f"{USER}User: {RESET}{transcript}")
        except Exception as e:
            print(f"{SYSTEM}Error: {RESET}{e}")
            transcript = ""

def programopen():
        #determines child scripts paths
        programopen_path = os.path.join(script_dir, "programopen.py")
        print(f"{SYSTEM}System: {RESET}Redirecting to programopen.py")
        result = subprocess.run([sys.executable, programopen_path, transcript])
        if result.returncode != 0:
            print(f"{SYSTEM}System: {RESET}programopen.py failed, trying websiteopen.py")
            websiteopen()

def websiteopen():
    #determines child scripts paths
    websiteopen_path = os.path.join(script_dir, "websiteopen.py")
    print(f"{SYSTEM}System: {RESET}Redirecting to websiteopen.py")
    subprocess.run([sys.executable, websiteopen_path, transcript])

def aiopen():
    #determines child scripts paths
    aiopen_path = os.path.join(script_dir, "aichat.py")
    print(f"{SYSTEM}System: {RESET}Redirecting to aichat.py")
    result = subprocess.Popen([sys.executable, aiopen_path, transcript])
    if result.returncode == 0:
        print(f"{SYSTEM}System: {RESET}aichat.py was terminated. To run any new commands, please use " + activationHotkey + " again.")

def searchopen():
    #determines child scripts paths
    searchopen_path = os.path.join(script_dir, "searchopen.py")
    print(f"{SYSTEM}System: {RESET}Redirecting to searchopen.py")
    subprocess.run([sys.executable, searchopen_path, transcript])

def dispatch():
    get_transcript()
    if any(trigger in transcript for trigger in open_triggers):
        programopen()
    elif any(trigger in transcript for trigger in url_triggers):
        websiteopen()
    elif any(trigger in transcript for trigger in ai_triggers):
        aiopen()
    elif any(trigger in transcript for trigger in lookup_triggers):
        searchopen()
    else:
        print(f"{SYSTEM}System: {RESET}No valid trigger word found. Choosing Google search or Jarvis chat based on input length.")
        if len(transcript) < 20 and len(transcript) > 2:
            print(f"{SYSTEM}System: {RESET}Short input detected. Redirecting to searchopen.py")
            searchopen()
        elif len(transcript) >= 20:
            print(f"{SYSTEM}System: {RESET}Long input detected. Redirecting to aichat.py")
            aiopen()
        else:
            print(f"{SYSTEM}System: {RESET}Input too short. Please try again.")
            winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\error.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)

keyboard.add_hotkey(activationHotkey, dispatch)
keyboard.wait()
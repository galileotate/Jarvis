import sys
import time
import keyboard
import os
import speech_recognition as sr
import subprocess
import winsound
from voice_engine import speak
import msvcrt

USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

#trigger words for each child program
open_triggers = ["open", "launch", "start", "run", "execute"]
lookup_triggers = ["google", "look up","search","look for"]
url_triggers = ["go to", "navigate to","visit"]
ai_triggers = ["ask", "talk to", "use","talk to jarvis","ask jarvis","use jarvis","chat with jarvis","activate ai","open ai chat","open jarvis chat","jarvis chat","chat jarvis","activate jarvis","Jarvis","ai chat","chat ai"]
search_triggers = ["search files for","find file","search for file","look for file","file search","search files","find files","find","for"]

#Activation Hotkey
activationHotkey = 'home+scroll lock' # Change this to your desired hotkey combination (e.g., 'ctrl+shift+a')
textHotkey = 'ctrl+home' # Alternative hotkey for text input

#determines script directory
script_dir = os.path.dirname(os.path.abspath(__file__))

transcript = ""
audioInput = True

print(f"{SYSTEM}System: {RESET}Program initialized. " + activationHotkey + " or " + textHotkey + " to give a command.")

def timed_text_input(prompt, timeout=5):
    print(prompt, end='', flush=True)
    while True:
        if msvcrt.kbhit():
            return input()
        time.sleep(0.1)
        timeout -= 0.1
        if timeout <= 0:
            raise TimeoutError("Input timed out.")

def get_transcript():
    global audioInput
    audioInput = True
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
    dispatch()

def get_text_input():
    global audioInput
    audioInput = False
    print(f"{SYSTEM}System: {RESET}Waiting for text input... Please press enter after typing your command.")
    winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\prompt.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
    try:
        user_input = timed_text_input(f"{USER}Enter text: {RESET}", timeout=5)
        global transcript
        transcript = user_input.lower()
    except Exception as e:
        print(f"{SYSTEM}Error: {RESET}{e}")
        transcript = ""
    dispatch()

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

def fileopen():
    #determines child scripts paths
    filesopen_path = os.path.join(script_dir, "filesearch.py")
    print(f"{SYSTEM}System: {RESET}Redirecting to filesearch.py")
    subprocess.run([sys.executable, filesopen_path, transcript, str(audioInput)])

def aiopen():
    #determines child scripts paths
    aiopen_path = os.path.join(script_dir, "aichat.py")
    print(f"{SYSTEM}System: {RESET}Redirecting to aichat.py")
    result = subprocess.run([sys.executable, aiopen_path, transcript, str(audioInput)])
    if result.returncode == 0:
        print(f"{SYSTEM}System: {RESET}aichat.py was terminated. To run any new commands, please use " + activationHotkey + " again.")

def lookupopen():
    #determines child scripts paths
    lookupopen_path = os.path.join(script_dir, "lookupopen.py")
    print(f"{SYSTEM}System: {RESET}Redirecting to lookupopen.py")
    subprocess.run([sys.executable, lookupopen_path, transcript])

def dispatch():
    if any(transcript.startswith(trigger) for trigger in open_triggers):
        programopen()
    elif any(transcript.startswith(trigger) for trigger in url_triggers):
        websiteopen()
    elif any(transcript.startswith(trigger) for trigger in ai_triggers):
        aiopen()
    elif any(transcript.startswith(trigger) for trigger in lookup_triggers):
        lookupopen()
    elif any(transcript.startswith(trigger) for trigger in search_triggers):
        fileopen()
    else:
        print(f"{SYSTEM}System: {RESET}No valid trigger word found. Choosing Google search or Jarvis chat based on input length.")
        if len(transcript) < 20 and len(transcript) > 2:
            print(f"{SYSTEM}System: {RESET}Short input detected. Redirecting to lookupopen.py")
            lookupopen()
        elif len(transcript) >= 20:
            print(f"{SYSTEM}System: {RESET}Long input detected. Redirecting to aichat.py")
            aiopen()
        else:
            print(f"{SYSTEM}System: {RESET}Input too short. Please try again.")
            winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\error.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)

keyboard.add_hotkey(activationHotkey, get_transcript)
keyboard.add_hotkey(textHotkey, get_text_input) # Alternative hotkey for text input
keyboard.wait()
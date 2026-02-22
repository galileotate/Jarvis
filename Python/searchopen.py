import sys
import webbrowser
from thefuzz import process
import winsound
import time
from voice_engine import speak

USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

#Get the transcript from the parent
transcript = " ".join(sys.argv[1:])

def searchopen():
    #stripper
    cleaned_command = transcript.lower()
    trigger_words = ["google", "look up","search","look for","find"]
    for word in trigger_words:
        if cleaned_command.startswith(word):
            cleaned_command = cleaned_command.replace(word, "", 1).strip()
            break
    print(f"{SYSTEM}System: {RESET}Searching Google for: " + cleaned_command)
    webbrowser.open("https://www.google.com/search?q=" + cleaned_command)
    speak("Searching Google for " + cleaned_command)

searchopen()
winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
time.sleep(1) #wait for the app to launch before exiting to prevent subprocess issues
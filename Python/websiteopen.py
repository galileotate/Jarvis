import sys
import time
import webbrowser
from thefuzz import process
import winsound
import speech_recognition as sr
import pyttsx3
from voice_engine import speak

engine = pyttsx3.init()
engine.setProperty('rate', 180)


USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

#Get the transcript from the parent
transcript = " ".join(sys.argv[1:])

#website shortcuts
shortcuts = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "chat gpt": "https://chat.openai.com",
    "gmail": "https://mail.google.com",
    "claude": "https://claude.ai",
    "instant gaming": "https://www.instant-gaming.com/en/wishlist/",
}

def websiteopen(text):
    #stripper
    cleaned_command = transcript.lower()
    trigger_words = ["open", "go to", "visit", "navigate to"]
    for word in trigger_words:
        if cleaned_command.startswith(word):
            cleaned_command = cleaned_command.replace(word, "", 1).strip()
            break
    #determines url to use
    result = process.extractOne(cleaned_command, shortcuts.keys())
    if result and result[1] > 80:
        url = shortcuts[result[0]]
        webbrowser.open(url,new=2, autoraise=True)
        print(f"{SYSTEM}System: {RESET}Shortcut "+result[0]+" detected. Opening "+url+"...")
        winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        print(f"{SYSTEM}System: {RESET}Opening "+result[0]+"...")
        speak(f"Opening {result[0]}.")
    else:
        if not cleaned_command.startswith("http"):
            if cleaned_command.__contains__(" "):
                cleaned_command = cleaned_command.replace(" ", "")
            if "com" in cleaned_command or "net" in cleaned_command or "org" in cleaned_command or "io" in cleaned_command or "ai" in cleaned_command or "edu" in cleaned_command or "gov" in cleaned_command:
                cleaned_command = "http://" + cleaned_command
            else: 
                cleaned_command = "http://" + cleaned_command + ".com"
        webbrowser.open(cleaned_command,new=2, autoraise=True)
        print(f"{SYSTEM}System: {RESET}Opening "+cleaned_command+"...")
    winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
    time.sleep(1) #wait for the app to launch before exiting to prevent subprocess issues

if __name__ == "__main__":
    raw_transcript = " ".join(sys.argv[1:])
    websiteopen(raw_transcript)
    speak("Opening website.")
import pickle
from thefuzz import process
import sys
from voice_engine import speak
import os
import winsound
import speech_recognition as sr

USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

keyword = sys.argv[1]
search_triggers = ["search files for","find file","search for file","look for file","file search","search files","find files","find","for"]


audioInput = sys.argv[2].lower()
if audioInput == "true": audioInput = True
else: audioInput = False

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

for word in search_triggers:
        if keyword.lower().startswith(word):
            keyword = keyword.replace(word, "", 1).strip()
            break

if len(keyword) <= 1:
    if audioInput == True:
        speak("Please say a valid search term after the chime.", True)
        get_transcript()
        keyword = transcript.strip()
    else:
        speak("Please enter a valid search term.") 
        keyword = input("Please enter a valid search term: ").strip()

def fuzzy_search_index(keyword, index_file):
    with open(index_file, "rb") as f:
        folder_list = pickle.load(f)
    
    # extractOne returns a single tuple (path, score)
    result = process.extractOne(keyword, folder_list)
    
    if result:
        closest_match = result[0]
        score = result[1]
        
        # No loop needed here!
        print(f"Score {score}: {closest_match}")
        
        speak(f"The top match is {os.path.basename(closest_match)} with a score of {score}. Would you like to open it?", True)
        
        if audioInput == True:
            get_transcript()
            response = transcript.strip().lower()
        else:
            response = input(f"{SYSTEM}System: {RESET}Please respond with yes/y or no/n: ").strip().lower()
        
        if response in ['yes', 'y', 'yeah', 'sure']:
            os.startfile(closest_match)
            speak("Opening.", True)
            winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        else:
            speak("Search cancelled.", True)
            winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\confirm.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
    else:
        speak(f"I couldn't find any folders matching {keyword}.", True)
        winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\error.wav", winsound.SND_FILENAME)

    

# Instant search (no drive scanning needed)
fuzzy_search_index(keyword, "folder_index.pkl") # Matches "MyProjects" even with a typo

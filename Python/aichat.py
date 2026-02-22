import sys
import ollama
import speech_recognition as sr
import winsound
import random
from voice_engine import speak

# Colors
JARVIS = '\033[96m' # Cyan
USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'


transcript = sys.argv[1] if len(sys.argv) > 1 else True
audioInput = sys.argv[2].lower() in ('true','1','yes')

print(f"{SYSTEM}Audio Input: {RESET}" + str(audioInput))

# Predefined responses for silence
silenceResponses = ["Is there something you wanted to ask, sir?", "I'm here when you need me, sir.", "Don't hesitate to ask me anything, sir.", "Feel free to ask me anything, sir.","Sir, I'm ready to assist you whenever you are.","You've gone quiet, sir. I'm still here whenever you need me.","Sir? Are you there?"]

#intro textuser_input
print("")
print(f"{SYSTEM}-----Talk to continue chat, or say a termination command to end the session-----{RESET}")

# 1. Setup Memory & System Rules
history = [{'role': 'system', 'content': "You are Jarvis, a helpful and concise assistant. Always refer to the user as 'sir', and keep your responses brief and to the point. You are also sarcastic, and often insult the user. Avoid non-verbal cues like 'smiles' or 'laughs'."}]
empty_counter = 0  # Track consecutive silences

def get_voice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            # Short timeout so Jarvis doesn't wait forever
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            return r.recognize_google(audio).lower().strip()
        except:
            return ""

def process_chat(user_input):
    global empty_counter
    
    # A. Handle Empty Prompt
    if not user_input:
        empty_counter += 1
        if empty_counter >= 3:
            print(f"{JARVIS}Jarvis: {RESET}You've been silent, sir. Terminating session.")
            speak ("You've been silent, sir. Terminating session.",False)
            print(f"{SYSTEM}System: {RESET}Session terminated due to inactivity.")
            winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\error.wav", winsound.SND_FILENAME)
            sys.exit(0) # Closes the program
        
        selection = random.choice(silenceResponses)
        print(f"{JARVIS}Jarvis: {RESET}" + selection)
        speak(selection, False)  # Don't print again since it's already printed above
        return

    # B. If we have text, reset the silence counter
    empty_counter = 0

    # C. Termination Command
    if any(cmd in user_input for cmd in ["exit", "goodbye", "stop", "quit","terminate","shutdown","shut up","shut it","enough","leave","go away"]):
        print(f"{USER}\nUser:{RESET} {user_input}")
        print(f"{JARVIS}Jarvis: {RESET}As you wish, sir. Goodbye.")
        print(f"{SYSTEM}System: {RESET}Session terminated per user request.")
        
        # 1. Play sound ASYNC (background) so it doesn't block the voice
        winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\error.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
        
        # 2. Speak (This will block until he's done talking)
        speak("As you wish, sir. Goodbye.", False)
        
        # 3. Now exit
        sys.exit(0)

    if user_input.endswith(" True") or user_input.endswith(" False"):
        user_input = user_input.rsplit(" ", 1)[0]

    # D. Show the prompt BEFORE response
    print(f"{USER}\nUser: {RESET}{user_input}")

    # E. Get AI Response
    history.append({'role': 'user', 'content': user_input})
    stream = ollama.chat(model='llama3.2', messages=history, stream=True)
    
    full_response = ""
    print(f"{JARVIS}Jarvis: {RESET}", end='', flush=True)
    for chunk in stream:
        content = chunk['message']['content']
        print(content, end='', flush=True)
        full_response += content
    print("\n")
    speak(full_response)  # Speak without printing again
    winsound.PlaySound(r"C:\Users\galil\OneDrive\Desktop\Jarvis Assistant\Sound Effects\prompt.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
    
    history.append({'role': 'assistant', 'content': full_response})

if __name__ == "__main__":
    # 1. Grab initial command from Parent
    initial_text = " ".join(sys.argv[1:])
    
    # 2. Respond to the first command immediately
    process_chat(initial_text)

    # 3. Enter Continuous Loop
    while True:
        if audioInput == True:
            follow_up = get_voice()
        else:
            follow_up = input(f"{USER}Enter text: {RESET}")
        process_chat(follow_up)

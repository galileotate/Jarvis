import pyttsx3

def speak(text, print_text=False):
    # ANSI Colors for Jarvis
    JARVIS = '\033[96m'
    RESET = '\033[0m'
    
    if print_text:
        print(f"{JARVIS}Jarvis: {RESET}{text}")

    # 1. Initialize the engine inside the function
    temp_engine = pyttsx3.init()
    
    try:
        temp_engine.setProperty('rate', 180)
        # 2. Queue the text
        temp_engine.say(text)
        # 3. Process the speech (this blocks until done)
        temp_engine.runAndWait()
    except Exception as e:
        print(f"Speech Error: {e}")
    finally:
        # 4. Clean up safely
        try:
            temp_engine.stop()
        except:
            pass # Ignore errors if it was already stopped
        del temp_engine
    
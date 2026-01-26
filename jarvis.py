import os
import time
import random
import webbrowser
import subprocess
from datetime import datetime

# Check and install missing packages
try:
    import pyautogui
    import pyttsx3
    import speech_recognition as sr
    import pywhatkit
except ImportError:
    print("Installing required packages...")
    os.system("pip install pyautogui pyttsx3 speechrecognition pywhatkit")
    import pyautogui
    import pyttsx3
    import speech_recognition as sr
    import pywhatkit

# --- Voice Engine ---
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Change voice index if needed

def speak(text):
    """Make J.A.R.V.I.S. speak with attitude"""
    sarcastic = [
        "As you command, Sir",
        "Working on it... unlike you",
        "Aye aye, Captain Obvious",
        "I suppose someone has to do it"
    ]
    full_text = f"{text}. {random.choice(sarcastic)}"
    print(f"J.A.R.V.I.S.: {full_text}")
    engine.say(full_text)
    engine.runAndWait()

# --- Core Functions ---
def play_spotify(song):
    """Play song on Spotify (app must be open)"""
    try:
        pyautogui.hotkey('ctrl', 'alt', 's')  # Focus Spotify
        time.sleep(1)
        pyautogui.write(song, interval=0.1)
        pyautogui.press('enter')
        return f"Now playing {song}"
    except:
        return "Failed to control Spotify"

def chrome_search(query):
    """Search on Chrome"""
    webbrowser.open(f"https://google.com/search?q={query}")
    return f"Searching for {query}"

def shutdown_pc():
    """Shutdown computer"""
    speak("Initiating shutdown sequence")
    time.sleep(1)
    os.system("shutdown /s /t 30")
    return "System will shutdown in 30 seconds. Say 'cancel shutdown' to abort"

def send_whatsapp(number, message):
    """Send WhatsApp message"""
    try:
        pywhatkit.sendwhatmsg_instantly(
            phone_no=number,
            message=message,
            tab_close=True
        )
        return f"Message sent to {number}"
    except:
        return "WhatsApp failed. Did you scan the QR code?"

# --- Main Loop ---
def main():
    speak("J.A.R.V.I.S. Online. How may I serve you today?")

    while True:
        try:
            r = sr.Recognizer()
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source)
                command = r.recognize_google(audio).lower()
                print(f"You: {command}")

            if "play" in command and "song" in command:
                song = command.split("play")[-1].split("song")[-1].strip()
                speak(play_spotify(song))

            elif "search" in command:
                query = command.split("search")[-1].strip()
                speak(chrome_search(query))

            elif "shutdown" in command:
                speak(shutdown_pc())

            elif "send whatsapp" in command:
                speak("Please say the phone number")
                with sr.Microphone() as source:
                    audio = r.listen(source)
                    number = r.recognize_google(audio)
                speak("Now say your message")
                with sr.Microphone() as source:
                    audio = r.listen(source)
                    message = r.recognize_google(audio)
                speak(send_whatsapp(number, message))

            elif "cancel shutdown" in command:
                os.system("shutdown /a")
                speak("Shutdown aborted. Lucky you")

            elif "exit" in command:
                speak("Powering down")
                break

        except sr.UnknownValueError:
            speak("I didn't catch that. Try again?")
        except KeyboardInterrupt:
            speak("Emergency override activated")
            break
        except Exception as e:
            speak("Technical difficulties")
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
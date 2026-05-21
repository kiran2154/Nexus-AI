import subprocess
import keyboard
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import random
import pyautogui
import pyjokes

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)


def speak(audio) -> None:
    engine.say(audio)
    engine.runAndWait()


def time() -> None:
    """Tells the current time."""
    current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
    speak("The current time is")
    speak(current_time)
    print("The current time is", current_time)


def date() -> None:
    """Tells the current date."""
    now = datetime.datetime.now()
    speak("The current date is")
    speak(f"{now.day} {now.strftime('%B')} {now.year}")
    print(f"The current date is {now.day}/{now.month}/{now.year}")


def screenshot():
    folder = os.path.join(os.path.expanduser("~"), "Pictures")

    if not os.path.exists(folder):
        os.makedirs(folder)

    path = os.path.join(folder, "nexus_screenshot.png")

    img = pyautogui.screenshot()
    img.save(path)

    speak("Screenshot taken successfully")
    print(f"Saved at {path}")

def takecommand() -> str:
    """Takes microphone input from the user and returns it as text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1

        try:
            audio = r.listen(source, timeout=5)  # Listen with a timeout
        except sr.WaitTimeoutError:
            speak("Timeout occurred. Please try again.")
            return None

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(query)
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
        return None
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return None
    except Exception as e:
        speak(f"An error occurred: {e}")
        print(f"Error: {e}")
        return None

def play_music(song_name=None):

    song_dir = "D:\\music"   # Change to your music folder

    if not os.path.exists(song_dir):
        speak("Music folder not found")
        return

    songs = [
        song for song in os.listdir(song_dir)
        if song.endswith((".mp3", ".wav", ".m4a"))
    ]

    if not songs:
        speak("No music files found")
        return

    if song_name:
        filtered = [
            song for song in songs
            if song_name.lower() in song.lower()
        ]

        if filtered:
            song = random.choice(filtered)
        else:
            speak("Song not found")
            return
    else:
        song = random.choice(songs)

    os.startfile(os.path.join(song_dir, song))

if __name__ == "__main__":

    while True:
        query = takecommand()
        if not query:
            continue

        if "time" in query:
            time()
            
        elif "date" in query:
            date()

        elif "search for" in query:

            search_query = query.replace("search for", "").strip()

            speak(f"Searching for {search_query}")

            chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"

            wb.get(chrome_path).open(
            f"https://www.google.com/search?q={search_query}"
    )

        elif "play music" in query:
            song_name = query.replace("play music", "").strip()
            play_music(song_name)

        
        elif "youtube search" in query:

            search_query = query.replace("youtube search", "").strip()

            speak(f"Searching YouTube for {search_query}")

            youtube_url = f"https://www.youtube.com/results?search_query={search_query}"

            chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe"

            subprocess.Popen([chrome_path, youtube_url])

        elif "open youtube" in query:

            speak("Opening YouTube")

            wb.open("https://www.youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            wb.open("https://www.google.com")


        elif "screenshot" in query:
            screenshot()
            speak("I've taken screenshot, please check it")

        elif "tell me a joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)
            print(joke)
            
        elif "volume up" in query:
            speak("Increasing volume")
            for _ in range(5):
                pyautogui.press("volumeup")

        elif "volume down" in query:
            speak("Decreasing volume")
            for _ in range(5):
                pyautogui.press("volumedown")

        elif "mute" in query:
            speak("Muting volume")
            pyautogui.press("volumemute")
            
        elif "lock screen" in query:

            speak("Locking the screen")

            os.system("rundll32.exe user32.dll,LockWorkStation")

        elif "open chrome" in query:
            chrome = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            subprocess.Popen(chrome)


        elif "shutdown" in query:
            speak("Shutting down the system, goodbye!")
            os.system("shutdown /s /f /t 1")
            break
            
        elif "restart" in query:
            speak("Restarting the system, please wait!")
            os.system("shutdown /r /f /t 1")
            break
            
        elif "offline" in query or "exit" in query:
            speak("Going offline. Have a good day!")
            break

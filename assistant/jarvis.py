import os
import webbrowser
import datetime
import speech_recognition as sr
import pyttsx3
import pyautogui
import pywhatkit

# Voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source, timeout=5)
            command = r.recognize_google(audio)

            print("You:", command)
            return command.lower()

        except:
            return ""

def open_app(app):

    apps = {
        "notepad": "notepad",
        "calculator": "calc",
        "paint": "mspaint",
        "chrome": "start chrome",
        "explorer": "explorer"
    }

    if app in apps:
        os.system(apps[app])
        speak(f"Opening {app}")
    else:
        speak("App not found")

def screenshot():
    img = pyautogui.screenshot()
    name = "screenshot.png"
    img.save(name)
    speak("Screenshot saved")

def run(command):

    if "hello" in command:
        speak("Hello Aryan")

    elif "time" in command:
        t = datetime.datetime.now().strftime("%I:%M %p")
        speak(t)

    elif "date" in command:
        d = datetime.date.today()
        speak(str(d))

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        webbrowser.open("https://google.com")

    elif "search" in command:
        q = command.replace("search", "")
        speak("Searching")
        pywhatkit.search(q)

    elif "play" in command:
        song = command.replace("play", "")
        speak("Playing")
        pywhatkit.playonyt(song)

    elif "open" in command:
        app = command.replace("open", "").strip()
        open_app(app)

    elif "screenshot" in command:
        screenshot()

    elif "shutdown" in command:
        speak("Shutting down")
        os.system("shutdown /s /t 10")

    elif "restart" in command:
        os.system("shutdown /r /t 10")

    elif "sleep" in command:
        os.system(
            "rundll32.exe powrprof.dll,SetSuspendState 0,1,0"
        )

    elif "exit" in command:
        speak("Goodbye")
        return False

    else:
        speak("Command not recognized")

    return True


speak("Jarvis activated")

while True:
    cmd = listen()

    if cmd:
        if not run(cmd):
            break
import speech_recognition as sr
import pyttsx3
import pywhatkit
import webbrowser
import datetime
import os

engine = pyttsx3.init()

voices = engine.getProperty("voices")

# English/Hindi voice (system par depend karta hai)
if len(voices) > 0:
    engine.setProperty("voice", voices[0].id)

engine.setProperty("rate", 170)


def speak(text):
    print("Panda:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source, timeout=5)

            try:
                text = r.recognize_google(
                    audio,
                    language="hi-IN"
                )
            except:
                text = r.recognize_google(
                    audio,
                    language="en-IN"
                )

            print("You:", text)
            return text.lower()

        except:
            return ""


def open_app(name):

    if "notepad" in name:
        os.system("notepad")

    elif "calculator" in name:
        os.system("calc")

    elif "chrome" in name:
        os.system("start chrome")

    else:
        speak("App not found")


def handle(cmd):

    if "youtube" in cmd:
        q = cmd.replace("youtube", "")
        speak("Opening YouTube")
        pywhatkit.playonyt(q)

    elif "google" in cmd:
        q = cmd.replace("google", "")
        speak("Searching Google")
        webbrowser.open(
            f"https://www.google.com/search?q={q}"
        )

    elif "time" in cmd or "samay" in cmd:
        t = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + t)

    elif "open" in cmd:
        open_app(cmd)

    elif "hello" in cmd:
        speak("Hello, main Panda hoon")

    elif "bore" in cmd:
        speak(
            "Movie dekho, music suno ya mujhse baat karo"
        )

    elif "exit" in cmd:
        speak("Bye")
        exit()

    else:
        speak(
            "Mujhe iska exact answer nahi pata. Google open kar raha hoon."
        )
        webbrowser.open(
            "https://www.google.com/search?q=" + cmd
        )


speak("Hello I am Panda. Hindi and English ready.")

while True:
    command = listen()

    if command:
        handle(command)
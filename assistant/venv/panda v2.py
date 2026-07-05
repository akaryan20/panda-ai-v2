import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import pywhatkit
import webbrowser
import datetime
import os
import threading

engine = pyttsx3.init()
engine.setProperty("rate", 170)


def speak(text):
    chat.insert(tk.END, "\nPanda: " + text)
    chat.see(tk.END)

    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        status.config(text="Listening...")

        try:
            audio = r.listen(source)

            try:
                cmd = r.recognize_google(
                    audio,
                    language="hi-IN"
                )

            except:
                cmd = r.recognize_google(
                    audio,
                    language="en-IN"
                )

            return cmd.lower()

        except:
            return ""


def process(cmd):

    chat.insert(tk.END, "\nYou: " + cmd)

    if "youtube" in cmd:
        q = cmd.replace("youtube", "")
        speak("Opening YouTube")
        pywhatkit.playonyt(q)

    elif "google" in cmd:
        q = cmd.replace("google", "")
        webbrowser.open(
            "https://google.com/search?q=" + q
        )
        speak("Searching")

    elif "time" in cmd:
        t = datetime.datetime.now().strftime(
            "%I:%M %p"
        )
        speak(t)

    elif "calculator" in cmd:
        os.system("calc")
        speak("Calculator opened")

    elif "notepad" in cmd:
        os.system("notepad")
        speak("Notepad opened")

    elif "hello" in cmd:
        speak("Hello I am Panda V2")

    elif "bored" in cmd:
        speak(
            "Music suno ya mujhse baat karo"
        )

    elif "exit" in cmd:
        root.destroy()

    else:
        speak(
            "Mujhe exact nahi pata. Google search open kar raha hu"
        )
        webbrowser.open(
            "https://google.com/search?q="
            + cmd
        )

    status.config(text="Ready")


def voice_mode():
    while True:
        cmd = listen()

        if cmd:
            process(cmd)


def send():
    cmd = entry.get()

    if cmd:
        process(cmd)

    entry.delete(0, tk.END)


root = tk.Tk()

root.title("🐼 Panda V2")
root.geometry("700x500")

chat = scrolledtext.ScrolledText(
    root,
    font=("Arial", 12)
)

chat.pack(
    fill="both",
    expand=True
)

entry = tk.Entry(
    root,
    font=("Arial", 14)
)

entry.pack(
    fill="x"
)

btn = tk.Button(
    root,
    text="Send",
    command=send
)

btn.pack()

status = tk.Label(
    root,
    text="Ready"
)

status.pack()

threading.Thread(
    target=voice_mode,
    daemon=True
).start()

speak(
    "Hello. I am Panda Version Two"
)

root.mainloop()
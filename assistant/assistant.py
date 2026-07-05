import os
import webbrowser
import datetime
import pyttsx3

# Text to speech
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def execute(command):
    command = command.lower()

    if "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        search = input("What to search: ")
        webbrowser.open(
            f"https://www.google.com/search?q={search}"
        )

    elif "time" in command:
        current = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {current}")

    elif "shutdown" in command:
        confirm = input("Shutdown PC? (yes/no): ")
        if confirm == "yes":
            os.system("shutdown /s /t 5")

    elif "restart" in command:
        os.system("shutdown /r /t 5")

    elif "exit" in command:
        speak("Goodbye")
        return False

    else:
        speak("Command not found")

    return True


speak("PC Assistant Started")

while True:
    cmd = input("\nEnter command: ")
    if not execute(cmd):
        break
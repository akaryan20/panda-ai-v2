from openai import OpenAI
import pyttsx3

# Put your API key
API_KEY = "YOUR_OPENAI_API_KEY"

client = OpenAI(api_key=API_KEY)

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

print("AI Assistant Started")
print("Type exit to stop\n")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        break

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful PC assistant"
                },
                {
                    "role": "user",
                    "content": user
                }
            ]
        )

        reply = response.choices[0].message.content

        print("\nAI:", reply)
        speak(reply)

    except Exception as e:
        print(e)
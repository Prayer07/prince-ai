import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# Initialize the engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = r.listen(source)

        try:
            command = r.recognize_google(audio)
            print(f"👂 You said: {command}")
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        return command.lower()

def run_assistant():
    speak("Hi, how can I help you?")
    command = listen()


    if "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "sup" in command:
        speak("What")
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "play music" in command:
        try:
            music_folder = "C:\\Users\\HP\\Music\\MUSIC"  # Change this
            songs = os.listdir(music_folder)
            os.startfile(os.path.join(music_folder, songs[0]))
        except FileNotFoundError:
            print("Can't play music at the moment")
    elif "see you later" in command or "stop" in command:
        speak("Goodbye!")
        exit()
    elif "what is" in command:
        query = command.replace("what is", "")
        speak(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
    elif "off" in command:
        speak("It was nice knowing you")
        os.system("shutdown /s /t 5")
    elif "notepad" in command:
        os.system("notepad")
    elif "sleep" in command:
        os.system("shutdown /h")
    else:
        speak("Sorry, I can't do that yet.")

# Loop the assistant
while True:
    run_assistant()

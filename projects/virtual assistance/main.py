import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import os

# Initialize the TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)  # Speed of speech

# Speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Take voice input
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)  # Optional, improves recognition in noisy environments
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            command = command.lower()
            print("You said:", command)
            return command
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Please say it again.")
            return ""
        except sr.RequestError:
            speak("Sorry, there was a problem with the recognition service.")
            return ""

# Main assistant logic
def run_assistant():
    while True:
        command = take_command()
        if command == "":
            continue

        if 'date' in command:
            date = datetime.datetime.now().strftime("%A, %d %B %Y")
            speak(f"Today's date is {date}.")

        elif 'open notepad' in command:
            speak("Opening Notepad.")
            os.system('notepad')

        elif 'open youtube' in command:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")

        elif 'okay siri' in command:
            query = command.replace("okay siri", "").strip()
            if query:
                google_url = f"https://www.google.com/search?q={query}"
                speak(f"Searching for {query} on Google.")
                webbrowser.open(google_url)
            else:
                speak("Please tell me what to search.")

        elif 'stop' in command or 'exit' in command or 'quit' in command:
            speak("Okay, goodbye!")
            break

        else:
            speak("Sorry, I didn't understand that. Try saying something like 'open YouTube', 'open notepad', or 'what's the date'.")

# Entry point
if __name__ == "__main__":
    speak("Hello! How can I help you today?")
    run_assistant()

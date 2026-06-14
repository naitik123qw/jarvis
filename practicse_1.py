import pyttsx3
import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import webbrowser
import pyautogui
import time

# Text to Speech
engine = pyttsx3.init()
engine.setProperty("rate", 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()
def task(value):
    if "spotify" in value:
        
      pyautogui.click(1153, 1047)
    elif "song" in value:
        pyautogui.click(968,912)
    elif "stop" in value:
        pyautogui.position(968,912)
    elif "youtube" in value:
        webbrowser.open("https://www.youtube.com/")
    elif "instagram" in value:
        webbrowser.open("https://www.instagram.com/")
    elif "chat gpt" in value:
        webbrowser.open("https://chatgpt.com/")
    elif "message" in value:
        pyautogui.click(56,428)
    elif "first" in value:
        pyautogui.click(300,606)
    elif "send" in value:
        pyautogui.click(861,950)
        for i in range(1,101):
            pyautogui.write("hi")
            pyautogui.press("enter")


if __name__ == "__main__":

    speak("Hi Naitik, I am Jarvis. How can I help you?")

    fs = 44100  # Sample Rate

    print("Speak for 5 seconds...")
    while True:
        
        recording = sd.rec(
            int(5 * fs),
            samplerate=fs,
            channels=1,
            dtype='int16'  # Important: PCM format
        )

        sd.wait()

        write("voice.wav", fs, recording)

        r = sr.Recognizer()

        try:
            with sr.AudioFile("voice.wav") as source:
                audio = r.record(source)

            text = r.recognize_google(audio).lower()

            print("You said:", text)
            if "close" in text:
                speak("closing jarvis")
                break;
            task(text)

        except sr.UnknownValueError:
            print("Sorry, I could not understand.")
            speak("Sorry, I could not understand.")

        except sr.RequestError:
            print("Internet connection error.")
            speak("Internet connection error.")

        except Exception as e:
            print("Error:", e)
            speak("An error occurred.")
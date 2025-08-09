import os
import signal
import speech_recognition as sr
import pyttsx3
import pywhatkit
import psutil

engine = pyttsx3.init()

def speak(text):
    print(f"> {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("🎤 Listening...")
        try:
            audio = recognizer.listen(source, timeout=7, phrase_time_limit=7)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.WaitTimeoutError:
            print("Timeout: No speech detected")
            return ""
        except sr.UnknownValueError:
            speak("Sorry, I did not understand.")
            return ""
        except sr.RequestError:
            speak("Speech service error.")
            return ""

def stop_youtube():
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if ("chrome" in proc.info['name'].lower() or "msedge" in proc.info['name'].lower()):
                if proc.info['cmdline'] and any("youtube.com" in cmd.lower() for cmd in proc.info['cmdline']):
                    proc.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

if __name__ == "__main__":
    speak("Voice YouTube player started. Say a song name to play, stop to stop music, or exit to quit.")

    while True:
        command = listen()
        if not command:
            continue

        if "stop" in command:
            speak("Stopping YouTube.")
            stop_youtube()

        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break

        else:
            speak(f"Playing {command} on YouTube")
            pywhatkit.playonyt(command)














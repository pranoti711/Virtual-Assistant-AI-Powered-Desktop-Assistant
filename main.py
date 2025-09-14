
import datetime
import os
import sys
import time
import webbrowser
import pyautogui
import pyttsx3 #!pip install pyttsx3
import speech_recognition as sr
import json
import pickle
from tensorflow.keras.models import load_model # type: ignore
from tensorflow.keras.preprocessing.sequence import pad_sequences # type: ignore
import random
import numpy as np
import psutil 
import subprocess
from elevenlabs import play
from elevenlabs.client import ElevenLabs
from api_key import api_key_data
import speech_recognition as sr
from vosk import Model, KaldiRecognizer
import sounddevice as sd
import json
from transformers import pipeline

from deep_translator import GoogleTranslator  # type: ignore # ✅ modern, clean, compatible


qa_pipe = pipeline("text2text-generation", model="google/flan-t5-small", framework="pt")


client = ElevenLabs(api_key=api_key_data)

def engine_talk(query):
    engine_talk("Initializing voice synthesis... ElevenLabs ✓. Intent classifier ✓. Generative answering ✓.")

    audio = client.generate(
        text=query,
        voice="Grace",
        model="eleven_monolingual_v1"
    )
    play(audio)


with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.h5")

with open("tokenizer.pkl", "rb") as f:
    tokenizer=pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoder=pickle.load(encoder_file)

def initialize_engine():
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate-50)
    volume = engine.getProperty('volume')
    engine.setProperty('volume', volume+0.25)
    return engine

def speak(text):
    engine = initialize_engine()
    engine.say(text)
    engine.runAndWait()

vosk_model = Model(r"C:\Users\Pranoti munjankar\OneDrive\Desktop\python\virtual assistant\vosk-model-small-en-us-0.15")  # Make sure you download and unzip the Vosk model folder
rec = KaldiRecognizer(vosk_model, 16000)

def listen_vosk():
    try:
        with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                               channels=1) as stream:
            print("Listening...")
            while True:
                data = stream.read(4000)[0]
                if rec.AcceptWaveform(bytes(data)):
    
                    result = json.loads(rec.Result())
                    print(f"You said: {result['text']}")
                    return result['text']
    except Exception as e:
        print(f"Vosk failed with error: {e}")
        raise e

def command():
    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening.......", end="", flush=True)
            r.pause_threshold = 1.0
            r.phrase_threshold = 0.3
            r.sample_rate = 48000
            r.dynamic_energy_threshold = True
            r.operation_timeout = 5
            r.non_speaking_duration = 0.5
            r.dynamic_energy_adjustment = 2
            r.energy_threshold = 4000
            r.phrase_time_limit = 10+++++++++++____________________________
            audio = r.listen(source)
        query = r.recognize_google(audio, language='en-in')
        print(f"User said : {query}\n")
        return query.lower()
    except Exception as e:
        print("Google speech failed or PyAudio missing. Trying Vosk instead...")
        try:
            query = listen_vosk()
            return query.lower()
        except Exception as vosk_error:
            print("Vosk also failed. Switching to text mode.")
            return input("Type your command -> ").lower()

def cal_day():
    day = datetime.datetime.today().weekday() + 1
    day_dict={
        1:"Monday",
        2:"Tuesday",
        3:"Wednesday",
        4:"Thursday",
        5:"Friday",
        6:"Saturday",
        7:"Sunday"
    }
    if day in day_dict.keys():
        day_of_week = day_dict[day]
        print(day_of_week)
    return day_of_week

def wishMe():
    hour = int(datetime.datetime.now().hour)
    t = time.strftime("%I:%M:%p")
    day = cal_day()

    if(hour>=0) and (hour<=12) and ('AM' in t):
        speak(f"Good morning pranoti, it's {day} and the time is {t}")
    elif(hour>=12)  and (hour<=16) and ('PM' in t):
        speak(f"Good afternoon pranoti, it's {day} and the time is {t}")
    else:
        speak(f"Good evening pranoti, it's {day} and the time is {t}")

def social_media(command):
    if 'facebook' in command:
        speak("opening your facebook")
        webbrowser.open("https://www.facebook.com/")
    elif 'whatsapp' in command:
        speak("opening your whatsapp")
        webbrowser.open("https://web.whatsapp.com/")
    elif 'discord' in command:
        speak("opening your discord server")
        webbrowser.open("https://discord.com/")
    elif 'instagram' in command:
        speak("opening your instagram")
        webbrowser.open("https://www.instagram.com/")
    elif 'youtube' in command:
        speak("opening your youtube")
        webbrowser.open("https://www.youtube.com/")
    else:
        speak("No result found")

def schedule():
    day = cal_day().lower()
    speak(" today's schedule is ")
    week={
    "monday": "from 9:00 to 9:50 you have Algorithms class, from 10:00 to 11:50 you have System Design class, from 12:00 to 2:00 you have a break, and today you have Programming Lab from 2:00 onwards.",
    "wednesday": " today you have a full day of classes. From 9:00 to 10:50 you have Machine Learning class, from 11:00 to 11:50 you have Operating Systems class, from 12:00 to 12:50 you have Ethics in Technology class, from 1:00 to 2:00 you have a break, and today you have Software Engineering workshop from 2:00 onwards.",
    "tuesday": " from 9:00 to 9:50 you have Web Development class, from 10:00 to 10:50 you have a break, from 11:00 to 12:50 you have Database Systems class, from 1:00 to 2:00 you have a break, and today you have Open Source Projects lab from 2:00 onwards.",
    "thursday": " today you have a full day of classes. From 9:00 to 10:50 you have Computer Networks class, from 11:00 to 12:50 you have Cloud Computing class, from 1:00 to 2:00 you have a break, and today you have Cybersecurity lab from 2:00 onwards.",
    "friday": " today you have a full day of classes. From 9:00 to 9:50 you have Artificial Intelligence class, from 10:00 to 10:50 you have Advanced Programming class, from 11:00 to 12:50 you have UI/UX Design class, from 1:00 to 2:00 you have a break, and today you have Capstone Project work from 2:00 onwards.",
    "saturday": " today you have a more relaxed day. From 9:00 to 11:50 you have team meetings for your Capstone Project, from 12:00 to 12:50 you have Innovation and Entrepreneurship class, from 1:00 to 2:00 you have a break, and today you have extra time to work on personal development and coding practice from 2:00 onwards.",
    "sunday": " today is a holiday, but keep an eye on upcoming deadlines and use this time to catch up on any reading or project work."
    }
    if day in week.keys():
        speak(week[day])

def openApp(command):
    if "calculator" in command:
        speak("opening calculator")
        os.startfile('C:\\Windows\\System32\\calc.exe')
    elif "notepad" in command:
        speak("opening notepad")
        os.startfile('C:\\Windows\\System32\\notepad.exe')
    elif "paint" in command:
        speak("opening paint")
        os.startfile('C:\\Windows\\System32\\mspaint.exe')

def closeApp(command):
    if "calculator" in command:
        speak("closing calculator")
        os.system("taskkill /f /im calc.exe")
    elif "notepad" in command:
        speak("closing notepad")
        os.system('taskkill /f /im notepad.exe')
    elif "paint" in command:
        speak("closing paint")
        os.system('taskkill /f /im mspaint.exe')

def browsing(query):
    if 'google' in query:
        speak(" what should i search on google..")
        s = command().lower()
        webbrowser.open(f"{s}")
    # elif 'edge' in query:
    #     speak("opening your microsoft edge")
    #     os.startfile()

def condition():
    usage = str(psutil.cpu_percent())
    speak(f"CPU is at {usage} percentage")
    battery = psutil.sensors_battery()
    percentage = battery.percent
    speak(f"pranoti our system have {percentage} percentage battery")

    if percentage>=80:
        speak("we could have enough charging to continue our recording")
    elif percentage>=40 and percentage<=75:
        speak("pranoti we should connect our system to charging point to charge our battery")
    else:
        speak("pranoti we have very low power, please connect to charging otherwise recording should be off...")

def handle_query(query):
    padded_sequences = pad_sequences(tokenizer.texts_to_sequences([query]), maxlen=20, truncating='post')
    result = model.predict(padded_sequences)
    
    if np.max(result) >= 0.5:
        tag = label_encoder.inverse_transform([np.argmax(result)])
        for intent in data['intents']:
            if intent['tag'] == tag:
                speak(random.choice(intent['responses']))
                return
    else:
        # Use Flan-T5 to generate an answer
        answer = qa_pipe(query)[0]['generated_text']
        print(f"Answer from Flan-T5: {answer}")
        speak(answer)

if __name__ == "__main__":
    wishMe()
    # engine_talk("Allow me to introduce myself I am Jarvis, the virtual artificial intelligence and I'm here to assist you with a variety of tasks as best I can, 24 hours a day seven days a week.")
    while True:
        query = command().lower()
        # query  = input("Enter your command-> ")
        if ('facebook' in query) or ('discord' in query) or ('whatsapp' in query) or ('instagram' in query):
            social_media(query)
        elif ("university time table" in query) or ("schedule" in query):
            schedule()
        elif ("volume up" in query) or ("increase volume" in query):
            pyautogui.press("volumeup")
            speak("Volume increased")
        elif ("volume down" in query) or ("decrease volume" in query):
            pyautogui.press("volumedown")
            speak("Volume decrease")
        elif ("volume mute" in query) or ("mute the sound" in query):
            pyautogui.press("volumemute")
            speak("Volume muted")
        elif ("open calculator" in query) or ("open notepad" in query) or ("open paint" in query):
            openApp(query)
        elif ("close calculator" in query) or ("close notepad" in query) or ("close paint" in query):
            closeApp(query)
        elif "open google" in query or "open edge" in query:
            browsing(query)
        elif "system condition" in query or "condition of the system" in query:
            speak("checking the system condition")
            condition()
        elif "exit" in query:
            sys.exit()
        else:
          handle_query(query)
# speak("Hello, I'm - Syntari")
# .\syntari_env\Scripts\python.exe main.py
#  .\syntari_env\Scripts\Activate.ps1



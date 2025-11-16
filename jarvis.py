import pyttsx3
import speech_recognition as sr
import wikipedia
import os
import webbrowser
import sys
import smtplib
import time
import random
import subprocess


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
#print(voices[0].id)  
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 200)
import datetime
def speak(audio):
   engine.say(audio)
   engine.runAndWait()

def wishMe():

  hour = int(datetime.datetime.now().hour)
  if hour>=0 and hour<12:
    speak("Good Morning Mayankaa!Jarvis here,Wassup!")

  elif hour>=12 and hour<18:
    speak("Good Afternoon Mayankaa!Jarvis here,Wassup!")
  else:
   speak("Good Evening Mayankaa! Jarvis here,Wassup!")


def takeCommand():
  #it takes microphone input from the user and returns string output

  r = sr.Recognizer()
  with sr.Microphone() as source:
    print("listening....")
    r.pause_threshold = 1.0 
    audio = r.listen(source)
  
  try:
    print("Recognizing....")
    query = r.recognize_google(audio, language='en-in')
    print(f"user said:{query}\n")
          
          
  except Exception as e:
    print(e)





    print("say that again please...")
    return "none" 
  return query

def sendEmail(to, content):
    import smtplib
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('mayankamewad03@gmail.com', 'ironman8620')
    server.sendmail('email@gmail.com,to', content)
    server.close()                                   

    
if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()
        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
            print(results)
        elif 'open youtube' in query:
         webbrowser.open("youtube.com")
        elif 'open google' in query:
          webbrowser.open("google.com")
        elif 'search' in query:
          speak("What should I search?")
          s = takeCommand()
          webbrowser.open(f"https://www.google.com/search?q={s}")
        elif 'play music' in query:
          songs = "C:\\Users\\pc\\Music"
          music = os.listdir(songs)
          os.startfile(os.path.join(songs, music[0]))

        elif 'the time' in query:
         strTime = datetime.datetime.now().strftime("%H:%M:%S")
         speak(f"The time is {strTime}")
        elif 'email to mayanka' in query:
          try:
            speak("What should I say?")
            content = takeCommand()
            to = "mayankamewada03@gmail.com"
            sendEmail('to, content')
            speak("Email has been sent!")
          except Exception as e:
              print(e)
              speak("Sorry, I am not able to send this email")
    
        elif 'who are you' in query or 'introduce yourself' in query or 'tell me about yourself' in query:
          speak("I'm Jarvis. Just a smart AI made by Mayankaa. What's cookin'?")

        elif 'exit' in query or 'quit' in query:
         speak("Goodbye Mayankaa!")
         sys.exit()
import speech_recognition as sr ## install speech recognition
import webbrowser
import pyttsx3 ## pip install pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open snapchat" in c.lower():
        webbrowser.open("https://snapchat.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    

if __name__ == "__main__":
    speak("initializing voice....")
    while True:

        
        ## obtain audio from the microphone 
        r = sr.Recognizer()
        
        ## recoginize speech using sphinx
        ## pip install pocketsphinx
        try:
            with sr.Microphone() as source:
                print('Listening..')
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "hello"):
                speak("yes")
                ## listen for command
                with sr.Microphone() as source:
                    print('voice activate..')
                    audio = r.listen(source)
                    command= r.recognize_google(audio)
            
                    processCommand(command)
        except Exception as e:
            print("error;{0}".format(e))
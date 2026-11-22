import speech_recognition as sr
import webbrowser 
import pyttsx3 

recognizer=sr.Recognizer()
engine=pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()
if __name__ =="__main__":
    speak("initializing Jarvis...i am listning.! Sir")
    #for wake word
    while True:
        r=sr.Recognizer()
        with sr.Microphone() as source:
            print("linsting.....")
            audio =r.listen(source,timeout=2)
             
        print("recognizing...")    
        try:
            command=r.recognize_tensorflow(audio)
            print(command)
        except sr.UnknownValueError:
            print("sphinx could not understand audio") 
        except Exception as e:
            print("spinx error ".format(e))           
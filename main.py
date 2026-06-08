import pyttsx3

engine = pyttsx3.init()

engine.setProperty('rate', 150)
engine.setProperty('volume', 0.9)

text = input("Enter your text: ")

engine.say(text)

engine.runAndWait()
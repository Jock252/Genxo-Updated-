def speak(text):
    import pyttsx3 as p
    engine = p.init()
    engine.say(text)
    engine.runAndWait()
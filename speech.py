import speech_recognition as sr

def recognize_voice():
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 200

    with sr.Microphone() as source:
        print("Say something dumb .............")
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("I didn’t understand")
        return "Nothing"
    except sr.RequestError:
        print("Speech service error")
        return "Error"
po = recognize_voice()
print(po)
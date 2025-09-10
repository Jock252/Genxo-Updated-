import google.generativeai as genai
from speakModule import speak
from speech import recognize_voice as rv
import threading
import time as r 

genai.configure(api_key="AIzaSyBsFEzHgNWeMOGn2Mq62PhCH_kFI9lIoH8")
model = genai.GenerativeModel("gemini-1.5-flash")

history = []
speak("Start !")
while True:
    user_input = rv()
    if user_input.lower() in ["quit", "exit", "stop"]:
        speak("Shutting down bro, catch you later!")
        break

    print("YOU:", user_input)
    history.append({"role": "user", "parts": [user_input]})
    
    # Stream response
    
    response = model.generate_content(history, stream=True)
    def speak_chunk(text_chunk):
        speak(text_chunk)  # Each chunk gets spoken immediately
    for chunk in response :
        if chunk.text :
            print(chunk.text,end = "")
            r.sleep(0.1)
            speak_chunk(chunk.text)
            
        

    output_buffer = ""

   

    
            

    print()  # newline
    history.append({"role": "model", "parts": [output_buffer]})

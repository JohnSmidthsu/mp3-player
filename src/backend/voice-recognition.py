import speech_recognition as sr

r = sr.Recognizer()
m = sr.Microphone()

while True:
    try:
        with sr.Microphone() as mic:
            r.adjust_for_ambient_noise(mic, duration=0.2)
            print("Listening...")
            audio = r.listen(mic)

            text = r.recognize_google(audio)
            text = text.lower()
            print(f"You said: {text}")

    except sr.UnknownValueError:
        r = sr.Recognizer()
        continue
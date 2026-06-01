from gtts import gTTS

def text_to_speech(text, filename='en'):
    tts = gTTS(text=text, lang='en', tld='co.uk', slow=True)
    tts.save(f"{filename}.mp3")
    return f"{filename}.mp3"
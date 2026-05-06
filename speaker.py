import pygame
import pyttsx3
import os

# Ses motoru ayarları
engine = pyttsx3.init()
voices = engine.getProperty('voices')
for voice in voices:
    if "Turkish" in voice.name:
        engine.setProperty('voice', voice.id)
engine.setProperty('rate', 175) 

def welcome_stark():
    """Açılışta karşılama sesini çalar."""
    mp3_path = "welcome.mp3"
    if os.path.exists(mp3_path):
        pygame.mixer.init()
        pygame.mixer.music.load(mp3_path)
        pygame.mixer.music.play()
        print("Jarvis: Hoş geldin Stark...")
        while pygame.mixer.music.get_busy():
            continue
        pygame.mixer.quit()
    else:
        speak("Sistemler aktif. Hoş geldin Stark.")

def speak(text):
    """Sistem sesiyle yanıt verir."""
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()
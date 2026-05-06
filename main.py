import sys
import os
import speech_recognition as sr
import pyautogui
import speaker
import engine as jarvis_engine

# Toleranslı Uyandırma Kelimeleri (Google'ın yanlış anladıkları dahil)
WAKE_WORDS = ["jarvis", "hey jarvis", "ejder", "heijan", "hay", "merhaba", "cervis", "servis"]

def listen():
    r = sr.Recognizer()
    r.energy_threshold = 3500 # Mikrofon hassasiyeti
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Dinleniyor...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
            query = r.recognize_google(audio, language='tr-TR').lower()
            print(f"Söylenen: {query}")
            return query
        except:
            return ""

if __name__ == "__main__":
    speaker.welcome_stark()
    
    while True:
        query = listen()
        
        # Uyandırma kelimesi kontrolü
        if any(word in query for word in WAKE_WORDS):
            
            # --- ASİSTANI YENİDEN BAŞLATMA ---
            if "kendini" in query and "yeniden başlat" in query:
                speaker.speak("Sistemlerimi tazeleyip hemen dönüyorum Stark.")
                os.execv(sys.executable, ['python'] + sys.argv)

            # --- MÜZİK KONTROLLERİ ---
            elif "değiştir" in query or "geç" in query:
                pyautogui.press('nexttrack')
                speaker.speak("Sıradaki parça.")
                
            elif "durdur" in query or "duraklat" in query or "devam" in query:
                pyautogui.press('playpause')
                speaker.speak("Müzik kontrol edildi.")
                
            # --- UYGULAMA VE SİSTEM İŞLEMLERİ (Aç, Kapat, PC Yeniden Başlat) ---
            elif any(x in query for x in ["aç", "başlat", "kapat", "durdur", "yeniden başlat"]):
                result = jarvis_engine.open_app(query)
                speaker.speak(result)
                
            # --- SEKME KAPATMA ---
            elif "sekme" in query and "kapat" in query:
                pyautogui.hotkey('ctrl', 'w')
                speaker.speak("Sekme kapatıldı.")
                
            # --- ASİSTANI KAPATMA ---
            elif "kendini kapat" in query:
                speaker.speak("Görüşmek üzere Stark. Sistemler devredışı.")
                break
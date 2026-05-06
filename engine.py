import os

def open_app(command):
    command = command.lower()
    
    # CS2 ve Google'ın yanlış algıladığı tüm varyasyonlar
    cs_variants = ["cs2", "cs 2", "counter strike", "cf 2", "cf2", "cf", "sefe", "heijan", "ejder"]

    # --- BİLGİSAYARI YENİDEN BAŞLATMA ---
    if "bilgisayarı" in command and "yeniden başlat" in command:
        os.system("shutdown /r /t 1")
        return "Bilgisayar yeniden başlatılıyor Stark. Görüşmek üzere."

    # --- CS2 DURDURMA / KAPATMA ---
    if any(k in command for k in ["durdur", "kapat", "bitir", "sonlandır"]):
        if any(v in command for v in cs_variants):
            try:
                os.system("taskkill /f /im cs2.exe")
                return "Counter-Strike 2 sistemden temizlendi Stark."
            except Exception as e:
                return f"Durdurma hatası: {e}"

    # --- CS2 AÇMA ---
    if any(a in command for a in ["aç", "başlat", "çalıştır"]):
        if any(v in command for v in cs_variants):
            try:
                os.startfile("steam://rungameid/730")
                return "Counter-Strike 2 başlatılıyor Stark."
            except Exception as e:
                return f"CS2 başlatılamadı: {e}"
            
    return "Komutu tam olarak anlayamadım efendim."
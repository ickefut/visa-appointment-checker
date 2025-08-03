import os
import time
from visa_checker import VisaChecker

def main():
    while True:
        print("\n🕒 Yeni kontrol başlatılıyor...\n")

        checker = VisaChecker()
        captcha_path = None

        try:
            captcha_path = checker.go_to_page_and_get_captcha()

            if captcha_path:
                captcha_text = checker.read_captcha_with_openai(captcha_path)

                if captcha_text:
                    checker.fill_captcha_and_continue(captcha_text)
                    checker.fill_form_fields()
                else:
                    print("❌ CAPTCHA okunamadı.")
            else:
                print("❌ CAPTCHA alınamadı.")

        except Exception as e:
            print(f"❌ Genel hata: {e}")

        finally:
            checker.close_browser()

            if captcha_path and os.path.exists(captcha_path):
                os.remove(captcha_path)
                print("🗑️ CAPTCHA resmi silindi.")

        print("🕓 10 dakika bekleniyor...\n")
        time.sleep(600)  # 10 dakika

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("🛑 İşlem kullanıcı tarafından durduruldu.")

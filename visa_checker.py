import os
import base64
import uuid
import time
from dotenv import load_dotenv
from openai import OpenAI
from playwright.sync_api import sync_playwright

class VisaChecker:
    def __init__(self):
        load_dotenv()
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.page = self.browser.new_page()
        print("✅ Tarayıcı başlatıldı.")

    def go_to_page_and_get_captcha(self):
        print("🌐 Siteye gidiliyor...")
        self.page.goto("https://it-tr-appointment.idata.com.tr/tr")

        print("🔍 CAPTCHA bulunuyor...")
        try:
            captcha = self.page.locator("//img[contains(@class, 'imageCaptcha')]")
            captcha.wait_for(timeout=15000)
            src = captcha.get_attribute("src")

            if not src or not src.startswith("data:image"):
                print("❌ CAPTCHA base64 alınamadı.")
                return None

            filename = f"{uuid.uuid4()}.png"
            filepath = os.path.join(os.getcwd(), "captcha_images", filename)
            os.makedirs(os.path.dirname(filepath), exist_ok=True)

            with open(filepath, "wb") as f:
                f.write(base64.b64decode(src.split(",")[1]))

            print(f"✅ CAPTCHA kaydedildi: {filepath}")
            return filepath

        except Exception as e:
            print(f"❌ CAPTCHA indirilemedi: {e}")
            return None

    def read_captcha_with_openai(self, image_path):
        print("📤 CAPTCHA OpenAI'ye gönderiliyor...")
        with open(image_path, "rb") as f:
            image_data = f.read()

        base64_image = base64.b64encode(image_data).decode("utf-8")
        client = OpenAI()

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{base64_image}"}},
                        {"type": "text", "text": "Bu CAPTCHA’daki karakterleri düz string olarak oku."}
                    ]
                }
            ],
            max_tokens=10
        )

        result = response.choices[0].message.content.strip()
        print(f"✅ CAPTCHA içeriği: {result}")
        return result

    def fill_captcha_and_continue(self, captcha_text):
        try:
            self.page.fill("#mailConfirmCodeControl", captcha_text)
            print("✍️ CAPTCHA yazıldı.")

            self.page.click("#confirmationbtn")
            print("➡️ Randevu Al butonuna tıklandı.")

            self.page.wait_for_selector("#city", timeout=10000)
            print("✅ Sonraki sayfa yüklendi.")
            time.sleep(5)
        except Exception as e:
            print(f"❌ CAPTCHA sonrası sayfa geçişi başarısız: {e}")

    def fill_form_fields(self):
        try:
            selections = {
                "#city": "Trabzon",
                "#office": "Trabzon Ofis",
                "#getapplicationtype": "Genel",
                "#officetype": "STANDART"
            }

            for selector, label in selections.items():
                print(f"🔘 {label} seçiliyor...")
                self.page.locator(selector).wait_for(state="visible", timeout=15000)
                self.page.select_option(selector, label=label)

            print("👤 Kişi sayısı: 1 kişi seçiliyor...")
            select_boxes = self.page.locator("select#totalPerson")
            for i in range(select_boxes.count()):
                box = select_boxes.nth(i)
                if box.is_visible():
                    box.select_option("1")
                    self.page.evaluate("""() => {
                        const select = document.querySelector("select#totalPerson");
                        select.dispatchEvent(new Event('change', { bubbles: true }));
                    }""")
                    box.press("Tab")
                    time.sleep(2)
                    break

            print("✅ Tüm alanlar dolduruldu.")
            self.check_appointment_status()

        except Exception as e:
            print(f"❌ Form doldurma hatası: {e}")

    def check_appointment_status(self):
        print("🔍 Checking appointment status...")

        try:
            danger_alert = self.page.locator("div.alert.alert-danger")
            if danger_alert.count() > 0:
                danger_alert.first.wait_for(timeout=5000)
                msg = danger_alert.first.inner_text().strip()
                print(f"📢 System message (no appointment): {msg}")
                return
        except Exception:
            pass  # Devam et

        try:
            date_box = self.page.locator("div#drs label.form-control")
            if date_box.count() > 0:
                date_box.first.wait_for(timeout=5000)
                date_text = date_box.first.inner_text().strip()
                print(f"✅ Nearest available appointment date: {date_text}")
                return
        except Exception:
            print("❌ Could not find any date or alert message in DOM.")

        print("❓ Uncertain status: Page may not have fully loaded or expected content is missing.")

    def close_browser(self):
        self.browser.close()
        self.playwright.stop()
        print("🧹 Tarayıcı kapatıldı.")

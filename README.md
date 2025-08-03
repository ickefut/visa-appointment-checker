# 🇹🇷 Vize Randevu Takip Botu | 🇬🇧 Visa Appointment Tracker Bot

Bu proje, **Türkiye'deki İDATA vize başvuru sistemi** üzerinde **randevu uygunluğunu otomatik olarak kontrol eden** bir Python uygulamasıdır.  
This project is a Python automation tool that **automatically checks visa appointment availability** on the Turkish [idata.com.tr](https://idata.com.tr) system.

---

## 🔍 Özellikler | Features

- ⏱️ **Her 30 dakikada bir** otomatik kontrol (kontrol aralığı ayarlanabilir)  
  Runs **every 30 minutes** (configurable interval)
- 🤖 **CAPTCHA çözücü**: Görsel CAPTCHA'lar GPT-4o ile çözümlenir  
  **Solves visual CAPTCHAs** using GPT-4o
- 📢 **Randevu bulunursa anında Telegram bildirimi**  
  **Sends instant Telegram alert** if appointment is available
- ⌛ **6 saatte bir durum mesajı**: Eğer 6 saat boyunca randevu açılmazsa bilgilendirme yapılır  
  Sends a **status update every 6 hours** if no appointment is found
- 🧼 CAPTCHA görselleri çözüldükten sonra otomatik olarak silinir  
  CAPTCHA images are **deleted automatically** after use
- 💻 Terminal üzerinden sessiz ve arka planda çalışacak şekilde tasarlanmıştır  
  Designed to run quietly in the **background from terminal**

---

## 📁 Kurulum Adımları | Setup Instructions

### 1. Gerekli kütüphaneleri yükleyin | Install Dependencies

```bash
pip install -r requirements.txt

Gerekenler / Requirements:
Python 3.10+
Playwright
OpenAI API Key (GPT-4o erişimi)

2. .env dosyasını oluşturun | Create .env file
Proje dizinine .env adında bir dosya oluşturun ve içine aşağıdakini yazın:
OPENAI_API_KEY=your_openai_key_here
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_or_group_chat_id

▶️ Nasıl Çalışır? | How It Works
Script belirlenen aralıklarla (ör. 30 dk) hedef web sitesini ziyaret eder.
Visits the website at regular intervals (e.g., every 30 min)
CAPTCHA görselini indirir ve OpenAI GPT-4o Vision ile çözer.
Downloads and solves CAPTCHA using OpenAI GPT-4o Vision
Site formunda gerekli seçimleri yapar ve randevu durumunu kontrol eder.
Submits form selections and checks appointment availability
Sonuca göre:
Based on the result:
✅ Randevu bulunursa anında Telegram bildirimi gönderilir
Sends instant alert if an appointment is available
❌ Randevu bulunmazsa, her 6 saatte bir “6 saattir herhangi bir randevu bulunamadı” mesajı gönderilir
Sends “no appointment in last 6 hours” message if none are found
CAPTCHA resmi çözüldükten sonra otomatik olarak silinir
CAPTCHA images are deleted after decoding
🛑 Dikkat | Disclaimer
Bu uygulama yalnızca kişisel kullanım ve eğitim amaçlıdır.
This app is intended for personal and educational use only.
Web sitesinin kullanım koşullarını ihlal etmeyiniz.
Do not violate the website’s terms of use.
Geliştirici, botun kullanımından doğabilecek herhangi bir sorumluluğu kabul etmez.
The developer accepts no responsibility for how this bot is used.
💡 Geliştirme | Development Ideas
Daha kapsamlı bir arayüz
More user-friendly interface
CAPTCHA çözümünde alternatif yöntemler (ör. OCR + model)
Alternative CAPTCHA solving (e.g., OCR-based)
Anlık sesli bildirimler
Sound-based alerts
Çoklu kullanıcı desteği
Multi-user support
📷 Ekran Görüntüleri | Screenshots
(Opsiyonel olarak terminal çıktıları veya Telegram mesajları buraya eklenebilir)
(Optional: add terminal outputs or Telegram messages here)
📦 Proje Yapısı | Project Structure
visa_checker_project/
├── visa_checker.py         # Ana script | Main script
├── notifier.py             # Telegram mesajı gönderici | Sends Telegram alerts
├── captcha_solver.py       # CAPTCHA çözüm fonksiyonu | Solves CAPTCHA
├── .env                    # Gizli anahtarlar | Environment variables
├── .gitignore              # Yüklenmeyecek dosyalar | Ignored files
├── README.md               # Açıklamalar | This file
├── requirements.txt        # Gerekli kütüphaneler | Python dependencies
└── captcha_images/         # CAPTCHA görselleri | CAPTCHA image cache
📬 İletişim | Contact
Herhangi bir öneri veya katkı için lütfen GitHub Issues üzerinden iletişime geçin.
Feel free to open an issue or contribute with a pull request!

---

İstersen bu `README.md` dosyasını oluşturup `.env` ve diğer özel dosyaları `.gitignore` içinde gizledikten sonra GitHub’a yükleyebilirim. Devam etmek istersen adım adım yardımcı olurum.
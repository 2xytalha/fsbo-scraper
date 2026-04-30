# FSBO Scraper - Sahibinden İlan Botu 🏠

Sahibinden.com üzerinden "Sahibinden" (Emlak) ilanlarını otomatik olarak toplayan, kullanıcı dostu arayüze sahip ve anti-bot sistemlerini atlatabilen profesyonel bir masaüstü uygulamasıdır. 

*(Not: Bu proje henüz geliştirme aşamasındadır.)*

## 🌟 Özellikler

- **Modern ve Kullanıcı Dostu Arayüz:** `customtkinter` kullanılarak geliştirilmiş, karanlık tema (dark mode) destekli modern arayüz.
- **Gelişmiş Bot Koruması Atlatma:** `undetected-chromedriver` ve insan benzeri davranış algoritmaları (rastgele beklemeler, kaydırmalar) sayesinde Cloudflare ve bot korumalarını aşar.
- **Akıllı CAPTCHA Yönetimi:** CAPTCHA veya giriş ekranı tespit edildiğinde otomatik olarak duraklayıp kullanıcıdan manuel çözmesini bekler, ardından işleme kaldığı yerden devam eder.
- **Inline Enrichment (Detaylı Veri Çekimi):** İlan detay sayfalarını yeni bir sekmede açarak **Satıcı Adı** ve **Telefon Numarası** bilgilerini ana arama sayfasını bozmadan arka planda çeker.
- **Gerçek Zamanlı Takip:** Arayüz üzerinden canlı log takibi, ilerleme çubuğu ve durum güncellemeleri.
- **Excel Dışa Aktarma:** Toplanan verileri otomatik olarak formatlanmış, hizalanmış ve Türkçe başlıklandırılmış bir Excel (`.xlsx`) dosyası olarak kaydeder (`pandas` ve `openpyxl` ile).

## 🛠 Kullanılan Teknolojiler

- **Dil:** Python 3
- **GUI:** CustomTkinter
- **Scraping:** Selenium, undetected-chromedriver
- **Veri İşleme:** Pandas, Openpyxl

## 📂 Proje Yapısı

- `main.py`: Uygulamanın ana başlangıç dosyası.
- `gui/app_window.py`: Grafiksel kullanıcı arayüzü (GUI) bileşenleri ve mantığı.
- `scraper/engine.py`: Tarayıcı yönetimi, veri çekme, bot atlatma ve CAPTCHA yönetimi işlemlerini yapan çekirdek motor.
- `scraper/selectors.py`: Sahibinden.com için gerekli CSS seçicileri (Selectors).
- `utils/exporter.py`: Çekilen verilerin biçimlendirilmiş Excel dosyasına dönüştürülme işlemleri.
- `requirements.txt`: Projenin bağımlılıkları.
- `run.sh`: Projeyi hızlıca başlatmak için bash betiği.

## 🚀 Kurulum ve Çalıştırma

### 1. Gereksinimleri Yükleyin
Proje dizininde bir sanal ortam (virtual environment) oluşturmanız ve gerekli kütüphaneleri yüklemeniz önerilir:

```bash
# Sanal ortam oluşturma
python -m venv venv

# Sanal ortamı aktifleştirme (Linux/Mac)
source venv/bin/activate
# Windows için: venv\Scripts\activate

# Bağımlılıkları yükleme
pip install -r requirements.txt
```

### 2. Uygulamayı Başlatın
Aşağıdaki komutlardan biriyle uygulamayı başlatabilirsiniz:

```bash
python main.py
# veya
./run.sh
```

## 🎯 Kullanım

1. Uygulamayı başlattığınızda açılan pencerede **"Search URL"** kısmına Sahibinden.com'daki arama sonucunun linkini yapıştırın (Örn: Sadece sahibinden olan satılık daireler).
2. İsterseniz **Settings** altından maksimum sayfa sayısını ve "Headless Mode" (Arka planda çalışma) seçeneğini ayarlayın.
3. **Start Scraping** butonuna basarak işlemi başlatın.
4. Log ekranından anlık olarak hangi sayfaların ve ilanların çekildiğini takip edin.
5. Herhangi bir CAPTCHA çıkarsa sistem duraklar. Tarayıcı üzerinden CAPTCHA'yı çözüp **Resume** butonuna basarak devam edebilirsiniz.
6. İşlem bittiğinde **Save to Excel** butonuna basarak verileri bilgisayarınıza kaydedin.

## ⚠️ Uyarılar ve Yasal Bilgilendirme

Bu araç yalnızca eğitim ve kişisel araştırma amacıyla geliştirilmiştir. Web sitelerinden otomatik veri çekmek (scraping), ilgili sitelerin kullanım koşullarına (Terms of Service) aykırı olabilir. Bu yazılımın kullanımından doğabilecek tüm sorumluluk kullanıcıya aittir.

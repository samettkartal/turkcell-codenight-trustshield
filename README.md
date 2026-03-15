# Turkcell TrustShield - Şüpheli İşlem ve Risk Case Yönetimi Platformu

![Turkcell Code Night](https://img.shields.io/badge/Turkcell%20Code%20Night%20Ankara-5.-green.svg)
![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![React](https://img.shields.io/badge/React-19.2-blue.svg)
![Vite](https://img.shields.io/badge/Vite-7.2-yellow.svg)

**Turkcell Code Night Ankara** yarışmasında **5. olduğumuz** projedir.

## Proje Hakkında

Turkcell TrustShield, Turkcell'in sunduğu çeşitli servislerden (Paycell, BiP, Superonline, TV+ vb.) gelen kullanıcı etkileşimlerini (event) tek bir merkezde toplayan veri odaklı (data-driven) bir risk değerlendirme platformudur. Sistem, gelen sinyalleri analiz eder, dinamik kural motoru yardımıyla kullanıcının risk profilini günceller ve olası dolandırıcılık (fraud) durumlarında aksiyon alarak ilgili case'leri oluşturur. 

Yazılım içinde alınan aksiyonlar BiP üzerinden kullanıcıyı bilgilendirme (mock) simülasyonu içerecek şekilde kurgulanmış olup; alınan tüm kararlar, tetiklenen kurallar ve bastırılan (suppressed) aksiyonlarla beraber denetime açık (audit_trail) bir biçimde kaydedilmektedir.

## Temel Özellikler

- **Olay (Event) Yönetimi:** Servislerden (Paycell, TV+ vb.) gelen her işlem (event) eşzamanlı olarak asimile edilir.
- **Dinamik Risk Profili (State):** Kullanıcıların anlık risk skoru hesaplanır; seviyeleri (LOW/MEDIUM/HIGH) düzenli olarak izlenir.
- **Risk Kural Motoru:** Risk analizlerine dair koşullar (Örn: BiP yeni cihaz + Yüksek IP Riski) donanım (hard-code) kodlara bağlı kalmaksızın arayüzden/veritabanından dinamik olarak yönetilebilir.
- **Aksiyon ve Karar Yönetimi:** Kuralların tetiklenmesi durumunda bir veya birden fazla aksiyon eyleme dönüştürülür (örn:`FORCE_2FA`, `PAYMENT_REVIEW`, `OPEN_FRAUD_CASE`) öncelik sırasına göre karar kaydı alınır (Audit Log).
- **Fraud Case Yönetimi:** Belirlli kurallar kapsamında case (inceleme kaydı) açılır. Case içerikleri üzerinden geçmiş kontrolü sağlanır.
- **Yönetim ve İzleme Ekranı (Dashboard):** Gelen eventlerin, aktif risk profili olan kullanıcıların, açık fraud case’lerin ve genel kararların tek ekrandan analizini sağlayan modern kullanıcı arayüzü.

## Teknolojiler

- **Backend:** Python, FastAPI, SQLAlchemy, SQLite (Veritabanı)
- **Frontend:** React, React Router, Vite, Tailwind CSS, Recharts, Lucide React
- **Veri & Mimarisi:** Etkin kural motoru mimarisi, RESTful APi yapısı

## Kurulum ve Çalıştırma

Gereksinimler:
- Python 3.8+
- Node.js (Vite & React için)

### 1- Repoyu Klonlayın

```bash
git clone <repository_url>
cd turkcell
```

### 2- Otomatik Başlatma İşlemi (Windows İçin)

Proje root dizininde yer alan `start_project.bat` dosyasına tıklayarak veya komut satırı üzerinden çalıştırarak projeyi anında başlatabilirsiniz. Bu işlem bir pencerede backend API'sini diğerinde frontend arayüzünü eşzamanlı çalıştıracaktır.

```cmd
start_project.bat
```

### 3- Manuel Başlatma (Alternatif)

**Backend'i Çalıştırmak İçin:**

```bash
# Gerekli kütüphaneleri yükleyin (Eğer sanal ortam kullanacaksanız önce etkinleştirin)
pip install fastapi uvicorn sqlalchemy setuptools

# Uvicorn ile API'yi başlatın (Root dizinde çalıştırın)
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```
Backend servisine tarayıcınız aracılığı ile `http://127.0.0.1:8000/docs` üzerinden ulaşıp Swagger API arayüzünü inceleyebilirsiniz.

**Frontend'i Çalıştırmak İçin:**

```bash
cd frontenddeneme

# Bağımlılıkları yükleyin
npm install

# Geliştirme sunucusunu çalıştırın
npm run dev
```

Ekranda beliren Local(localhost) adresinden (genellikle `http://localhost:5173/`) uygulamaya giriş yapabilirsiniz.

## Lisans ve Telif Hakkı
Bu proje Turkcell Code Night Ankara için özel olarak tasarlanıp geliştirilmiştir. Açık kaynak kapsamında değildir.

# 📡 SubTrack — Subscription Tracker

Platform informasi dan direktori layanan subscription digital Indonesia.

## 🛠️ Teknologi
- **Backend**: Django 5.x (Python)
- **Database**: SQLite
- **Frontend**: HTML, CSS (tanpa framework tambahan)
- **Arsitektur**: MVT (Model-View-Template)

## 📁 Struktur Folder
```
subscription_tracker/
├── subscription_tracker/   # Konfigurasi project (settings, urls)
├── tracker/                # App utama
│   ├── models.py           # Model: Category, Subscription, Tip
│   ├── views.py            # Semua view (public + admin)
│   ├── urls.py             # URL routing
│   ├── forms.py            # Form CRUD
│   ├── admin.py            # Django admin config
│   └── fixtures/           # Data awal
├── templates/
│   ├── tracker/            # Template halaman publik
│   └── admin_panel/        # Template dashboard admin
├── static/                 # CSS, JS, gambar
├── manage.py
└── README.md
```

## ⚙️ Instalasi & Menjalankan

### 1. Clone / Extract project
```bash
cd subscription_tracker
```

### 2. Buat virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install django
```

### 4. Jalankan migrasi database
```bash
python manage.py migrate
```

### 5. Load data awal (opsional)
```bash
python manage.py loaddata tracker/fixtures/initial_data.json
```

### 6. Buat akun admin
```bash
python manage.py createsuperuser
```
Atau gunakan akun default:
- **Username**: `admin`
- **Password**: `admin123`

### 7. Jalankan server
```bash
python manage.py runserver
```

Buka browser: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## 🌐 Halaman Aplikasi

### Publik (tanpa login)
| URL | Deskripsi |
|-----|-----------|
| `/` | Landing page + direktori subscription |
| `/subscription/<id>/` | Detail layanan |
| `/about/` | Halaman tentang aplikasi |

### Admin (harus login)
| URL | Deskripsi |
|-----|-----------|
| `/admin-panel/login/` | Halaman login admin |
| `/admin-panel/` | Dashboard utama |
| `/admin-panel/subscriptions/` | Kelola subscription (CRUD) |
| `/admin-panel/kategori/` | Kelola kategori (CRUD) |
| `/admin-panel/tips/` | Kelola tips (CRUD) |

## ✅ Fitur
- **Halaman Publik**: Landing page, direktori subscription, filter kategori, pencarian, halaman detail, tentang
- **Dashboard Admin**: Statistik, kelola subscription/kategori/tips dengan CRUD lengkap
- **Proteksi**: Dashboard hanya bisa diakses setelah login sebagai admin/staff
- **Data Awal**: 8 layanan, 5 kategori, 4 tips tersedia langsung setelah install

## 👤 Akun Default
- Username: `admin`
- Password: `admin123`

> ⚠️ Ganti password setelah deployment ke production!

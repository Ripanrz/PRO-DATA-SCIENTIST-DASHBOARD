# 🚀 PRO-DATA SCIENTIST DASHBOARD

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.0%2B-green)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple)
![OpenRouter](https://img.shields.io/badge/AI-OpenRouter-orange)

**PRO-DATA SCIENTIST DASHBOARD** adalah asisten cerdas berbasis web yang dibangun untuk mempermudah pekerjaan Data Scientist, Engineer, dan Developer. Aplikasi ini mengintegrasikan kekuatan **LLM (Large Language Models)** melalui OpenRouter API GROK dengan antarmuka web modern untuk melakukan analisis data, peringkasan dokumen, dan *code review* secara otomatis.

---

## 📸 Tampilan Antarmuka

![Tampilan Dashboard](PRO-DATA%20SCIENTIST%20DASHBOARD/picture/127.0.0.1_5001.png)
> Dashboard memiliki desain futuristik dengan gradasi Biru-Hijau, mendukung *Drag & Drop* file, dan respons yang terformat rapi (Monospace untuk kode).

---

## ✨ Fitur Utama

Aplikasi ini dirancang dengan 5 mode operasi utama:

### 1. 💬 Chatbot Cerdas dengan Memori
* Berdiskusi layaknya dengan rekan kerja manusia.
* Memiliki konteks memori jangka pendek untuk percakapan yang berkelanjutan.
* Fallback otomatis ke mode chat jika tidak ada file yang diunggah.

### 2. 📊 Auto-EDA (Exploratory Data Analysis)
* **Input:** File CSV atau Excel (`.xlsx`).
* **Output:** AI membaca struktur data, mengecek *missing values*, statistik deskriptif, dan memberikan *insight* bisnis atau teknis secara instan tanpa perlu coding manual.

### 3. 📄 Peringkas Dokumen (Document Summarizer)
* **Input:** File PDF atau Text (`.txt`).
* **Output:** Ringkasan poin-poin penting dari jurnal ilmiah, proposal, atau laporan panjang (mendukung hingga 10.000 karakter).

### 4. 💻 Code Reviewer & Debugger
* **Input:** File kode Python (`.py`), Pine Script, C++, dll.
* **Output:** Analisis *bug*, celah keamanan, dan saran optimasi kode agar lebih efisien dan *clean*.

### 5. 🌐 Web Content Reader
* **Input:** URL Artikel/Berita.
* **Output:** Scraping konten website secara otomatis dan merangkum isinya untuk Anda.

---

## 🛠️ Teknologi yang Digunakan

* **Backend:** Python (Flask)
* **Frontend:** HTML5, CSS3, Bootstrap 5 (Modern UI dengan *Chat Bubbles*)
* **Data Processing:** Pandas, NumPy
* **File Handling:** PyPDF2 (PDF Parsing), BeautifulSoup4 (Web Scraping)
* **AI Integration:** Requests (REST API ke OpenRouter/Grok-4)

---

## 🚀 Cara Instalasi & Menjalankan

Ikuti langkah berikut untuk menjalankan proyek ini di komputer lokal Anda:

### 1. Clone Repository
```bash
git clone [https://github.com/Ripanrz/PRO-DATA-SCIENTIST-DASHBOARD](https://github.com/Ripanrz/PRO-DATA-SCIENTIST-DASHBOARD)
cd PRO-DATA-SCIENTIST-DASHBOARD

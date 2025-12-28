# 🛡️ Quantum Readiness Scanner 2025

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active_Prototype-orange)

**Mini Audit Tool untuk menganalisis kesiapan infrastruktur web terhadap ancaman Komputasi Kuantum (Post-Quantum Cryptography Audit).**

---

## 📖 Latar Belakang
Komputer kuantum di masa depan (Q-Day) mengancam keamanan kriptografi standar saat ini (RSA/ECC) melalui *Shor's Algorithm*. Project ini dibuat untuk memetakan seberapa banyak website (studi kasus: Kampus & BUMN Indonesia) yang masih menggunakan algoritma *Quantum Vulnerable*.

## 🚀 Fitur Utama
* ✅ **Automated SSL Inspection:** Mengambil detail sertifikat massal tanpa login (Non-intrusive / Passive Scan).
* ✅ **Quantum Risk Logic:** Mengklasifikasikan algoritma:
  * 🔴 **Critical:** Protokol usang (TLS 1.0/1.1).
  * 🟠 **High Risk:** RSA/ECC (Rentan terhadap Komputer Kuantum).
  * 🟢 **Quantum Safe:** Menggunakan algoritma PQC (Kyber/Dilithium).
* ✅ **Reporting:** Export hasil audit otomatis ke CSV.
* ✅ **Interactive Dashboard:** Visualisasi data modern menggunakan Streamlit.

## 📸 Preview Dashboard
![Dashboard Preview](docs/dashboard_preview.png)

---

## 📂 Struktur Project
```text
quantum-readiness-scanner/
├── data/                  # Tempat hasil scan (CSV) disimpan
├── docs/                  # Dokumentasi & Screenshot
├── src/
│   ├── scanner.py         # Engine utama (Python Script)
│   └── dashboard.py       # UI Visualisasi (Streamlit)
├── targets.txt            # Daftar URL target audit
├── requirements.txt       # Daftar library python
└── README.md              # Dokumentasi ini
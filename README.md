# 🛡️ Quantum Readiness Scanner 2025

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

**Mini Audit Tool untuk menganalisis kesiapan infrastruktur web terhadap ancaman Komputasi Kuantum (Post-Quantum Cryptography Audit).**

## 📋 Deskripsi Proyek
Proyek ini dikembangkan sebagai solusi Audit TI End-to-End untuk memindai website (Kampus/BUMN) dan mendeteksi penggunaan algoritma kriptografi klasik (RSA/ECC) yang rentan terhadap serangan komputer kuantum (*Shor's Algorithm*).

Tools ini mencakup:
1. **Scanner Engine:** Script Python untuk inspeksi SSL/TLS secara massal.
2. **Quantum Risk Logic:** Algoritma penilaian risiko berdasarkan *Cipher Suite*.
3. **Interactive Dashboard:** Visualisasi data menggunakan Streamlit.

## 🚀 Fitur Utama
* ✅ **Automated SSL Inspection:** Mengambil detail sertifikat tanpa login (Non-intrusive).
* ✅ **Quantum Logic Analysis:** Mengklasifikasikan algoritma menjadi *Vulnerable* atau *Quantum-Safe*.
* ✅ **Reporting:** Export hasil audit otomatis ke CSV.
* ✅ **Visualization:** Dashboard interaktif untuk presentasi manajemen.

## 📸 Demo & Screenshot
*(Tempel Screenshot Dashboard Anda di sini)*
![Dashboard Preview](docs/dashboard_preview.png)

## 🛠️ Instalasi & Penggunaan

### 1. Clone Repository
```bash
git clone [https://github.com/username-anda/quantum-readiness-scanner.git](https://github.com/username-anda/quantum-readiness-scanner.git)
cd quantum-readiness-scanner
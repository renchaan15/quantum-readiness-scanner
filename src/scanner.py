import ssl
import socket
import pandas as pd
import datetime
import os
from urllib.parse import urlparse

# --- KONFIGURASI WARNA TERMINAL (Biar terlihat hacker-style) ---
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'

# --- LOGIKA QUANTUM READINESS ---
def assess_quantum_risk(cipher_name, protocol_version):
    """
    Menentukan status keamanan Post-Quantum.
    Logic:
    - RSA/ECC/ECDHE: Vulnerable (Bisa dipecahkan Shor's Algorithm)
    - Kyber/Dilithium: Quantum Safe (Sangat jarang saat ini)
    """
    risk_level = "UNKNOWN"
    notes = ""

    # Cek Algoritma Kunci
    if "RSA" in cipher_name or "ECDHE" in cipher_name or "ECDSA" in cipher_name:
        risk_level = "HIGH (Quantum Vulnerable)"
        notes = "Menggunakan Kriptografi Klasik (RSA/ECC). Tidak aman terhadap Komputer Kuantum."
    else:
        # Jika nanti ada algoritma baru (simulasi)
        risk_level = "LOW (Potentially Safe)"
        notes = "Algoritma tidak teridentifikasi sebagai RSA/ECC standar."

    # Cek Protokol Usang
    if protocol_version in ['TLSv1', 'TLSv1.1']:
        risk_level = "CRITICAL"
        notes = "Protokol TLS Usang + Quantum Vulnerable."
        
    return risk_level, notes

# --- FUNGSI UTAMA SCANNER ---
def get_ssl_details(hostname, port=443):
    context = ssl.create_default_context()
    conn = context.wrap_socket(socket.socket(socket.AF_INET), server_hostname=hostname)
    conn.settimeout(5.0) # Timeout 5 detik agar tidak hang

    try:
        conn.connect((hostname, port))
        cert = conn.getpeercert()
        cipher = conn.cipher() # ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)
        
        # Ekstrak Data Penting
        cipher_suite = cipher[0]
        tls_version = cipher[1]
        
        # Analisis Risiko
        risk, notes = assess_quantum_risk(cipher_suite, tls_version)
        
        return {
            "Target": hostname,
            "Status": "Success",
            "TLS Version": tls_version,
            "Cipher Suite": cipher_suite,
            "Quantum Risk": risk,
            "Notes": notes,
            "Scan Time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except Exception as e:
        return {
            "Target": hostname,
            "Status": "Failed",
            "TLS Version": "-",
            "Cipher Suite": "-",
            "Quantum Risk": "ERROR",
            "Notes": str(e),
            "Scan Time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    finally:
        conn.close()

# --- EKSEKUSI PROGRAM ---
def main():
    print(f"{Colors.HEADER}=== QUANTUM READINESS SCANNER 2025 ==={Colors.ENDC}")
    print("Memulai proses audit keamanan siber...\n")

    # 1. Baca Target
    try:
        with open('targets.txt', 'r') as f:
            # Membersihkan whitespace dan baris kosong
            targets = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"{Colors.FAIL}[!] File targets.txt tidak ditemukan.{Colors.ENDC}")
        return

    results = []
    
    # 2. Scanning Loop
    total = len(targets)
    for i, url in enumerate(targets):
        # Bersihkan URL (hapus http/https jika ada)
        clean_host = url.replace("https://", "").replace("http://", "").split("/")[0]
        
        print(f"[{i+1}/{total}] Scanning: {Colors.OKBLUE}{clean_host}{Colors.ENDC} ...", end=" ")
        
        data = get_ssl_details(clean_host)
        results.append(data)
        
        # Print status singkat di terminal
        if data['Status'] == 'Success':
            print(f"{Colors.OKGREEN}[DONE]{Colors.ENDC}")
        else:
            print(f"{Colors.FAIL}[FAIL]{Colors.ENDC}")

    # 3. Simpan Hasil
    df = pd.DataFrame(results)
    
    # Buat folder data jika belum ada
    if not os.path.exists('data'):
        os.makedirs('data')
        
    output_file = 'data/audit_results.csv'
    df.to_csv(output_file, index=False)
    
    print(f"\n{Colors.HEADER}=== SCAN SELESAI ==={Colors.ENDC}")
    print(f"Hasil disimpan di: {Colors.WARNING}{output_file}{Colors.ENDC}")
    print(f"Total Target: {total}")
    print(f"Sukses: {len(df[df['Status'] == 'Success'])}")
    print(f"Gagal: {len(df[df['Status'] == 'Failed'])}")

if __name__ == "__main__":
    main()
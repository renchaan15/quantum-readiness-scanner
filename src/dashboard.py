import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Quantum Audit Dashboard 2025",
    page_icon="🛡️",
    layout="wide"
)

# --- JUDUL & HEADER ---
st.title("🛡️ Quantum Readiness Audit Dashboard")
st.markdown("### Monitoring Kesiapan Kriptografi Website Kampus/BUMN Indonesia")
st.markdown("---")

# --- FUNGSI LOAD DATA ---
def load_data():
    # Pastikan path sesuai. Kita asumsikan script dijalankan dari root folder.
    file_path = 'data/audit_results.csv'
    
    if not os.path.exists(file_path):
        st.error(f"File database tidak ditemukan di {file_path}. Jalankan scanner.py dulu!")
        return None
    
    df = pd.read_csv(file_path)
    return df

df = load_data()

if df is not None:
    # --- METRIK UTAMA (ROW 1) ---
    col1, col2, col3, col4 = st.columns(4)

    total_sites = len(df)
    success_scan = len(df[df['Status'] == 'Success'])
    failed_scan = len(df[df['Status'] == 'Failed'])
    
    # Menghitung High Risk (Vulnerable)
    vulnerable_count = len(df[df['Quantum Risk'].str.contains('High|Critical', case=False, na=False)])
    
    col1.metric("Total Target", total_sites)
    col2.metric("Scan Berhasil", success_scan)
    col3.metric("Scan Gagal", failed_scan)
    col4.metric("⚠️ Quantum Vulnerable", f"{vulnerable_count}", delta_color="inverse")

    st.markdown("---")

    # --- GRAFIK VISUALISASI (ROW 2) ---
    c1, c2 = st.columns(2)

    # Filter data sukses saja untuk grafik
    df_success = df[df['Status'] == 'Success']

    with c1:
        st.subheader("Distribusi Risiko Kuantum")
        if not df_success.empty:
            fig_risk = px.pie(df_success, names='Quantum Risk', 
                              title='Persentase Website Vulnerable vs Safe',
                              color_discrete_sequence=px.colors.sequential.RdBu)
            st.plotly_chart(fig_risk, use_container_width=True)
        else:
            st.info("Belum ada data scan berhasil.")

    with c2:
        st.subheader("Versi TLS yang Digunakan")
        if not df_success.empty:
            tls_counts = df_success['TLS Version'].value_counts().reset_index()
            tls_counts.columns = ['TLS Version', 'Count']
            
            fig_tls = px.bar(tls_counts, x='TLS Version', y='Count', 
                             color='Count', title='Sebaran Protokol Keamanan',
                             text_auto=True)
            st.plotly_chart(fig_tls, use_container_width=True)
        else:
            st.info("Belum ada data scan berhasil.")

    # --- TABEL DATA DETAIL (ROW 3) ---
    st.subheader("📋 Detail Hasil Audit")
    
    # Fitur Filter
    filter_risk = st.selectbox("Filter berdasarkan Risiko:", ["All"] + list(df['Quantum Risk'].unique()))
    
    if filter_risk != "All":
        df_display = df[df['Quantum Risk'] == filter_risk]
    else:
        df_display = df

    st.dataframe(df_display, use_container_width=True)

    # --- TOMBOL DOWNLOAD ---
    csv = df_display.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Laporan Audit (CSV)",
        data=csv,
        file_name='quantum_audit_report_2025.csv',
        mime='text/csv',
    )

    # --- REKOMENDASI AUDIT ---
    st.markdown("---")
    st.subheader("💡 Rekomendasi Audit IT")
    st.info("""
    1. **Upgrade ke TLS 1.3:** Website dengan TLS 1.0/1.1 harus segera di-patch.
    2. **Persiapan PQC (Post-Quantum Cryptography):** Organisasi disarankan mulai inventarisasi aset kriptografi.
    3. **Crypto-Agility:** Pastikan sistem dapat mengganti algoritma enkripsi dengan mudah tanpa merombak infrastruktur total.
    """)

else:
    st.warning("Silakan jalankan scanner terlebih dahulu.")
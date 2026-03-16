# Nama  : Aditias Zulmatoriq
# NIM   : F1D02310031
# Kelas : D

import tkinter as tk
from tkinter import messagebox

def konversi(satuan):
    # Mengambil input dari user
    suhu_str = entry_suhu.get().strip()
    
    # Validasi 1: Memastikan input tidak kosong
    if not suhu_str:
        messagebox.showwarning("Peringatan", "Masukkan suhu terlebih dahulu!")
        return

    try:
        # Validasi 2: Memastikan input berupa angka (float)
        celsius = float(suhu_str)
        
        # Proses Konversi berdasarkan satuan yang dipilih
        if satuan == "Fahrenheit":
            hasil = (celsius * 9/5) + 32
        elif satuan == "Kelvin":
            hasil = celsius + 273.15
        elif satuan == "Reamur":
            hasil = celsius * 4/5
            
        # Menampilkan hasil dengan 2 angka desimal
        teks_hasil = f"{celsius:g} Celsius = {hasil:.2f} {satuan}"
        label_hasil_angka.config(text=teks_hasil)
        
    except ValueError:
        # Menampilkan error jika input bukan angka
        messagebox.showerror("Error", "Input tidak valid!\nHarap masukkan format angka yang benar (gunakan titik untuk desimal).")
        # Mengosongkan label hasil jika terjadi error
        label_hasil_angka.config(text="")

# Inisialisasi Window Utama
root = tk.Tk()
root.title("Konversi Suhu")
root.geometry("400x350")
root.configure(bg="white")
root.resizable(False, False)

# 1. Header Banner
lbl_header = tk.Label(root, text="KONVERSI SUHU", bg="#0ea5e9", fg="white", font=("Arial", 12, "bold"), pady=10)
lbl_header.pack(fill="x", padx=20, pady=(20, 15))

# 2. Area Input
lbl_input = tk.Label(root, text="Masukkan Suhu (Celsius):", bg="white", font=("Arial", 9), anchor="w")
lbl_input.pack(fill="x", padx=20)

# Entry dengan styling border hijau muda (menyerupai desain di screenshot)
entry_suhu = tk.Entry(root, font=("Arial", 11), highlightthickness=1, highlightbackground="#86efac", highlightcolor="#22c55e", bg="#f0fdf4")
entry_suhu.pack(fill="x", padx=20, pady=(5, 15), ipady=5)

# 3. Area Tombol
frame_btn = tk.Frame(root, bg="white")
frame_btn.pack(fill="x", padx=20, pady=(0, 15))

# Mengatur kolom agar tombol terbagi rata
frame_btn.columnconfigure(0, weight=1)
frame_btn.columnconfigure(1, weight=1)
frame_btn.columnconfigure(2, weight=1)

# Menggunakan fungsi lambda untuk mengirim argumen 'satuan' ke fungsi konversi
btn_f = tk.Button(frame_btn, text="Fahrenheit", bg="#0ea5e9", fg="white", font=("Arial", 9), relief="flat", command=lambda: konversi("Fahrenheit"))
btn_f.grid(row=0, column=0, padx=(0, 5), sticky="ew", ipady=3)

btn_k = tk.Button(frame_btn, text="Kelvin", bg="#0ea5e9", fg="white", font=("Arial", 9), relief="flat", command=lambda: konversi("Kelvin"))
btn_k.grid(row=0, column=1, padx=5, sticky="ew", ipady=3)

btn_r = tk.Button(frame_btn, text="Reamur", bg="#0ea5e9", fg="white", font=("Arial", 9), relief="flat", command=lambda: konversi("Reamur"))
btn_r.grid(row=0, column=2, padx=(5, 0), sticky="ew", ipady=3)

# 4. Area Hasil (Dengan efek border kiri warna biru gelap)
frame_result_container = tk.Frame(root, bg="#0284c7") # Warna border kiri (biru gelap)
frame_result_container.pack(fill="x", padx=20, pady=10)

# Frame isi hasil (biru muda) yang diberi jarak (padding) di sebelah kiri
frame_result = tk.Frame(frame_result_container, bg="#e0f2fe")
frame_result.pack(fill="both", expand=True, side="right", padx=(4, 0)) # padx=(4, 0) membuat efek border 4px

lbl_hasil_title = tk.Label(frame_result, text="Hasil Konversi:", bg="#e0f2fe", fg="#0f172a", font=("Arial", 9, "bold"), anchor="w")
lbl_hasil_title.pack(fill="x", padx=15, pady=(15, 5))

label_hasil_angka = tk.Label(frame_result, text="", bg="#e0f2fe", fg="#0f172a", font=("Arial", 10), anchor="w")
label_hasil_angka.pack(fill="x", padx=15, pady=(0, 20))

# Menjalankan aplikasi
root.mainloop()
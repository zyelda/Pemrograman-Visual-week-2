# Nama  : Aditias Zulmatoriq
# NIM   : F1D02310031
# Kelas : D

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def add_placeholder(entry, placeholder_text):
    """Fungsi untuk menambahkan efek placeholder pada Entry widget."""
    entry.insert(0, placeholder_text)
    entry.config(foreground='grey')

    def on_focus_in(event):
        if entry.get() == placeholder_text:
            entry.delete(0, tk.END)
            entry.config(foreground='black')

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder_text)
            entry.config(foreground='grey')

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

def tampilkan_data():
    nama = entry_nama.get().strip()
    nim = entry_nim.get().strip()
    kelas = entry_kelas.get().strip()
    jk = combo_jk.get().strip()

    # Validasi: Memastikan tidak ada field yang kosong atau masih berisi placeholder
    if (not nama or nama == "") or \
       (not nim or nim == "Masukkan NIM") or \
       (not kelas or kelas == "Contoh: TI-2A") or \
       (not jk or jk == "Pilih Jenis Kelamin"):
        messagebox.showwarning("Peringatan", "Semua field harus diisi!")
        return

    # Menampilkan hasil di label
    hasil_teks = f"DATA BIODATA\n\nNama: {nama}\nNIM: {nim}\nKelas: {kelas}\nJenis Kelamin: {jk}"
    label_hasil.config(text=hasil_teks, background="#d1e7dd", foreground="#0f5132", relief="solid", borderwidth=1, anchor="w", justify="left", padding=10)

def reset_data():
    # Mengosongkan field entry dan mengembalikan placeholder
    entry_nama.delete(0, tk.END)
    
    entry_nim.delete(0, tk.END)
    add_placeholder(entry_nim, "Masukkan NIM")
    
    entry_kelas.delete(0, tk.END)
    add_placeholder(entry_kelas, "Contoh: TI-2A")
    
    combo_jk.set("Pilih Jenis Kelamin")
    
    # Mengosongkan label hasil
    label_hasil.config(text="", background="#f8f9fa", borderwidth=0, padding=0)

# Inisialisasi Window Utama
root = tk.Tk()
root.title("Form Biodata Mahasiswa")
root.geometry("400x550")
root.configure(bg="#f8f9fa")
root.resizable(False, False)

# Style configuration
style = ttk.Style()
style.configure("TLabel", background="#f8f9fa", font=("Arial", 10))
style.configure("TButton", font=("Arial", 10))

frame_utama = tk.Frame(root, bg="#f8f9fa", padx=20, pady=20)
frame_utama.pack(fill="both", expand=True)

# Field Nama Lengkap
ttk.Label(frame_utama, text="Nama Lengkap:").pack(anchor="w", pady=(0, 5))
entry_nama = ttk.Entry(frame_utama, width=40)
entry_nama.pack(anchor="w", pady=(0, 15), ipady=3)

# Field NIM
ttk.Label(frame_utama, text="NIM:").pack(anchor="w", pady=(0, 5))
entry_nim = tk.Entry(frame_utama, width=38, relief="flat", highlightbackground="#cccccc", highlightcolor="#007bff", highlightthickness=1)
entry_nim.pack(anchor="w", pady=(0, 15), ipady=4)
add_placeholder(entry_nim, "Masukkan NIM")

# Field Kelas
ttk.Label(frame_utama, text="Kelas:").pack(anchor="w", pady=(0, 5))
entry_kelas = tk.Entry(frame_utama, width=38, relief="flat", highlightbackground="#cccccc", highlightcolor="#007bff", highlightthickness=1)
entry_kelas.pack(anchor="w", pady=(0, 15), ipady=4)
add_placeholder(entry_kelas, "Contoh: TI-2A")

# Field Jenis Kelamin (ComboBox)
ttk.Label(frame_utama, text="Jenis Kelamin:").pack(anchor="w", pady=(0, 5))
combo_jk = ttk.Combobox(frame_utama, values=["Laki-laki", "Perempuan"], state="readonly", width=37)
combo_jk.set("Pilih Jenis Kelamin")
combo_jk.pack(anchor="w", pady=(0, 25), ipady=3)

# Frame untuk Tombol
frame_tombol = tk.Frame(frame_utama, bg="#f8f9fa")
frame_tombol.pack(anchor="w", fill="x", pady=(0, 20))

btn_tampilkan = tk.Button(frame_tombol, text="Tampilkan", bg="#0d6efd", fg="white", relief="flat", padx=15, pady=5, command=tampilkan_data)
btn_tampilkan.pack(side="left", padx=(0, 10))

# PERBAIKAN: Mengubah px dan py menjadi padx dan pady
btn_reset = tk.Button(frame_tombol, text="Reset", bg="#6c757d", fg="white", relief="flat", padx=15, pady=5, command=reset_data)
btn_reset.pack(side="left")

# Label Hasil
label_hasil = ttk.Label(frame_utama, text="", width=40)
label_hasil.pack(anchor="w", fill="x", pady=(10, 0))

# Menjalankan aplikasi
root.mainloop()
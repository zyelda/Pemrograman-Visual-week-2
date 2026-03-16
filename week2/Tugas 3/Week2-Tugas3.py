# Nama  : Aditias Zulmatoriq
# NIM   : F1D02310031
# Kelas : D

import tkinter as tk

def proses_login():
    username = entry_username.get()
    password = entry_password.get()

    # Validasi username dan password
    if username == "admin" and password == "12345":
        # Pesan Sukses (Warna Hijau)
        label_pesan.config(
            text="Login berhasil! Selamat datang, admin.", 
            bg="#d1fae5", # Hijau muda
            fg="#065f46"  # Hijau tua
        )
        # Menyesuaikan border input seperti pada gambar sukses (hijau)
        entry_username.config(highlightbackground="#a7f3d0", highlightcolor="#10b981")
        entry_password.config(highlightbackground="#a7f3d0", highlightcolor="#10b981")
    else:
        # Pesan Gagal (Warna Merah)
        label_pesan.config(
            text="Login gagal! Username atau password\nsalah.", 
            bg="#fee2e2", # Merah muda
            fg="#991b1b"  # Merah tua
        )
        # Menyesuaikan border input seperti pada gambar gagal (merah)
        entry_username.config(highlightbackground="#fecaca", highlightcolor="#ef4444")
        entry_password.config(highlightbackground="#fecaca", highlightcolor="#ef4444")

def reset_form():
    # Mengosongkan input
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    
    # Reset checkbox dan kembalikan password menjadi tersembunyi
    var_tampilkan_pwd.set(0)
    toggle_password()
    
    # Menghilangkan pesan dan mengembalikan border ke warna default
    label_pesan.config(text="", bg="white")
    entry_username.config(highlightbackground="#cccccc", highlightcolor="#007bff")
    entry_password.config(highlightbackground="#cccccc", highlightcolor="#007bff")

def toggle_password():
    # Mengubah opsi 'show' berdasarkan status checkbox
    if var_tampilkan_pwd.get() == 1:
        entry_password.config(show="")
    else:
        entry_password.config(show="*")

# Inisialisasi Window Utama
root = tk.Tk()
root.title("Login")
root.geometry("350x450")
root.configure(bg="white")
root.resizable(False, False)

# 1. Header Banner
lbl_header = tk.Label(root, text="LOGIN", bg="#a855f7", fg="white", font=("Arial", 12, "bold"), pady=10)
lbl_header.pack(fill="x", padx=20, pady=(20, 20))

# 2. Area Input Username
lbl_username = tk.Label(root, text="Username:", bg="white", font=("Arial", 9), anchor="w")
lbl_username.pack(fill="x", padx=20)

entry_username = tk.Entry(root, font=("Arial", 11), highlightthickness=1, highlightbackground="#cccccc", highlightcolor="#007bff")
entry_username.pack(fill="x", padx=20, pady=(5, 15), ipady=5)

# 3. Area Input Password
lbl_password = tk.Label(root, text="Password:", bg="white", font=("Arial", 9), anchor="w")
lbl_password.pack(fill="x", padx=20)

entry_password = tk.Entry(root, font=("Arial", 11), show="*", highlightthickness=1, highlightbackground="#cccccc", highlightcolor="#007bff")
entry_password.pack(fill="x", padx=20, pady=(5, 10), ipady=5)

# 4. Checkbox Tampilkan Password
var_tampilkan_pwd = tk.IntVar()
chk_tampilkan_pwd = tk.Checkbutton(root, text="Tampilkan Password", variable=var_tampilkan_pwd, bg="white", activebackground="white", command=toggle_password, font=("Arial", 9))
chk_tampilkan_pwd.pack(anchor="w", padx=15, pady=(0, 15))

# 5. Area Tombol
frame_btn = tk.Frame(root, bg="white")
frame_btn.pack(fill="x", padx=20, pady=(0, 20))

frame_btn.columnconfigure(0, weight=1)
frame_btn.columnconfigure(1, weight=1)

btn_login = tk.Button(frame_btn, text="Login", bg="#10b981", fg="white", font=("Arial", 10, "bold"), relief="flat", command=proses_login)
btn_login.grid(row=0, column=0, padx=(0, 5), sticky="ew", ipady=5)

btn_reset = tk.Button(frame_btn, text="Reset", bg="#9ca3af", fg="white", font=("Arial", 10, "bold"), relief="flat", command=reset_form)
btn_reset.grid(row=0, column=1, padx=(5, 0), sticky="ew", ipady=5)

# 6. Area Pesan Hasil
label_pesan = tk.Label(root, text="", bg="white", font=("Arial", 9), justify="left", anchor="w", padx=10, pady=10)
label_pesan.pack(fill="x", padx=20)

# Menjalankan aplikasi
root.mainloop()
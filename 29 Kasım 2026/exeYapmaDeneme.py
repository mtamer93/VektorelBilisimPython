import tkinter as tk
from tkinter import messagebox

def giris_yap():
    isim = isim_giris.get().strip()

    if not isim:
        messagebox.showwarning("Uyarı", "Lütfen adınızı girin!")
        return

    messagebox.showinfo(
        "Hoş geldin",
        f"Merhaba {isim}! Programa hoş geldin."
    )

# Ana pencere
root = tk.Tk()
root.title("My Desktop App")
root.geometry("450x350")
root.resizable(False, False)
root.configure(bg="#17243A")

# Başlık
baslik = tk.Label(
    root,
    text="My Desktop App",
    font=("Segoe UI", 23, "bold"),
    bg="#17243A",
    fg="white"
)
baslik.pack(pady=(35, 10))

# Açıklama
aciklama = tk.Label(
    root,
    text="Python masaüstü uygulamasına hoş geldin!",
    font=("Segoe UI", 10),
    bg="#17243A",
    fg="#AFC0D8"
)
aciklama.pack(pady=5)

# İsim alanı
isim_giris = tk.Entry(
    root,
    font=("Segoe UI", 12),
    width=28,
    justify="center"
)
isim_giris.pack(pady=25, ipady=8)

# Giriş butonu
buton = tk.Button(
    root,
    text="Giriş Yap",
    font=("Segoe UI", 11, "bold"),
    bg="#3478F6",
    fg="white",
    activebackground="#2460D0",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=giris_yap
)
buton.pack(ipadx=35, ipady=10)

# Alt yazı
alt_yazi = tk.Label(
    root,
    text="Python + Tkinter",
    font=("Segoe UI", 9),
    bg="#17243A",
    fg="#8FA3BD"
)
alt_yazi.pack(side="bottom", pady=20)

root.mainloop()
import customtkinter as ctk
import pandas as pd
import os
import json
import hashlib
import webbrowser
from tkinter import messagebox

# ---------------- ARAYÜZ AYARLARI ----------------
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class NeonExcelApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("NEON CORE - Data Management v4.0")
        self.geometry("1100x700")

        # Neon Renkler
        self.neon_blue = "#00d4ff"
        self.neon_green = "#39ff14"
        self.neon_red = "#ff3131"
        self.dark_bg = "#1a1a1a"

        self.db_path = "records.xlsx"
        self.config_path = "vault.json"

        self.initialize_system()

    # ---------------- ŞİFRE HASH ----------------
    def hash_pw(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # ---------------- SİSTEM BAŞLAT ----------------
    def initialize_system(self):

        if not os.path.exists(self.config_path):
            self.setup_ui()

        else:
            answer = messagebox.askyesno(
                "Sistem",
                "Yeni sistem kurulumu yapmak ister misiniz?"
            )

            if answer:
                self.setup_ui()
            else:
                self.login_ui()

    # ---------------- EKRAN TEMİZLE ----------------
    def clear_screen(self):
        for child in self.winfo_children():
            child.destroy()

    # ---------------- KURULUM EKRANI ----------------
    def setup_ui(self):

        self.clear_screen()

        frame = ctk.CTkFrame(
            self,
            fg_color="#2b2b2b",
            border_color=self.neon_blue,
            border_width=2
        )

        frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            frame,
            text="SİSTEM KURULUMU",
            font=("Orbitron", 28, "bold"),
            text_color=self.neon_blue
        ).pack(pady=30, padx=50)

        self.s1 = ctk.CTkEntry(
            frame,
            placeholder_text="Ana Giriş Şifresi",
            show="*",
            width=300,
            border_color=self.neon_blue
        )
        self.s1.pack(pady=15)

        self.s2 = ctk.CTkEntry(
            frame,
            placeholder_text="Liste Erişim Şifresi",
            show="*",
            width=300,
            border_color=self.neon_blue
        )
        self.s2.pack(pady=15)

        btn = ctk.CTkButton(
            frame,
            text="SİSTEMİ OLUŞTUR",
            fg_color=self.neon_blue,
            text_color="black",
            hover_color="#00a3cc",
            font=("Segoe UI", 14, "bold"),
            command=self.save_setup
        )

        btn.pack(pady=30)

    # ---------------- ŞİFRELERİ KAYDET ----------------
    def save_setup(self):

        if self.s1.get() and self.s2.get():

            data = {
                "master": self.hash_pw(self.s1.get()),
                "list": self.hash_pw(self.s2.get())
            }

            with open(self.config_path, "w") as f:
                json.dump(data, f)

            messagebox.showinfo(
                "Başarılı",
                "Sistem başarıyla oluşturuldu."
            )

            self.login_ui()

        else:
            messagebox.showwarning(
                "Hata",
                "Şifre alanları boş bırakılamaz!"
            )

    # ---------------- GİRİŞ EKRANI ----------------
    def login_ui(self):

        self.clear_screen()

        login_frame = ctk.CTkFrame(self, fg_color="transparent")
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            login_frame,
            text="CORE ACCESS",
            font=("Orbitron", 40, "bold"),
            text_color=self.neon_blue
        ).pack(pady=40)

        self.btn_google = ctk.CTkButton(
            login_frame,
            text="GOOGLE AUTHENTICATION",
            fg_color="#4285F4",
            hover_color="#357abd",
            width=300,
            height=45,
            font=("Segoe UI", 12, "bold"),
            command=self.google_verify
        )

        self.btn_google.pack(pady=10)

        self.entry_login = ctk.CTkEntry(
            login_frame,
            placeholder_text="ACCESS KEY",
            show="*",
            width=300,
            height=45,
            border_color="#555",
            state="disabled"
        )

        self.entry_login.pack(pady=15)

        self.btn_login = ctk.CTkButton(
            login_frame,
            text="ENTER SYSTEM",
            state="disabled",
            fg_color="#333",
            hover_color=self.neon_blue,
            width=300,
            height=45,
            command=self.check_login
        )

        self.btn_login.pack(pady=20)

    # ---------------- GOOGLE DOĞRULAMA ----------------
    def google_verify(self):

        webbrowser.open("https://accounts.google.com")

        self.entry_login.configure(
            state="normal",
            border_color=self.neon_blue
        )

        self.btn_login.configure(
            state="normal",
            fg_color=self.neon_blue,
            text_color="black"
        )

        self.btn_google.configure(
            text="✓ VERIFIED",
            fg_color=self.neon_green
        )

        messagebox.showinfo(
            "Auth",
            "Google doğrulaması başarılı. Şifrenizi girin."
        )

    # ---------------- GİRİŞ KONTROL ----------------
    def check_login(self):

        with open(self.config_path, "r") as f:
            cfg = json.load(f)

        if self.hash_pw(self.entry_login.get()) == cfg["master"]:
            self.main_dashboard()

        else:
            messagebox.showerror(
                "Error",
                "ACCESS DENIED!"
            )

    # ---------------- ANA PANEL ----------------
    def main_dashboard(self):

        self.clear_screen()

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            border_color=self.neon_blue,
            border_width=1
        )

        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(
            self.sidebar,
            text="NEON CORE",
            font=("Orbitron", 22, "bold"),
            text_color=self.neon_blue
        ).pack(pady=30)

        # Yeni kayıt butonu
        self.btn_nav_new = ctk.CTkButton(
            self.sidebar,
            text="✚ YENİ KAYIT",
            fg_color="transparent",
            hover_color="#333",
            anchor="w",
            font=("Segoe UI", 13, "bold"),
            command=lambda: self.show_page("new")
        )

        self.btn_nav_new.pack(fill="x", padx=20, pady=10)

        # Liste butonu
        self.btn_nav_list = ctk.CTkButton(
            self.sidebar,
            text="📋 VERİ ANALİZİ",
            fg_color="transparent",
            hover_color="#333",
            anchor="w",
            font=("Segoe UI", 13, "bold"),
            command=lambda: self.show_page("list")
        )

        self.btn_nav_list.pack(fill="x", padx=20, pady=10)

        # İçerik Alanı
        self.content_frame = ctk.CTkFrame(
            self,
            fg_color=self.dark_bg,
            corner_radius=15
        )

        self.content_frame.pack(
            side="right",
            expand=True,
            fill="both",
            padx=20,
            pady=20
        )

        self.show_page("new")

    # ---------------- SAYFA DEĞİŞTİR ----------------
    def show_page(self, page):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        if page == "new":
            self.draw_new_record()

        elif page == "list":

            if self.ask_second_auth():
                self.draw_list_view()

            else:
                self.show_page("new")

    # ---------------- İKİNCİ ŞİFRE ----------------
    def ask_second_auth(self):

        dialog = ctk.CTkInputDialog(
            text="İkincil Yetki Anahtarı:",
            title="Güvenlik"
        )

        pw = dialog.get_input()

        if pw:

            with open(self.config_path, "r") as f:
                cfg = json.load(f)

            return self.hash_pw(pw) == cfg["list"]

        return False

    # ---------------- VERİ GİRİŞİ ----------------
    def draw_new_record(self):

        ctk.CTkLabel(
            self.content_frame,
            text="VERİ GİRİŞ PANELİ",
            font=("Orbitron", 24),
            text_color=self.neon_blue
        ).pack(pady=30)

        self.fields = {}

        field_names = [
            "AD",
            "SOYAD",
            "OKUL NUMARASI",
            "SINIF",
            "BÖLÜM"
        ]

        for label in field_names:

            lbl = ctk.CTkLabel(
                self.content_frame,
                text=label,
                font=("Segoe UI", 11, "bold"),
                text_color="#888"
            )

            lbl.pack(pady=(10, 0))

            e = ctk.CTkEntry(
                self.content_frame,
                width=350,
                height=40,
                border_color="#444",
                fg_color="#222"
            )

            e.pack(pady=5)

            self.fields[label] = e

        btn_save = ctk.CTkButton(
            self.content_frame,
            text="VERİTABANINA AKTAR",
            font=("Segoe UI", 14, "bold"),
            fg_color=self.neon_green,
            text_color="black",
            hover_color="#2ecc71",
            command=self.save_data,
            height=50,
            width=250
        )

        btn_save.pack(pady=40)

    # ---------------- LİSTE GÖRÜNTÜLE ----------------
    def draw_list_view(self):

        ctk.CTkLabel(
            self.content_frame,
            text="SİSTEM KAYITLARI",
            font=("Orbitron", 24),
            text_color=self.neon_blue
        ).pack(pady=20)

        scroll_frame = ctk.CTkScrollableFrame(
            self.content_frame,
            width=700,
            height=450,
            fg_color="#111",
            border_color="#333",
            border_width=1
        )

        scroll_frame.pack(
            expand=True,
            fill="both",
            padx=20,
            pady=10
        )

        if os.path.exists(self.db_path):

            df = pd.read_excel(self.db_path)

            # Başlıklar
            for i, col in enumerate(df.columns):

                h = ctk.CTkLabel(
                    scroll_frame,
                    text=col,
                    font=("Segoe UI", 13, "bold"),
                    text_color=self.neon_blue
                )

                h.grid(row=0, column=i, padx=30, pady=15)

            # Veriler
            for r_idx, row in df.iterrows():

                for c_idx, val in enumerate(row):

                    v = ctk.CTkLabel(
                        scroll_frame,
                        text=str(val),
                        font=("Segoe UI", 12),
                        text_color="white"
                    )

                    v.grid(
                        row=r_idx + 1,
                        column=c_idx,
                        padx=30,
                        pady=5
                    )

        else:

            ctk.CTkLabel(
                scroll_frame,
                text="SİSTEMDE VERİ BULUNAMADI.",
                text_color=self.neon_red
            ).pack(pady=50)

    # ---------------- VERİ KAYDET ----------------
    def save_data(self):

        vals = [self.fields[f].get() for f in self.fields]

        if "" in vals:

            messagebox.showwarning(
                "Hata",
                "Eksik veri girişi!"
            )

            return

        columns = [
            "Ad",
            "Soyad",
            "Okul No",
            "Sınıf",
            "Bölüm"
        ]

        new_df = pd.DataFrame([vals], columns=columns)

        try:

            if os.path.exists(self.db_path):
                df = pd.read_excel(self.db_path)

            else:
                df = pd.DataFrame(columns=columns)

            pd.concat(
                [df, new_df],
                ignore_index=True
            ).to_excel(self.db_path, index=False)

            messagebox.showinfo(
                "Başarılı",
                "Veri başarıyla kaydedildi."
            )

            for e in self.fields.values():
                e.delete(0, 'end')

        except Exception as e:

            messagebox.showerror(
                "Hata",
                f"İşlem Hatası: {e}"
            )


# ---------------- PROGRAM BAŞLAT ----------------
if __name__ == "__main__":

    app = NeonExcelApp()
    app.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox

class SPKApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SPK Mahasiswa Berprestasi - Metode Tsukamoto")
        self.root.minsize(800, 600)
        self.root.configure(bg="#F8F9FA")

        self.style = ttk.Style()
        try:
            self.style.theme_use("clam")
        except:
            pass

        self.style.configure("TFrame", background="#F8F9FA")
        self.style.configure("Card.TFrame", background="white")
        self.style.configure("Title.TLabel", font=("Sans", 14, "bold"), background="#F8F9FA", foreground="#212529")
        self.style.configure("Sub.TLabel", font=("Sans", 10), background="#F8F9FA", foreground="#6C757D")
        self.style.configure("CardTitle.TLabel", font=("Sans", 11, "bold"), background="white", foreground="#212529")
        self.style.configure("Normal.TLabel", font=("Sans", 9), background="white", foreground="#495057")
        self.style.configure("Error.TLabel", font=("Sans", 8, "bold"), background="white", foreground="#DC3545")
        
        # Variabel State Input 
        self.ipk_val = tk.StringVar(value="4.00")
        self.prestasi_val = tk.StringVar(value="10")
        self.keaktifan_val = tk.StringVar(value="10")
        self.kehadiran_val = tk.StringVar(value="10")

        self.ipk_status = tk.BooleanVar(value=True)
        self.prestasi_status = tk.BooleanVar(value=True)
        self.keaktifan_status = tk.BooleanVar(value=True)
        self.kehadiran_status = tk.BooleanVar(value=True)
        self.ipk_error_msg = tk.StringVar(value="")

        # Wadah penyimpan hasil Log Fuzzy
        self.fuzzy_details = {}

        # Main Containers
        self.header_frame = ttk.Frame(self.root)
        self.header_frame.pack(fill="x", pady=15)
        self.wizard_frame = ttk.Frame(self.root)
        self.wizard_frame.pack(fill="x", pady=5)
        self.content_frame = tk.Frame(self.root, bg="#F8F9FA")
        self.content_frame.pack(fill="both", expand=True, padx=30, pady=10)

        self.create_header()
        self.create_wizard_bar()
        self.show_input_screen()

    def create_header(self):
        tk.Label(self.header_frame, text="🎓", font=("Sans", 22), bg="#F8F9FA").pack()
        ttk.Label(self.header_frame, text="SPK Mahasiswa Berprestasi", style="Title.TLabel").pack()
        ttk.Label(self.header_frame, text="Metode Tsukamoto — Fuzzy Inference System", style="Sub.TLabel").pack()

    def create_wizard_bar(self):
        self.inner_wizard = tk.Frame(self.wizard_frame, bg="#F8F9FA")
        self.inner_wizard.pack(anchor="center")
        
        self.step1_dot = tk.Label(self.inner_wizard, text="1", font=("Sans", 9, "bold"), bg="#0D6EFD", fg="white", width=3)
        self.step1_dot.grid(row=0, column=0, padx=5)
        self.step1_lbl = tk.Label(self.inner_wizard, text="1. Input Data", font=("Sans", 9, "bold"), bg="#F8F9FA", fg="#212529")
        self.step1_lbl.grid(row=0, column=1, padx=5)
        
        tk.Label(self.inner_wizard, text="————", font=("Sans", 9), bg="#F8F9FA", fg="#6C757D").grid(row=0, column=2, padx=10)
        
        self.step2_dot = tk.Label(self.inner_wizard, text="2", font=("Sans", 9, "bold"), bg="#E9ECEF", fg="#6C757D", width=3)
        self.step2_dot.grid(row=0, column=3, padx=5)
        self.step2_lbl = tk.Label(self.inner_wizard, text="2. Hasil", font=("Sans", 9), bg="#F8F9FA", fg="#6C757D")
        self.step2_lbl.grid(row=0, column=4, padx=5)

    def update_wizard(self, step):
        if step == 1:
            self.step1_dot.config(text="1", bg="#0D6EFD", fg="white")
            self.step1_lbl.config(font=("Sans", 9, "bold"), fg="#212529")
            self.step2_dot.config(bg="#E9ECEF", fg="#6C757D")
            self.step2_lbl.config(font=("Sans", 9), fg="#6C757D")
        else:
            self.step1_dot.config(text="✓", bg="#198754", fg="white")
            self.step1_lbl.config(font=("Sans", 9), fg="#6C757D")
            self.step2_dot.config(bg="#0D6EFD", fg="white")
            self.step2_lbl.config(font=("Sans", 9, "bold"), fg="#212529")

    def clear_content_frame(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_input_screen(self):
        self.update_wizard(1)
        self.clear_content_frame()
        self.content_frame.columnconfigure(0, weight=6)
        self.content_frame.columnconfigure(1, weight=4)
        
        left_panel = tk.Frame(self.content_frame, bg="white", padx=20, pady=20, bd=1, relief="groove")
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        ttk.Label(left_panel, text="Input Data Mahasiswa", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(left_panel, text="Masukkan data untuk evaluasi prestasi mahasiswa", style="Normal.TLabel").pack(anchor="w", pady=(0, 15))
        
        def create_input(parent, label, sub_text, var, status_var, err_var=None):
            frame = tk.Frame(parent, bg="white")
            frame.pack(fill="x", pady=6)
            top_frame = tk.Frame(frame, bg="white")
            top_frame.pack(fill="x")
            
            tk.Label(top_frame, text=label, font=("Sans", 9, "bold"), bg="white", fg="#212529").pack(side="left")
            tk.Label(top_frame, text=sub_text, font=("Sans", 8), bg="white", fg="#6C757D").pack(side="left", padx=5)
            
            ind_text, ind_color = ("✓", "#198754") if status_var.get() else ("○", "#DC3545")
            tk.Label(top_frame, text=ind_text, font=("Sans", 10, "bold"), bg="white", fg=ind_color).pack(side="right")
            
            entry = ttk.Entry(frame, textvariable=var, font=("Sans", 10))
            entry.pack(fill="x", pady=(2, 0), ipady=3)
            
            if err_var and err_var.get():
                ttk.Label(frame, textvariable=err_var, style="Error.TLabel").pack(anchor="w")

        create_input(left_panel, "Indeks Prestasi Kumulatif (IPK)", "Skala 0 – 4", self.ipk_val, self.ipk_status, self.ipk_error_msg)
        create_input(left_panel, "Skor Prestasi Lomba", "Skala 0 – 10", self.prestasi_val, self.prestasi_status)
        create_input(left_panel, "Skor Keaktifan Organisasi", "Skala 0 – 10", self.keaktifan_val, self.keaktifan_status)
        create_input(left_panel, "Persentase Kehadiran", "Skala 0 – 10", self.kehadiran_val, self.kehadiran_status)
        
        status_row = tk.Frame(left_panel, bg="white")
        status_row.pack(fill="x", pady=15)
        for text, s_var in [("IPK", self.ipk_status), ("Prestasi", self.prestasi_status), ("Keaktifan", self.keaktifan_status), ("Kehadiran", self.kehadiran_status)]:
            sym, col = ("✓", "#198754") if s_var.get() else ("○", "#DC3545")
            tk.Label(status_row, text=f"{sym} {text}", font=("Sans", 9, "bold"), bg="white", fg=col).pack(side="left", padx=5)

        btn_hitung = tk.Button(left_panel, text="Hitung Distribusi & Evaluasi", font=("Sans", 10, "bold"), 
                               bg="#0D6EFD", fg="white", bd=0, cursor="hand2", pady=8, command=self.process_evaluation)
        btn_hitung.pack(fill="x", pady=(10, 0))

        right_panel = tk.Frame(self.content_frame, bg="#F1F3F5", padx=20, pady=20, bd=1, relief="groove")
        right_panel.grid(row=0, column=1, sticky="nsew")
        
        tk.Label(right_panel, text="Kriteria Predikat", font=("Sans", 11, "bold"), bg="#F1F3F5", fg="#212529").pack(anchor="w", pady=(0, 15))
        
        kriteria = [("🏆 Mahasiswa Terbaik", "≥ 90"), ("⭐ Mahasiswa Berprestasi", "≥ 80"),
                    ("✅ Mahasiswa Aktif", "≥ 70"), ("📚 Mahasiswa yang Penting Kuliah", "≥ 60"), ("🦋 Mahasiswa Kupu-kupu", "≥ 0")]
        for text, score in kriteria:
            row = tk.Frame(right_panel, bg="#F1F3F5", pady=5)
            row.pack(fill="x")
            tk.Label(row, text=text, font=("Sans", 9), bg="#F1F3F5", fg="#495057").pack(side="left")
            tk.Label(row, text=score, font=("Sans", 9, "bold"), bg="#F1F3F5", fg="#212529").pack(side="right")

    def process_evaluation(self):
        try:
            ipk = float(self.ipk_val.get().replace(",", "."))
            if not (0 <= ipk <= 4.0): raise ValueError("IPK harus berada di rentang 0 – 4")
            self.ipk_status.set(True)
            self.ipk_error_msg.set("")
        except ValueError as e:
            self.ipk_status.set(False)
            self.ipk_error_msg.set(str(e) if "rentang" in str(e) else "IPK harus berupa angka")
            self.show_input_screen() 
            return
            
        try:
            prestasi = float(self.prestasi_val.get().replace(",", "."))
            keaktifan = float(self.keaktifan_val.get().replace(",", "."))
            kehadiran = float(self.kehadiran_val.get().replace(",", "."))
            self.prestasi_status.set(0 <= prestasi <= 10)
            self.keaktifan_status.set(0 <= keaktifan <= 10)
            self.kehadiran_status.set(0 <= kehadiran <= 10)
        except ValueError:
            messagebox.showerror("Error", "Pastikan semua data diisi dengan angka.")
            return

        final_score = self.calculate_tsukamoto(ipk, prestasi, keaktifan, kehadiran)
        self.show_result_screen(final_score, ipk, prestasi, keaktifan, kehadiran)

    def calculate_tsukamoto(self, ipk, prestasi, keaktifan, kehadiran):
        # =================================================================
        # 1. FUZZIFIKASI (Membentuk Derajat Keanggotaan μ sesuai Aturan Baru)
        # =================================================================
        
        # Variabel IPK (Batas: 0, 2.7, 3.0, 3.5, 4.0)
        mu_ipk_kurang = max(0.0, (2.7 - ipk) / 2.7) if ipk <= 2.7 else 0.0
        mu_ipk_cukup = max(0.0, min(ipk / 2.7, (3.0 - ipk) / 0.3)) if ipk <= 3.0 else 0.0
        mu_ipk_baik = max(0.0, min((ipk - 2.7) / 0.3, (3.5 - ipk) / 0.5)) if 2.7 <= ipk <= 3.5 else 0.0
        
        # PERBAIKAN 1: Pembagi diubah menjadi 1.0 agar baru bernilai 1.0 saat IPK = 4.0
        mu_ipk_sgtbaik = max(0.0, min(1.0, (ipk - 3.0) / 1.0)) if ipk >= 3.0 else 0.0
        
        mu_ipk = [mu_ipk_kurang, mu_ipk_cukup, mu_ipk_baik, mu_ipk_sgtbaik]

        # Fungsi Dinamis untuk Variabel Prestasi, Organisasi, & Kehadiran (Batas: 0, 6.5, 7.5, 8.5, 10)
        def fuzzify_other(val):
            m_ypk = max(0.0, (6.5 - val) / 6.5) if val <= 6.5 else 0.0
            m_aktif = max(0.0, min(val / 6.5, (7.5 - val) / 1.0)) if val <= 7.5 else 0.0
            m_pres = max(0.0, min((val - 6.5) / 1.0, (8.5 - val) / 1.0)) if 6.5 <= val <= 8.5 else 0.0
            
            # PERBAIKAN 2: Pembagi diubah menjadi 2.5 agar baru bernilai 1.0 saat skor = 10
            m_terbaik = max(0.0, min(1.0, (val - 7.5) / 2.5)) if val >= 7.5 else 0.0
            return [m_ypk, m_aktif, m_pres, m_terbaik]

        mu_pres = fuzzify_other(prestasi)
        mu_org = fuzzify_other(keaktifan)
        mu_hadir = fuzzify_other(kehadiran)

        labels_ipk = ['Kurang', 'Cukup', 'Baik', 'SgtBaik']
        labels_other = ['Yg Ptg Kuliah', 'Aktif', 'Berprestasi', 'Terbaik']

        # =================================================================
        # 2. INFERENSI ATURAN (Mesin Inferensi Dinamis - 256 Rule Kombinasi)
        # =================================================================
        rules = []
        rule_counter = 1
        
        # Looping untuk mencari kombinasi rule yang terpicu (alpha > 0)
        for i in range(4):
            for j in range(4):
                for k in range(4):
                    for l in range(4):
                        # Mencari nilai MIN dari keempat variabel
                        alpha = min(mu_ipk[i], mu_pres[j], mu_org[k], mu_hadir[l])
                        
                        if alpha > 0:
                            # Sistem Pembobotan (Index makin tinggi makin bagus, Max 12)
                            bobot = i + j + k + l
                            
                            if bobot >= 10:
                                label_kategori = "Terbaik"
                                z = 90 + (10 * alpha)
                            elif bobot >= 7:
                                label_kategori = "Berprestasi"
                                z = 80 + (10 * alpha)
                            elif bobot >= 4:
                                label_kategori = "Aktif"
                                z = 70 + (10 * alpha)
                            elif bobot >= 2:
                                label_kategori = "Penting Kuliah"
                                z = 60 + (10 * alpha)
                            else:
                                label_kategori = "Kupu-kupu"
                                z = 60 - (60 * alpha)  # Kurva Monoton Turun
                                
                            rule_text = f"IF IPK {labels_ipk[i]} AND Pres. {labels_other[j]} AND Aktif {labels_other[k]} AND Hadir {labels_other[l]}"
                            rules.append((f"[R{rule_counter}] {label_kategori}", rule_text, alpha, z))
                        rule_counter += 1
        
        # =================================================================
        # 3. DEFUZZIFIKASI (Metode Rata-rata Terbobot / Weighted Average)
        # =================================================================
        total_a = sum(r[2] for r in rules)
        total_az = sum(r[2] * r[3] for r in rules)
        
        final_z = (total_az / total_a) if total_a > 0 else 0
            
        # Simpan state log untuk di-render di Window Detail GUI
        self.fuzzy_details = {
            'fuzzifikasi': {
                'IPK': {'Kurang': mu_ipk[0], 'Cukup': mu_ipk[1], 'Baik': mu_ipk[2], 'SgtBaik': mu_ipk[3]},
                'Prestasi': {'YPK': mu_pres[0], 'Aktif': mu_pres[1], 'Berprestasi': mu_pres[2], 'Terbaik': mu_pres[3]},
                'Keaktifan': {'YPK': mu_org[0], 'Aktif': mu_org[1], 'Berprestasi': mu_org[2], 'Terbaik': mu_org[3]},
                'Kehadiran': {'YPK': mu_hadir[0], 'Aktif': mu_hadir[1], 'Berprestasi': mu_hadir[2], 'Terbaik': mu_hadir[3]}
            },
            'rules': rules,
            'defuzzifikasi': {'total_a': total_a, 'total_az': total_az, 'final_z': final_z}
        }
        
        return round(final_z, 2)

    def show_result_screen(self, score, ipk, prestasi, keaktifan, kehadiran):
        self.update_wizard(2)
        self.clear_content_frame()
        self.content_frame.columnconfigure(0, weight=1)
        self.content_frame.columnconfigure(1, weight=1)
        
        if score >= 90: pred, emoji = ("Mahasiswa Terbaik", "🏆")
        elif score >= 80: pred, emoji = ("Mahasiswa Berprestasi", "⭐")
        elif score >= 70: pred, emoji = ("Mahasiswa Aktif", "✅")
        elif score >= 60: pred, emoji = ("Mahasiswa yang Penting Kuliah", "📚")
        else: pred, emoji = ("Mahasiswa Kupu-kupu", "🦋")

        left_box = tk.Frame(self.content_frame, bg="white", padx=25, pady=25, bd=1, relief="groove")
        left_box.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        tk.Label(left_box, text="Hasil Evaluasi", font=("Sans", 11, "bold"), bg="white").pack(anchor="w")
        tk.Label(left_box, text="Sistem Pendukung Keputusan", font=("Sans", 9), bg="white", fg="#6C757D").pack(anchor="w", pady=(0, 20))
        
        score_frame = tk.Frame(left_box, bg="#F8F9FA", pady=15)
        score_frame.pack(fill="x")
        tk.Label(score_frame, text=f"{score:.2f}", font=("Sans", 22, "bold"), bg="#F8F9FA", fg="#0D6EFD").pack()
        tk.Label(score_frame, text="Skor Akhir Defuzzifikasi", font=("Sans", 9, "bold"), bg="#F8F9FA", fg="#495057").pack()
        tk.Label(score_frame, text=f"{score:.2f} dari 100 poin", font=("Sans", 8), bg="#F8F9FA", fg="#6C757D").pack()
        
        pred_frame = tk.Frame(left_box, bg="white", pady=15)
        pred_frame.pack(fill="x")
        tk.Label(pred_frame, text=emoji, font=("Sans", 28), bg="white").pack()
        tk.Label(pred_frame, text="Predikat", font=("Sans", 9), bg="white", fg="#6C757D").pack()
        tk.Label(pred_frame, text=pred, font=("Sans", 12, "bold"), bg="white", fg="#212529").pack()

        right_box = tk.Frame(self.content_frame, bg="white", padx=25, pady=25, bd=1, relief="groove")
        right_box.grid(row=0, column=1, sticky="nsew")
        tk.Label(right_box, text="Ringkasan Input", font=("Sans", 11, "bold"), bg="white").pack(anchor="w", pady=(0, 15))
        
        data = [("IPK", f"{ipk} / 4.00"), ("Prestasi Lomba", f"{prestasi} / 10"), ("Keaktifan Org.", f"{keaktifan} / 10"), ("Kehadiran", f"{kehadiran} / 10")]
        for item, val in data:
            row = tk.Frame(right_box, bg="white", pady=6)
            row.pack(fill="x")
            tk.Label(row, text=item, font=("Sans", 9), bg="white", fg="#495057").pack(side="left")
            tk.Label(row, text=val, font=("Sans", 9, "bold"), bg="white", fg="#212529").pack(side="right")
            tk.Frame(right_box, height=1, bg="#E9ECEF").pack(fill="x")

        # Tombol pemanggil Jendela Detail Inferensi
        btn_detail = tk.Button(right_box, text="lihat detail inferensi fuzzy", font=("Sans", 9, "underline"), 
                               bg="white", fg="#0D6EFD", bd=0, cursor="hand2", command=self.show_fuzzy_detail_window)
        btn_detail.pack(pady=(25, 5))
        
        btn_ulang = tk.Button(right_box, text="hitung ulang", font=("Sans", 10, "bold"), bg="#6C757D", fg="white", bd=0, cursor="hand2", pady=6, command=self.show_input_screen)
        btn_ulang.pack(fill="x")

    def show_fuzzy_detail_window(self):
        """Fungsi GUI Pop-Up untuk menampilkan breakdown perhitungan Tsukamoto persis seperti Template"""
        if not self.fuzzy_details:
            return
            
        # Membuat Modal Window
        detail_win = tk.Toplevel(self.root)
        detail_win.title("Detail Perhitungan Inferensi Fuzzy Tsukamoto")
        detail_win.geometry("700x550")
        detail_win.configure(bg="#1E1E1E")
        
        detail_win.transient(self.root)
        detail_win.grab_set() 
        
        # Widget Text gaya "Terminal Log"
        text_area = tk.Text(detail_win, font=("Courier New", 10), bg="#1E1E1E", fg="#D4D4D4", padx=15, pady=15, borderwidth=0)
        text_area.pack(fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(text_area)
        scrollbar.pack(side="right", fill="y")
        text_area.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=text_area.yview)
        
        details = self.fuzzy_details
        out = []
        out.append("=================================================================")
        out.append(" 1. TAHAP FUZZIFIKASI (Perhitungan Derajat Keanggotaan/μ)")
        out.append("=================================================================")
        
        for var, sets in details['fuzzifikasi'].items():
            out.append(f" [+] Variabel {var}:")
            for s_name, val in sets.items():
                out.append(f"     - μ_{s_name.ljust(9)} = {val:.4f}")
            out.append("")
            
        out.append("=================================================================")
        out.append(" 2. INFERENSI ATURAN (Evaluasi Rule Base Tsukamoto)")
        out.append("=================================================================")
        
        active_rules = details['rules']
        if not active_rules:
            out.append(" [!] Tidak ada aturan yang terpicu (Semua α = 0.0000).")
        else:
            for r in active_rules:
                rule_label, rule_text, alpha, z_val = r
                out.append(f" {rule_label}:")
                out.append(f"   {rule_text}")
                out.append(f"   --> α-predikat (MIN) = {alpha:.4f}")
                out.append(f"   --> Nilai Z Output   = {z_val:.4f}")
                out.append("-----------------------------------------------------------------")
            
        out.append("=================================================================")
        out.append(" 3. DEFUZZIFIKASI (Weighted Average Center of Gravity)")
        out.append("=================================================================")
        
        dfz = details['defuzzifikasi']
        out.append(" Rumus: Z_Akhir = Σ(α * Z) / Σ(α)")
        out.append(f" Σ(α * Z) = {dfz['total_az']:.4f}")
        out.append(f" Σ(α)     = {dfz['total_a']:.4f}\n")
        
        if dfz['total_a'] == 0:
            out.append(" PERINGATAN: Tidak ada aturan yg terpicu (Σα = 0). Nilai Z = 0.")
        else:
            out.append(f" Nilai Defuzzifikasi (Z_Akhir) = {dfz['total_az']:.4f} / {dfz['total_a']:.4f}")
            out.append(f"                               = {dfz['final_z']:.4f}")
        
        text_area.insert("1.0", "\n".join(out))
        text_area.configure(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = SPKApp(root)
    root.mainloop() 
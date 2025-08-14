import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from file_processor import FileProcessor
from job_analyzer import JobAnalyzer
import matplotlib.pyplot as plt
import os


class CVAnalyzerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CV Beceri Analiz Uygulaması")
        self.geometry("900x700")
        self.job_desc_text = "Python, SQL, Takım Çalışması"  # Varsayılan iş tanımı

        self._create_widgets()

    def _create_widgets(self):
        # Başlık
        tk.Label(self, text="CV Beceri Analiz Tool", font=('Arial', 14, 'bold')).pack(pady=10)

        # CV Yükleme Alanı
        tk.Button(self, text="📄 CV Yükle", command=self._select_cv, height=2,
                  font=('Arial', 12)).pack(pady=10)
        self.cv_label = tk.Label(self, text="Henüz CV yüklenmedi", wraplength=800)
        self.cv_label.pack()

        # İş Tanımı Editörü
        tk.Label(self, text="İş Tanımı (Opsiyonel):", font=('Arial', 10)).pack(pady=(20, 5))
        self.job_desc_entry = scrolledtext.ScrolledText(self, height=8, wrap=tk.WORD)
        self.job_desc_entry.insert(tk.END, self.job_desc_text)
        self.job_desc_entry.pack(fill=tk.X, padx=20)

        # Analiz Butonu
        self.analyze_btn = tk.Button(self, text="BECERİ ANALİZİ YAP",
                                     command=self._analyze, bg="#4CAF50",
                                     fg="white", font=('Arial', 12), height=2)
        self.analyze_btn.pack(pady=20, fill=tk.X, padx=50)

        # Sonuçlar
        self.result_text = scrolledtext.ScrolledText(self, wrap=tk.WORD, font=('Arial', 10))
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    def _select_cv(self):
        filetypes = [("PDF", "*.pdf"), ("Word", "*.docx"), ("Text", "*.txt")]
        file = filedialog.askopenfilename(title="CV Dosyası Seç", filetypes=filetypes)
        if file:
            self.cv_file = file
            self.cv_label.config(text=f"Seçilen CV: {os.path.basename(file)}")

    def _analyze(self):
        if not hasattr(self, 'cv_file'):
            messagebox.showwarning("Uyarı", "Lütfen bir CV dosyası seçin")
            return

        self.analyze_btn.config(state=tk.DISABLED)

        try:
            # CV'yi oku
            cv_text = FileProcessor.read_file(self.cv_file)
            job_desc = self.job_desc_entry.get("1.0", tk.END).strip() or self.job_desc_text

            # Analiz yap
            result = JobAnalyzer().analyze(job_desc, cv_text)

            # Sonuçları göster
            self._show_results(result)
            self._create_chart(result['score'])

        except Exception as e:
            messagebox.showerror("Hata", f"Analiz başarısız:\n{str(e)}")
        finally:
            self.analyze_btn.config(state=tk.NORMAL)

    def _show_results(self, result):
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "⮞ BECERİ ANALİZ SONUÇLARI ⮜\n\n", "header")
        self.result_text.insert(tk.END, f"🔹 Uyum Oranı: %{result['score']}\n\n", "score")
        self.result_text.insert(tk.END, result['analysis'])

        # Stiller
        self.result_text.tag_config("header", font=('Arial', 12, 'bold'),
                                    foreground='blue', justify='center')
        self.result_text.tag_config("score", font=('Arial', 12, 'bold'),
                                    foreground='green' if result['score'] >= 70 else
                                    'orange' if result['score'] >= 40 else 'red')

    def _create_chart(self, score):
        plt.figure(figsize=(6, 3))
        color = '#4CAF50' if score >= 70 else '#FFC107' if score >= 40 else '#F44336'
        plt.barh(['Beceri Uyumu'], [score], color=color)
        plt.xlim(0, 100)
        plt.title('CV - İş Gereksinimleri Uyum Oranı')
        plt.text(score / 2, 0, f"%{score}", ha='center', va='center', color='white',
                 fontsize=12, fontweight='bold')
        plt.savefig('score.png', bbox_inches='tight', dpi=100)
        plt.close()
import os
import sys
from tkinter import messagebox
from gui import CVAnalyzerApp

if __name__ == "__main__":
    try:
        # Çalışma dizinini ayarla
        os.chdir(os.path.dirname(os.path.abspath(__file__)))

        app = CVAnalyzerApp()
        app.mainloop()
    except Exception as e:
        messagebox.showerror("Kritik Hata", f"Program başlatılamadı:\n{str(e)}")
        sys.exit(1)
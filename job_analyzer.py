import re
import openai
from config import Config


class JobAnalyzer:
    def __init__(self):
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)

    def analyze(self, job_desc, cv_text):
        try:
            prompt = self._create_enhanced_prompt(job_desc, cv_text)

            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[{
                    "role": "system",
                    "content": "Sen bir işe alım uzmanısın. CV'deki becerileri detaylı analiz et."
                }, {
                    "role": "user",
                    "content": prompt
                }],
                temperature=0,
                max_tokens=2000
            )

            analysis = response.choices[0].message.content
            return {
                "analysis": analysis,
                "score": self._extract_enhanced_score(analysis)
            }

        except Exception as e:
            raise Exception(f"Analiz başarısız: {str(e)}")

    def _create_enhanced_prompt(self, job_desc, cv_text):
        return f"""
        Aşağıdaki CV'yi analiz ederek beceri eşleşme oranını hesaplayın:

        **İş İlanı Gereksinimleri:**
        {job_desc if job_desc else 'Python, Takım Çalışması, Problem Çözme'}

        **Aday CV'si:**
        {cv_text}

        **Analiz Formatı:**
        1. Teknik Beceri Eşleşme Oranı (%)
        2. Deneyim Uyumu
        3. Eksik Beceriler
        4. Önerilen Geliştirme Alanları

        **Önemli Not:** 
        - Temel beceriler (Python gibi) için ağırlıklı puan ver
        - Benzer teknolojileri (PySpark → Python) dikkate al
        - Yüzeysel eşleşmeleri dikkate alma
        """

    def _extract_enhanced_score(self, text):
        # Gelişmiş puan çıkarma mantığı
        match = re.search(r'(\d{1,3})%', text.replace(',', ''))
        if match:
            score = int(match.group(1))
            return min(max(score, 0), 100)  # 0-100 aralığında sınırla
        return 50
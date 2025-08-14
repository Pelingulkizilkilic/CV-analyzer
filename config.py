import warnings

warnings.filterwarnings("ignore")


class Config:
    # OpenAI Ayarları
    OPENAI_API_KEY = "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"  # Buraya geçerli API anahtarınızı girin
    OPENAI_MODEL = "gpt-3.5-turbo"
    OPENAI_TIMEOUT = 30
    OPENAI_MAX_TOKENS = 1500
    OPENAI_TEMPERATURE = 0

    # Uygulama Ayarları
    APP_TITLE = "CV - İş İlanı Eşleştirme"
    APP_GEOMETRY = "900x700"
    MAX_TEXT_LENGTH = 3000
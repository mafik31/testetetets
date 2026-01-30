# Bot Configuration File
# Bu dosyayı düzenleyerek bot ayarlarını özelleştirebilirsiniz

# Bot Ayarları
BOT_PREFIX = "!"  # Komut öneki (örn: !help, !deobf)
MAX_FILE_SIZE = 5242880  # Maksimum dosya boyutu (5MB)
MAX_CODE_LENGTH = 50000  # Maksimum kod uzunluğu (karakter)

# Embed Renkleri (Discord hex color codes)
COLOR_SUCCESS = 0x00FF00  # Yeşil - Başarılı işlemler
COLOR_ERROR = 0xFF0000    # Kırmızı - Hatalar
COLOR_INFO = 0x0099FF     # Mavi - Bilgi mesajları
COLOR_WARNING = 0xFFFF00  # Sarı - Uyarılar
COLOR_PROCESSING = 0x9B59B6  # Mor - İşleniyor

# Deobfuscation Ayarları
ENABLE_HEX_DECODING = True
ENABLE_BASE64_DECODING = True
ENABLE_VARIABLE_RENAMING = True
ENABLE_BEAUTIFICATION = True
ENABLE_CONSTANT_FOLDING = True

# Dump Ayarları
MAX_FUNCTIONS_DISPLAY = 10  # Gösterilecek maksimum fonksiyon sayısı
MAX_VARIABLES_DISPLAY = 10  # Gösterilecek maksimum değişken sayısı
MAX_STRINGS_DISPLAY = 5     # Gösterilecek maksimum string sayısı

# Timeout Ayarları
REQUEST_TIMEOUT = 30  # HTTP istekleri için timeout (saniye)
PROCESSING_TIMEOUT = 60  # İşleme timeout (saniye)

# Debug Modu
DEBUG_MODE = False  # True yaparsanız detaylı log mesajları görürsünüz

# Rate Limiting
ENABLE_RATE_LIMIT = True
RATE_LIMIT_REQUESTS = 5  # Dakika başına istek limiti
RATE_LIMIT_PERIOD = 60   # Saniye cinsinden periyod
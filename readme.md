# 🤖 Lua/Luau Dumper & Deobfuscator Discord Bot

Roblox Luau ve Lua scriptlerini analiz etmek ve temizlemek için güçlü bir Discord bot'u.

## ✨ Özellikler

### 🔓 Deobfuscation (Kod Temizleme)
- **String Decoding**: Hex ve octal kodlanmış stringleri çözer
- **Base64 Decoding**: Base64 ile kodlanmış stringleri algılar ve çözer
- **Control Flow Simplification**: Gereksiz kontrol yapılarını basitleştirir
- **Variable Renaming**: Karmaşık değişken isimlerini anlaşılır hale getirir
- **Function Unwrapping**: Fonksiyon wrapper'larını kaldırır
- **Constant Folding**: Sabit ifadeleri değerlendirir
- **Code Beautification**: Kodu düzenli ve okunabilir hale getirir

### 🔍 Dumping (Kod Analizi)
- **Function Extraction**: Tüm fonksiyonları listeler
- **Variable Analysis**: Değişken tanımlamalarını bulur
- **String Extraction**: Önemli string literalleri çıkarır
- **Require Detection**: Import/require ifadelerini tespit eder
- **Complexity Analysis**: Kod karmaşıklığını analiz eder
- **Statistics**: Satır sayısı, fonksiyon sayısı, döngü sayısı vb.

## 📦 Kurulum

### 1. Gereksinimleri Yükleyin

```bash
pip install -r requirements.txt
```

Veya manuel olarak:

```bash
pip install discord.py requests urllib3
```

### 2. Discord Bot Oluşturun

1. [Discord Developer Portal](https://discord.com/developers/applications) adresine gidin
2. "New Application" butonuna tıklayın
3. Uygulamanıza bir isim verin
4. Sol menüden "Bot" sekmesine gidin
5. "Add Bot" butonuna tıklayın
6. "Reset Token" butonuna tıklayarak bot token'ınızı alın (BU TOKEN'I SAKLAYIN!)

### 3. Bot İzinlerini Ayarlayın

Bot sekmesinde şu izinleri aktif edin:
- ✅ Message Content Intent (Privileged Intent)
- ✅ Server Members Intent (Privileged Intent)

"OAuth2" -> "URL Generator" sekmesinde:
- **Scopes**: `bot`
- **Bot Permissions**: 
  - Send Messages
  - Send Messages in Threads
  - Embed Links
  - Attach Files
  - Read Message History
  - Add Reactions

### 4. Botu Sunucunuza Ekleyin

OAuth2 URL Generator'dan oluşturulan linki kullanarak botu sunucunuza davet edin.

### 5. Bot'u Çalıştırın

**Linux/Mac:**
```bash
export DISCORD_BOT_TOKEN="your-bot-token-here"
python3 lua_dumper_bot.py
```

**Windows CMD:**
```cmd
set DISCORD_BOT_TOKEN=your-bot-token-here
python lua_dumper_bot.py
```

**Windows PowerShell:**
```powershell
$env:DISCORD_BOT_TOKEN="your-bot-token-here"
python lua_dumper_bot.py
```

**Veya token'i doğrudan girin:**
```bash
python lua_dumper_bot.py
# Program sizden token isteyecektir
```

## 🎮 Komutlar

### `!deobfuscate` (veya `!deobf`, `!clean`)
Lua kodunu temizler ve okunabilir hale getirir.

**Kullanım:**
```
!deobfuscate
[.lua dosyası ekle]
```
veya
```
!deobfuscate
```lua
-- kodunuz buraya
```
```

**Örnek:**
```
!deobf
```

### `!dump` (veya `!analyze`, `!scan`)
Lua kodunu analiz eder ve yapısını gösterir.

**Kullanım:**
```
!dump
[.lua dosyası ekle]
```

**Çıktı şunları içerir:**
- 📈 İstatistikler (satır, fonksiyon, döngü sayısı)
- ⚙️ Fonksiyon listesi
- 📦 Değişken listesi
- 📚 Require/import ifadeleri
- 📝 Önemli stringler

### `!full` (veya `!complete`, `!all`)
Hem deobfuscation hem de dumping işlemlerini birlikte yapar.

**Kullanım:**
```
!full
[.lua dosyası ekle]
```

### `!help` (veya `!commands`, `!yardim`)
Yardım mesajını gösterir.

## 📝 Kullanım Örnekleri

### Örnek 1: Dosya ile Deobfuscation
1. Discord'da bir kanala gidin
2. `!deobfuscate` yazın
3. Obfuscate edilmiş .lua dosyasını ekleyin
4. Mesajı gönderin
5. Bot dosyayı işleyecek ve temiz kodu gönderecektir

### Örnek 2: Code Block ile Dump
```
!dump
```lua
local function test()
    print("Hello World")
end

for i = 1, 10 do
    test()
end
```
```

### Örnek 3: Full Analysis
```
!full
```
*[.lua dosyası eklenir]*

Bot hem temizlenmiş kodu hem de analiz sonuçlarını gönderecektir.

## 🔧 Gelişmiş Özellikler

### Desteklenen Obfuscation Türleri
- ✅ String obfuscation (hex, octal, base64)
- ✅ Variable name obfuscation
- ✅ Control flow obfuscation
- ✅ Dead code
- ✅ Constant folding
- ✅ Function wrapping

### Dosya Formatları
- `.lua` - Lua script dosyaları
- `.luau` - Roblox Luau script dosyaları
- `.txt` - Metin dosyaları

### Çıktı Formatları
- Discord embed mesajları
- Code block'lar (kısa kodlar için)
- Dosya indirme (uzun kodlar için)

## ⚠️ Önemli Notlar

1. **Token Güvenliği**: Bot token'ınızı asla paylaşmayın veya GitHub'a yüklemeyin!

2. **Rate Limits**: Discord'un rate limit'leri vardır. Çok fazla istek gönderirseniz bot geçici olarak engellenebilir.

3. **Kod Boyutu**: Çok büyük dosyalar (>5MB) Discord tarafından reddedilir.

4. **Deobfuscation Limitleri**: Bot her türlü obfuscation'ı %100 temizleyemeyebilir. Karmaşık custom obfuscator'lar için ek işlem gerekebilir.

## 🛠️ Sorun Giderme

### "Message Content Intent hatası"
**Çözüm**: Discord Developer Portal'da bot ayarlarından "Message Content Intent" iznini aktif edin.

### "Bot yanıt vermiyor"
**Çözüm**: 
- Bot'un Discord sunucusunda olduğundan emin olun
- Bot'un mesaj okuma izni olduğundan emin olun
- Terminal/console'da hata mesajı olup olmadığını kontrol edin

### "Module not found"
**Çözüm**: 
```bash
pip install -r requirements.txt --upgrade
```

### "Invalid Token"
**Çözüm**: Token'ınızı Discord Developer Portal'dan yeniden oluşturun ve tekrar deneyin.

## 📊 Performans

- **Küçük dosyalar** (<1000 satır): ~1-2 saniye
- **Orta dosyalar** (1000-5000 satır): ~3-5 saniye
- **Büyük dosyalar** (>5000 satır): ~5-10 saniye

## 🔐 Güvenlik

- Bot hiçbir veriyi kaydetmez veya saklamaz
- Tüm işlemler geçici olarak yapılır
- Dosyalar işlendikten sonra silinir
- Token'lar şifrelenmeli ortam değişkenlerinde saklanmalıdır

## 📄 Lisans

Bu proje eğitim amaçlıdır. Kendi sorumluluğunuzda kullanın.

## 🤝 Katkıda Bulunma

Hata bulursanız veya öneriniz varsa issue açabilirsiniz.

## 📞 Destek

Sorunlarınız için Discord sunucunuzda bot'u test edin ve hata mesajlarını kontrol edin.

## 🎯 Gelecek Özellikler

- [ ] Daha gelişmiş deobfuscation algoritmaları
- [ ] Lua bytecode decompilation
- [ ] Daha detaylı kod analizi
- [ ] Multi-language support
- [ ] Web dashboard
- [ ] Database integration

---

**Not**: Bu bot Roblox Luau scriptleri için optimize edilmiştir ancak normal Lua scriptleri ile de çalışır.
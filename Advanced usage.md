# Gelişmiş Kullanım Kılavuzu

## 🎯 İleri Seviye Özellikler

### 1. Özel Deobfuscation Patterns

Bot'a kendi custom pattern'lerinizi ekleyebilirsiniz. `lua_dumper_bot.py` dosyasında `LuaDeobfuscator` sınıfına yeni metodlar ekleyin:

```python
def custom_decode(self):
    """Kendi özel decoding metodunuz"""
    # Örnek: XOR decoding
    pattern = r'xor\((\d+),(\d+)\)'
    def xor_decode(match):
        a, b = int(match.group(1)), int(match.group(2))
        return str(a ^ b)
    
    self.code = re.sub(pattern, xor_decode, self.code)
    return self
```

### 2. Webhook Desteği

Discord webhook'ları kullanarak bot'u farklı kanallardan kullanabilirsiniz:

```python
# Bot'a webhook desteği eklemek için
@bot.event
async def on_message(message):
    if message.webhook_id:
        return
    await bot.process_commands(message)
```

### 3. Database Entegrasyonu

İşlenen scriptleri veritabanında saklamak için:

```python
import sqlite3

def save_to_db(user_id, original_code, deobfuscated_code):
    conn = sqlite3.connect('scripts.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO scripts (user_id, original, deobfuscated, timestamp)
        VALUES (?, ?, ?, ?)
    ''', (user_id, original_code, deobfuscated_code, datetime.now()))
    conn.commit()
    conn.close()
```

### 4. API Endpoint'leri

Bot'u REST API olarak da kullanabilirsiniz:

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/deobfuscate', methods=['POST'])
def api_deobfuscate():
    code = request.json.get('code')
    deobfuscator = LuaDeobfuscator(code)
    result = deobfuscator.deobfuscate()
    return jsonify({'deobfuscated': result})

# Flask'ı ayrı bir thread'de çalıştırın
```

### 5. Batch Processing

Birden fazla dosyayı aynı anda işlemek için:

```python
@bot.command(name='batch')
async def batch_process(ctx):
    """Birden fazla dosyayı işle"""
    if len(ctx.message.attachments) < 2:
        await ctx.send("En az 2 dosya ekleyin!")
        return
    
    results = []
    for attachment in ctx.message.attachments:
        code = await attachment.read()
        code = code.decode('utf-8', errors='ignore')
        deobfuscator = LuaDeobfuscator(code)
        result = deobfuscator.deobfuscate()
        results.append((attachment.filename, result))
    
    # Sonuçları zip dosyası olarak gönder
    # ...
```

### 6. Custom Obfuscator Detection

Hangi obfuscator kullanıldığını tespit etmek için:

```python
def detect_obfuscator(code):
    """Obfuscator türünü tespit et"""
    patterns = {
        'luraph': r'LPH_[A-Z_]+',
        'ironbrew': r'Ironbrew',
        'prometheus': r'-- Obfuscated with Prometheus',
        'psu': r'PSU|Narnia',
    }
    
    for obf_name, pattern in patterns.items():
        if re.search(pattern, code):
            return obf_name
    
    return 'unknown'
```

### 7. Multi-Language Support

Çoklu dil desteği eklemek için:

```python
TRANSLATIONS = {
    'en': {
        'deobf_success': 'Deobfuscation complete!',
        'dump_success': 'Dump complete!'
    },
    'tr': {
        'deobf_success': 'Kod temizleme tamamlandı!',
        'dump_success': 'Analiz tamamlandı!'
    }
}

def get_text(key, lang='tr'):
    return TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)
```

### 8. Rate Limiting Implementation

Spam'i önlemek için rate limiting:

```python
from collections import defaultdict
import time

user_cooldowns = defaultdict(list)

@bot.check
async def rate_limit_check(ctx):
    user_id = ctx.author.id
    current_time = time.time()
    
    # Son 60 saniye içindeki istekleri kontrol et
    user_cooldowns[user_id] = [
        t for t in user_cooldowns[user_id] 
        if current_time - t < 60
    ]
    
    if len(user_cooldowns[user_id]) >= 5:
        await ctx.send("⏰ Çok fazla istek! Lütfen bekleyin.")
        return False
    
    user_cooldowns[user_id].append(current_time)
    return True
```

### 9. Logging System

Detaylı loglama için:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('LuaDumperBot')

# Kullanım
logger.info(f'User {ctx.author.id} used deobfuscate command')
logger.error(f'Error processing file: {str(e)}')
```

### 10. Caching System

İşlenen dosyaları cache'lemek için:

```python
import hashlib
import pickle

cache = {}

def get_cache_key(code):
    return hashlib.md5(code.encode()).hexdigest()

def get_from_cache(code):
    key = get_cache_key(code)
    return cache.get(key)

def save_to_cache(code, result):
    key = get_cache_key(code)
    cache[key] = result
    
    # Dosyaya kaydet
    with open('cache.pkl', 'wb') as f:
        pickle.dump(cache, f)
```

## 🔧 Performance Optimization

### Memory Management

```python
import gc

@bot.command()
async def deobfuscate_optimized(ctx):
    # İşlem öncesi
    gc.collect()
    
    # İşlem
    # ...
    
    # İşlem sonrası
    del deobfuscator
    gc.collect()
```

### Async Processing

```python
import asyncio

async def process_large_file(code):
    """Büyük dosyaları async olarak işle"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(
        None, 
        LuaDeobfuscator(code).deobfuscate
    )
```

### Streaming Results

```python
async def stream_results(ctx, large_result):
    """Büyük sonuçları parça parça gönder"""
    chunks = [large_result[i:i+1900] for i in range(0, len(large_result), 1900)]
    
    for i, chunk in enumerate(chunks):
        await ctx.send(f"```lua\n{chunk}\n```")
        await asyncio.sleep(0.5)  # Rate limit için
```

## 📊 Monitoring ve Analytics

### Command Statistics

```python
command_stats = defaultdict(int)

@bot.event
async def on_command(ctx):
    command_stats[ctx.command.name] += 1
    
@bot.command(name='stats')
@commands.is_owner()
async def show_stats(ctx):
    stats_text = "\n".join([
        f"{cmd}: {count} uses" 
        for cmd, count in command_stats.items()
    ])
    await ctx.send(f"```\n{stats_text}\n```")
```

### Error Tracking

```python
error_log = []

@bot.event
async def on_command_error(ctx, error):
    error_log.append({
        'user': ctx.author.id,
        'command': ctx.command.name if ctx.command else 'unknown',
        'error': str(error),
        'timestamp': datetime.now()
    })
    
    logger.error(f"Command error: {error}")
```

## 🔒 Security Best Practices

### Input Validation

```python
def validate_lua_code(code):
    """Lua kodunu güvenlik için kontrol et"""
    dangerous_patterns = [
        r'os\.execute',
        r'io\.popen',
        r'loadstring',
        r'require\s*\(\s*["\']ffi["\']\s*\)',
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, code):
            return False, f"Dangerous pattern detected: {pattern}"
    
    return True, "OK"
```

### Token Protection

```python
# .gitignore dosyasına ekleyin
*.env
config_local.py
*.log
cache.pkl
```

### Encrypted Storage

```python
from cryptography.fernet import Fernet

def encrypt_token(token):
    key = Fernet.generate_key()
    f = Fernet(key)
    encrypted = f.encrypt(token.encode())
    return encrypted, key
```

## 🎨 Custom Commands

Kendi özel komutlarınızı ekleyin:

```python
@bot.command(name='compare')
async def compare_codes(ctx):
    """İki kod versiyonunu karşılaştır"""
    # İki dosya iste
    await ctx.send("İlk dosyayı gönderin (30 saniye içinde):")
    
    def check(m):
        return m.author == ctx.author and m.attachments
    
    try:
        msg1 = await bot.wait_for('message', check=check, timeout=30)
        await ctx.send("İkinci dosyayı gönderin:")
        msg2 = await bot.wait_for('message', check=check, timeout=30)
        
        # Karşılaştırma yap
        # ...
        
    except asyncio.TimeoutError:
        await ctx.send("Zaman aşımı!")
```

## 📱 Mobile Optimization

Mobil kullanıcılar için optimize edilmiş çıktı:

```python
def format_for_mobile(text, max_width=40):
    """Metni mobil için formatla"""
    lines = text.split('\n')
    formatted = []
    
    for line in lines:
        if len(line) > max_width:
            # Satırı böl
            words = line.split()
            current_line = ""
            for word in words:
                if len(current_line + word) > max_width:
                    formatted.append(current_line)
                    current_line = word + " "
                else:
                    current_line += word + " "
            formatted.append(current_line)
        else:
            formatted.append(line)
    
    return '\n'.join(formatted)
```

## 🌐 Web Dashboard

Flask ile web dashboard oluşturun:

```python
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('dashboard.html', stats=command_stats)

@app.route('/history')
def history():
    # İşlem geçmişini göster
    return render_template('history.html')

# Ayrı thread'de çalıştır
import threading
threading.Thread(target=lambda: app.run(port=5000)).start()
```

---

Bu özellikler ile bot'unuzu profesyonel bir araca dönüştürebilirsiniz!
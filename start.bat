@echo off
chcp 65001 > nul
cls
echo ====================================
echo   Lua Dumper ^& Deobfuscator Bot
echo ====================================
echo.

REM Python kontrolü
where python >nul 2>&1
if errorlevel 1 (
    echo [HATA] Python bulunamadi!
    echo Python'u python.org adresinden yukleyin
    echo.
    pause
    exit /b 1
)

echo [OK] Python bulundu: 
python --version
echo.

REM Paketleri kontrol et
echo [*] Paketler kontrol ediliyor...
python -c "import discord" >nul 2>&1
if errorlevel 1 (
    echo [*] discord.py yuklenmiyor...
    pip install discord.py requests urllib3
    echo.
) else (
    echo [OK] Paketler mevcut
)

echo.

REM .env dosyasından token'ı oku
if exist .env (
    echo [*] .env dosyasi bulundu, token okunuyor...
    for /f "tokens=1,2 delims==" %%a in (.env) do (
        if "%%a"=="DISCORD_BOT_TOKEN" set DISCORD_BOT_TOKEN=%%b
    )
    if defined DISCORD_BOT_TOKEN (
        echo [OK] Token .env dosyasindan yuklendi
    ) else (
        echo [UYARI] .env dosyasinda token bulunamadi
    )
) else (
    echo [UYARI] .env dosyasi bulunamadi
)

echo.

REM Token kontrolü
if not defined DISCORD_BOT_TOKEN (
    echo [!] Bot token'i ayarlanmamis!
    echo.
    echo Lutfen Discord bot token'inizi girin:
    set /p DISCORD_BOT_TOKEN="Token: "
    echo.
)

if "%DISCORD_BOT_TOKEN%"=="" (
    echo [HATA] Token bos olamaz!
    pause
    exit /b 1
)

echo [*] Bot baslatiliyor...
echo.
echo ====================================
echo.

REM Bot'u çalıştır ve hataları göster
python lua_dumper_bot.py
set ERROR_CODE=%ERRORLEVEL%

echo.
echo ====================================
if %ERROR_CODE% NEQ 0 (
    echo.
    echo [HATA] Bot hata ile kapandi! Kod: %ERROR_CODE%
    echo.
    echo Olasi nedenler:
    echo - Token gecersiz olabilir
    echo - Internet baglantisi yok
    echo - Bot izinleri eksik
    echo.
) else (
    echo.
    echo [*] Bot duzgun kapandi.
    echo.
)

pause
import discord
from discord.ext import commands
import asyncio
import re
import os
import tempfile
import base64
from datetime import datetime

# Bot Configuration
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

class AdvancedLuaDeobfuscator:
    """Gelişmiş Lua deobfuscator - Gerçek obfuscation pattern'lerini çözer"""
    
    def __init__(self, code):
        self.code = code
        self.original_code = code
        self.changes_made = []
        
    def log_change(self, description):
        """Yapılan değişiklikleri kaydet"""
        self.changes_made.append(description)
    
    def decode_all_strings(self):
        """Tüm string encoding tiplerini decode et"""
        original = self.code
        
        # 1. Hex strings (\x??)
        def hex_decode(match):
            try:
                return chr(int(match.group(1), 16))
            except:
                return match.group(0)
        self.code = re.sub(r'\\x([0-9a-fA-F]{2})', hex_decode, self.code)
        
        # 2. Octal strings (\???)
        def octal_decode(match):
            try:
                val = int(match.group(1), 8)
                if 0 <= val < 256:
                    return chr(val)
            except:
                pass
            return match.group(0)
        self.code = re.sub(r'\\(\d{1,3})', octal_decode, self.code)
        
        # 3. Unicode escapes (\u{????})
        def unicode_decode(match):
            try:
                return chr(int(match.group(1), 16))
            except:
                return match.group(0)
        self.code = re.sub(r'\\u\{([0-9a-fA-F]+)\}', unicode_decode, self.code)
        
        # 4. Decimal char codes - string.char(...)
        def char_decode(match):
            try:
                nums = [int(x.strip()) for x in match.group(1).split(',')]
                result = ''.join(chr(n) for n in nums if 0 <= n < 256)
                return f'"{result}"'
            except:
                return match.group(0)
        self.code = re.sub(r'string\.char\(([0-9,\s]+)\)', char_decode, self.code)
        
        # 5. String concatenation chains
        # "a" .. "b" .. "c" -> "abc"
        max_iterations = 10
        for _ in range(max_iterations):
            before = self.code
            self.code = re.sub(r'"([^"\\]*)"\s*\.\.\s*"([^"\\]*)"', r'"\1\2"', self.code)
            if before == self.code:
                break
        
        if self.code != original:
            self.log_change(f"Decoded {len(re.findall(r'\\\\x[0-9a-fA-F]', original))} string escapes")
        
        return self
    
    def decode_base64(self):
        """Base64 string'leri decode et"""
        original = self.code
        count = 0
        
        # Base64 pattern - en az 20 karakter
        pattern = r'["\']([A-Za-z0-9+/]{20,}={0,2})["\']'
        
        def try_decode(match):
            nonlocal count
            try:
                decoded = base64.b64decode(match.group(1)).decode('utf-8', errors='ignore')
                # Sadece printable karakterler varsa decode et
                if decoded and all(c.isprintable() or c in '\n\r\t' for c in decoded):
                    count += 1
                    return f'"{decoded}"'
            except:
                pass
            return match.group(0)
        
        self.code = re.sub(pattern, try_decode, self.code)
        
        if count > 0:
            self.log_change(f"Decoded {count} base64 strings")
        
        return self
    
    def constant_folding(self):
        """Sabit ifadeleri hesapla"""
        original = self.code
        
        # Matematiksel işlemler
        operations = [
            (r'(\d+)\s*\+\s*(\d+)', lambda a, b: str(int(a) + int(b))),
            (r'(\d+)\s*-\s*(\d+)', lambda a, b: str(int(a) - int(b))),
            (r'(\d+)\s*\*\s*(\d+)', lambda a, b: str(int(a) * int(b))),
            (r'(\d+)\s*/\s*(\d+)', lambda a, b: str(int(a) // int(b)) if int(b) != 0 else None),
            (r'(\d+)\s*%\s*(\d+)', lambda a, b: str(int(a) % int(b)) if int(b) != 0 else None),
        ]
        
        for pattern, operation in operations:
            def replacer(match):
                try:
                    result = operation(match.group(1), match.group(2))
                    return result if result is not None else match.group(0)
                except:
                    return match.group(0)
            
            self.code = re.sub(pattern, replacer, self.code)
        
        # Boolean işlemler
        self.code = re.sub(r'\btrue\s+and\s+true\b', 'true', self.code)
        self.code = re.sub(r'\bfalse\s+or\s+false\b', 'false', self.code)
        self.code = re.sub(r'\btrue\s+or\s+\w+', 'true', self.code)
        self.code = re.sub(r'\bfalse\s+and\s+\w+', 'false', self.code)
        
        if self.code != original:
            self.log_change("Folded constant expressions")
        
        return self
    
    def remove_dead_code(self):
        """Ölü/çöp kodu temizle"""
        original = self.code
        
        # if false then ... end blokları
        self.code = re.sub(r'if\s+false\s+then.*?end', '', self.code, flags=re.DOTALL)
        
        # Boş fonksiyonlar
        self.code = re.sub(r'local\s+function\s+\w+\s*\([^)]*\)\s*end', '', self.code)
        self.code = re.sub(r'function\s+\w+\s*\([^)]*\)\s*end', '', self.code)
        
        # Boş do...end blokları
        self.code = re.sub(r'do\s+end', '', self.code)
        
        # Gereksiz parantezler
        for _ in range(5):
            before = self.code
            self.code = re.sub(r'\(\s*\(([^()]+)\)\s*\)', r'(\1)', self.code)
            if before == self.code:
                break
        
        if self.code != original:
            self.log_change("Removed dead code blocks")
        
        return self
    
    def simplify_control_flow(self):
        """Kontrol akışını basitleştir"""
        original = self.code
        
        # if true then X end -> X
        self.code = re.sub(r'if\s+true\s+then\s+(.*?)\s+end', r'\1', self.code, flags=re.DOTALL)
        
        # while false do ... end -> (remove)
        self.code = re.sub(r'while\s+false\s+do.*?end', '', self.code, flags=re.DOTALL)
        
        # repeat ... until true -> (just execute once, remove loop)
        self.code = re.sub(r'repeat\s+(.*?)\s+until\s+true', r'\1', self.code, flags=re.DOTALL)
        
        # return (X) -> return X
        self.code = re.sub(r'return\s*\(\s*(.+?)\s*\)', r'return \1', self.code)
        
        if self.code != original:
            self.log_change("Simplified control flow")
        
        return self
    
    def rename_obfuscated_vars(self):
        """Obfuscate edilmiş değişken isimlerini düzelt"""
        original = self.code
        
        # Obfuscation pattern'leri
        patterns = [
            (r'\b[lI1O0]{3,}\b', 'obfuscated variable'),  # lIl1O0O gibi
            (r'\b_0x[0-9a-fA-F]{6,}\b', 'hex variable'),  # _0x4a3f2b gibi
            (r'\b__[A-Z_]{10,}\b', 'uppercase constant'),  # __ABCD_EFGH gibi
        ]
        
        var_counter = {}
        replacements = {}
        
        for pattern, var_type in patterns:
            matches = set(re.findall(pattern, self.code))
            for match in matches:
                if match not in replacements:
                    prefix = var_type.split()[0]
                    if prefix not in var_counter:
                        var_counter[prefix] = 1
                    replacements[match] = f'{prefix}_{var_counter[prefix]}'
                    var_counter[prefix] += 1
        
        # Değişkenleri değiştir (word boundary ile)
        for old_name, new_name in sorted(replacements.items(), key=lambda x: len(x[0]), reverse=True):
            self.code = re.sub(r'\b' + re.escape(old_name) + r'\b', new_name, self.code)
        
        if replacements:
            self.log_change(f"Renamed {len(replacements)} obfuscated variables")
        
        return self
    
    def unwrap_function_wrappers(self):
        """Fonksiyon wrapper'larını kaldır"""
        original = self.code
        
        # Pattern: local function f1() return f2() end
        # Sonra f1'i f2 ile değiştir
        wrapper_pattern = r'local\s+function\s+(\w+)\s*\([^)]*\)\s+return\s+(\w+)\s*\([^)]*\)\s+end'
        
        wrappers = {}
        for match in re.finditer(wrapper_pattern, self.code):
            wrapper_name = match.group(1)
            actual_name = match.group(2)
            wrappers[wrapper_name] = actual_name
        
        # Wrapper çağrılarını gerçek fonksiyonla değiştir
        for wrapper, actual in wrappers.items():
            self.code = re.sub(r'\b' + re.escape(wrapper) + r'\b', actual, self.code)
        
        if wrappers:
            self.log_change(f"Unwrapped {len(wrappers)} function wrappers")
        
        return self
    
    def decode_luraph_patterns(self):
        """Luraph obfuscator pattern'lerini çöz"""
        original = self.code
        
        # Luraph string obfuscation: getfenv()[string.char(...)]
        pattern = r'getfenv\(\)\[string\.char\(([0-9,\s]+)\)\]'
        
        def decode_luraph_string(match):
            try:
                nums = [int(x.strip()) for x in match.group(1).split(',')]
                result = ''.join(chr(n) for n in nums if 0 <= n < 256)
                return f'_G["{result}"]'
            except:
                return match.group(0)
        
        self.code = re.sub(pattern, decode_luraph_string, self.code)
        
        # LPH_ prefix'li obfuscated isimler
        lph_pattern = r'\bLPH_[A-Z_]+\b'
        lph_vars = set(re.findall(lph_pattern, self.code))
        
        if lph_vars:
            self.log_change(f"Found {len(lph_vars)} Luraph obfuscated names")
        
        if self.code != original:
            self.log_change("Decoded Luraph patterns")
        
        return self
    
    def decode_ironbrew_patterns(self):
        """Ironbrew obfuscator pattern'lerini çöz"""
        original = self.code
        
        # Ironbrew karakteristik pattern'ler
        # Genelde çok sayıda local değişken tanımı
        
        # VM bytecode pattern'i varsa belirt
        if 'Ironbrew' in self.code or 'IB2' in self.code:
            self.log_change("Detected Ironbrew obfuscation (VM-based, limited static analysis)")
        
        # Ironbrew genelde table-based obfuscation kullanır
        # local v1,v2,v3,v4,... = ... pattern'i
        mass_local_pattern = r'local\s+([a-z]\d+\s*,\s*){10,}'
        if re.search(mass_local_pattern, self.code):
            self.log_change("Found mass variable declarations (likely Ironbrew)")
        
        return self
    
    def beautify_code(self):
        """Kodu güzelce formatla"""
        lines = self.code.split('\n')
        formatted = []
        indent = 0
        
        for line in lines:
            stripped = line.strip()
            
            # Boş satırları koru
            if not stripped:
                formatted.append('')
                continue
            
            # Indent'i azalt
            if re.match(r'^(end|else|elseif|until)\b', stripped):
                indent = max(0, indent - 1)
            
            # Satırı ekle
            formatted.append('    ' * indent + stripped)
            
            # Indent'i artır
            if re.match(r'^(function|if|for|while|repeat|do)\b', stripped):
                if not stripped.endswith(' end'):
                    indent += 1
            
            # else/elseif için özel durum
            if re.match(r'^(else|elseif)\b', stripped):
                indent += 1
        
        self.code = '\n'.join(formatted)
        
        # Çoklu boş satırları temizle
        self.code = re.sub(r'\n{3,}', '\n\n', self.code)
        
        self.log_change("Beautified code formatting")
        
        return self
    
    def deobfuscate(self):
        """Tüm deobfuscation adımlarını çalıştır"""
        print("🔧 Starting deobfuscation...")
        
        # Sırayla tüm adımları çalıştır
        self.decode_all_strings()
        self.decode_base64()
        self.decode_luraph_patterns()
        self.decode_ironbrew_patterns()
        self.constant_folding()
        self.unwrap_function_wrappers()
        self.simplify_control_flow()
        self.remove_dead_code()
        self.rename_obfuscated_vars()
        self.beautify_code()
        
        print(f"✅ Deobfuscation complete! Made {len(self.changes_made)} improvements")
        
        return self.code
    
    def get_report(self):
        """Yapılan değişikliklerin raporunu döndür"""
        if not self.changes_made:
            return "No changes were made to the code."
        
        report = "**Deobfuscation Report:**\n"
        for i, change in enumerate(self.changes_made, 1):
            report += f"{i}. {change}\n"
        
        return report


class LuaDumper:
    """Lua kod analiz aracı"""
    
    def __init__(self, code):
        self.code = code
    
    def extract_functions(self):
        """Fonksiyonları bul"""
        # function name(...) veya local function name(...)
        pattern = r'(?:local\s+)?function\s+([a-zA-Z_][a-zA-Z0-9_:.]*)\s*\('
        matches = re.findall(pattern, self.code)
        return list(set(matches))
    
    def extract_variables(self):
        """Değişkenleri bul"""
        pattern = r'local\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*='
        matches = re.findall(pattern, self.code)
        return list(set(matches))
    
    def extract_strings(self):
        """String literal'leri bul"""
        pattern = r'["\']([^"\']{3,})["\']'
        matches = re.findall(pattern, self.code)
        # En uzun 10 string'i döndür
        return sorted(set(matches), key=len, reverse=True)[:10]
    
    def extract_requires(self):
        """require() çağrılarını bul"""
        pattern = r'require\s*\(\s*["\']([^"\']+)["\']\s*\)'
        matches = re.findall(pattern, self.code)
        return list(set(matches))
    
    def count_loops(self):
        """Döngü sayısını say"""
        for_count = len(re.findall(r'\bfor\s+', self.code))
        while_count = len(re.findall(r'\bwhile\s+', self.code))
        repeat_count = len(re.findall(r'\brepeat\s+', self.code))
        return for_count + while_count + repeat_count
    
    def dump(self):
        """Tam analiz yap"""
        return {
            'functions': self.extract_functions(),
            'variables': self.extract_variables(),
            'strings': self.extract_strings(),
            'requires': self.extract_requires(),
            'stats': {
                'lines': len(self.code.split('\n')),
                'functions': len(self.extract_functions()),
                'loops': self.count_loops(),
            }
        }


# Discord Bot Commands

@bot.event
async def on_ready():
    print(f'✅ Bot logged in as {bot.user}')
    print(f'📊 Connected to {len(bot.guilds)} server(s)')
    print('🚀 Ready to deobfuscate!')

@bot.command(name='deobfuscate', aliases=['deobf', 'clean'])
async def deobfuscate_code(ctx):
    """Lua kodunu deobfuscate et"""
    
    # İşlem başlangıç mesajı
    embed = discord.Embed(
        title="🔄 Deobfuscating Code",
        description="Processing your Lua code...",
        color=discord.Color.blue()
    )
    status_msg = await ctx.send(embed=embed)
    
    # Kodu al
    code = None
    
    if ctx.message.attachments:
        attachment = ctx.message.attachments[0]
        if attachment.filename.endswith(('.lua', '.luau', '.txt')):
            code = await attachment.read()
            code = code.decode('utf-8', errors='ignore')
    
    if not code:
        # Code block'tan al
        content = ctx.message.content
        code_match = re.search(r'```(?:lua|luau)?\n(.*?)\n```', content, re.DOTALL)
        if code_match:
            code = code_match.group(1)
    
    if not code:
        embed = discord.Embed(
            title="❌ Error",
            description="Please provide Lua code!\n\n**Methods:**\n• Attach a .lua file\n• Use code block: \\`\\`\\`lua\\ncode\\`\\`\\`",
            color=discord.Color.red()
        )
        await status_msg.edit(embed=embed)
        return
    
    try:
        # Deobfuscate
        deobfuscator = AdvancedLuaDeobfuscator(code)
        deobfuscated = deobfuscator.deobfuscate()
        report = deobfuscator.get_report()
        
        # Başarı mesajı
        embed = discord.Embed(
            title="✅ Deobfuscation Complete",
            description=report,
            color=discord.Color.green()
        )
        embed.add_field(
            name="📊 Results",
            value=f"Original: {len(code)} chars\nDeobfuscated: {len(deobfuscated)} chars",
            inline=False
        )
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        await status_msg.edit(embed=embed)
        
        # Kodu gönder
        if len(deobfuscated) < 1900:
            await ctx.send(f"```lua\n{deobfuscated}\n```")
        else:
            # Dosya olarak gönder
            with tempfile.NamedTemporaryFile(mode='w', suffix='.lua', delete=False, encoding='utf-8') as f:
                f.write(deobfuscated)
                temp_path = f.name
            
            with open(temp_path, 'rb') as f:
                await ctx.send(file=discord.File(f, 'deobfuscated.lua'))
            
            os.unlink(temp_path)
        
    except Exception as e:
        embed = discord.Embed(
            title="❌ Deobfuscation Failed",
            description=f"Error: {str(e)}",
            color=discord.Color.red()
        )
        await status_msg.edit(embed=embed)


@bot.command(name='dump', aliases=['analyze', 'scan'])
async def dump_code(ctx):
    """Lua kodunu analiz et"""
    
    embed = discord.Embed(
        title="🔍 Analyzing Code",
        description="Scanning your Lua code...",
        color=discord.Color.blue()
    )
    status_msg = await ctx.send(embed=embed)
    
    # Kodu al
    code = None
    
    if ctx.message.attachments:
        attachment = ctx.message.attachments[0]
        if attachment.filename.endswith(('.lua', '.luau', '.txt')):
            code = await attachment.read()
            code = code.decode('utf-8', errors='ignore')
    
    if not code:
        content = ctx.message.content
        code_match = re.search(r'```(?:lua|luau)?\n(.*?)\n```', content, re.DOTALL)
        if code_match:
            code = code_match.group(1)
    
    if not code:
        embed = discord.Embed(
            title="❌ Error",
            description="Please provide Lua code!",
            color=discord.Color.red()
        )
        await status_msg.edit(embed=embed)
        return
    
    try:
        # Analiz yap
        dumper = LuaDumper(code)
        result = dumper.dump()
        
        # Sonuçları göster
        embed = discord.Embed(
            title="✅ Code Analysis Complete",
            color=discord.Color.green()
        )
        
        # İstatistikler
        stats = result['stats']
        embed.add_field(
            name="📊 Statistics",
            value=f"Lines: **{stats['lines']}**\nFunctions: **{stats['functions']}**\nLoops: **{stats['loops']}**",
            inline=False
        )
        
        # Fonksiyonlar
        if result['functions']:
            funcs = result['functions'][:10]
            func_text = '\n'.join([f"• `{f}`" for f in funcs])
            if len(result['functions']) > 10:
                func_text += f"\n*...and {len(result['functions']) - 10} more*"
            embed.add_field(name="⚙️ Functions", value=func_text, inline=False)
        
        # Değişkenler
        if result['variables']:
            vars = result['variables'][:10]
            var_text = '\n'.join([f"• `{v}`" for v in vars])
            if len(result['variables']) > 10:
                var_text += f"\n*...and {len(result['variables']) - 10} more*"
            embed.add_field(name="📦 Variables", value=var_text, inline=False)
        
        # Requires
        if result['requires']:
            req_text = '\n'.join([f"• `{r}`" for r in result['requires']])
            embed.add_field(name="📚 Requires", value=req_text, inline=False)
        
        # Önemli stringler
        if result['strings']:
            str_text = '\n'.join([f"• \"{s[:40]}{'...' if len(s) > 40 else ''}\"" for s in result['strings'][:5]])
            embed.add_field(name="📝 Notable Strings", value=str_text, inline=False)
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        await status_msg.edit(embed=embed)
        
    except Exception as e:
        embed = discord.Embed(
            title="❌ Analysis Failed",
            description=f"Error: {str(e)}",
            color=discord.Color.red()
        )
        await status_msg.edit(embed=embed)


@bot.command(name='full', aliases=['complete', 'all'])
async def full_process(ctx):
    """Hem deobfuscate hem analyze yap"""
    
    embed = discord.Embed(
        title="🔄 Full Processing",
        description="Deobfuscating and analyzing...",
        color=discord.Color.purple()
    )
    status_msg = await ctx.send(embed=embed)
    
    # Kodu al
    code = None
    
    if ctx.message.attachments:
        attachment = ctx.message.attachments[0]
        if attachment.filename.endswith(('.lua', '.luau', '.txt')):
            code = await attachment.read()
            code = code.decode('utf-8', errors='ignore')
    
    if not code:
        content = ctx.message.content
        code_match = re.search(r'```(?:lua|luau)?\n(.*?)\n```', content, re.DOTALL)
        if code_match:
            code = code_match.group(1)
    
    if not code:
        embed = discord.Embed(
            title="❌ Error",
            description="Please provide Lua code!",
            color=discord.Color.red()
        )
        await status_msg.edit(embed=embed)
        return
    
    try:
        # Deobfuscate
        deobfuscator = AdvancedLuaDeobfuscator(code)
        deobfuscated = deobfuscator.deobfuscate()
        report = deobfuscator.get_report()
        
        # Analyze
        dumper = LuaDumper(deobfuscated)
        analysis = dumper.dump()
        
        # Sonuçları göster
        embed = discord.Embed(
            title="✅ Full Processing Complete",
            description=report,
            color=discord.Color.green()
        )
        
        stats = analysis['stats']
        embed.add_field(
            name="📊 Code Statistics",
            value=f"Lines: {stats['lines']} | Functions: {stats['functions']} | Loops: {stats['loops']}",
            inline=False
        )
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        await status_msg.edit(embed=embed)
        
        # Deobfuscated kodu gönder
        if len(deobfuscated) < 1900:
            await ctx.send(f"**Deobfuscated Code:**\n```lua\n{deobfuscated}\n```")
        else:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.lua', delete=False, encoding='utf-8') as f:
                f.write(deobfuscated)
                temp_path = f.name
            
            with open(temp_path, 'rb') as f:
                await ctx.send(file=discord.File(f, 'deobfuscated.lua'))
            
            os.unlink(temp_path)
        
    except Exception as e:
        embed = discord.Embed(
            title="❌ Processing Failed",
            description=f"Error: {str(e)}",
            color=discord.Color.red()
        )
        await status_msg.edit(embed=embed)


@bot.command(name='help', aliases=['commands', 'yardim'])
async def help_command(ctx):
    """Yardım mesajı"""
    embed = discord.Embed(
        title="🤖 Advanced Lua Deobfuscator Bot",
        description="Powerful Lua/Luau deobfuscation and analysis tool",
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="!deobfuscate (or !deobf, !clean)",
        value="Clean and deobfuscate Lua code\nSupports: Hex, Base64, Luraph, Ironbrew patterns",
        inline=False
    )
    
    embed.add_field(
        name="!dump (or !analyze, !scan)",
        value="Analyze Lua code structure\nShows functions, variables, strings, stats",
        inline=False
    )
    
    embed.add_field(
        name="!full (or !complete, !all)",
        value="Both deobfuscate AND analyze",
        inline=False
    )
    
    embed.add_field(
        name="📤 How to Use",
        value="• Attach a `.lua` file\n• Or use code block: \\`\\`\\`lua\\ncode\\`\\`\\`",
        inline=False
    )
    
    embed.add_field(
        name="🎯 Supported Obfuscators",
        value="• String obfuscation (hex, octal, base64)\n• Luraph patterns\n• Ironbrew detection\n• Control flow simplification\n• Variable renaming\n• Constant folding",
        inline=False
    )
    
    embed.set_footer(text="Made for Roblox Luau | Much more powerful than v1")
    
    await ctx.send(embed=embed)


# Bot başlat
if __name__ == "__main__":
    TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    
    if not TOKEN:
        print("=" * 60)
        print("🔑 Discord Bot Token Required!")
        print("=" * 60)
        print("Set DISCORD_BOT_TOKEN environment variable or enter below:")
        TOKEN = input("Token: ").strip()
    
    if TOKEN:
        print("\n🚀 Starting bot...")
        bot.run(TOKEN)
    else:
        print("❌ No token provided. Exiting...")
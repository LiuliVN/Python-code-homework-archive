#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
████████████████████████████████████████████████████████████████████████████████
█                                                                              █
█            PYTHON MALWARE SCANNER ULTIMATE - BẢN VŨ TRỤ 2.0                 █
█        PHÁT HIỆN BOTNET - KEYLOGGER - WEBHOOK - STEALER - RANSOMWARE         █
█          TỰ ĐỘNG GIẢI MÃ OBF - GIẢI MÃ SHENRON - ENJULY - MÃ HÓA            █
█              PHÂN TÍCH CHI TIẾT TỪNG DÒNG - CHECK TỪNG FILE                 █
█                         MADE BY LEE MINH BON - AEHB                         █
█                                                                              █
████████████████████████████████████████████████████████████████████████████████
"""

import os
import sys
import re
import base64
import zlib
import hashlib
import urllib.request
import urllib.parse
import ssl
import time
import json
import ast
import dis
import binascii
import marshal
import pickle
import codecs
from pathlib import Path
from typing import List, Dict, Tuple, Set, Optional, Any
from datetime import datetime

# ============ MÀU SẮC ============
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    PURPLE = '\033[95m'
    ORANGE = '\033[38;5;208m'
    PINK = '\033[38;5;205m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    RESET = '\033[0m'
    WHITE = '\033[97m'


# ============ DANH SÁCH PATTERN NGUY HIỂM ============
MALICIOUS_PATTERNS = {
    'WEBHOOK': {
        'patterns': [
            r'discord\.com/api/webhooks/[a-zA-Z0-9_\-]+/[a-zA-Z0-9_\-]+',
            r'discordapp\.com/api/webhooks/[a-zA-Z0-9_\-]+/[a-zA-Z0-9_\-]+',
            r'canary\.discord\.com/api/webhooks/[a-zA-Z0-9_\-]+/[a-zA-Z0-9_\-]+',
            r'ptb\.discord\.com/api/webhooks/[a-zA-Z0-9_\-]+/[a-zA-Z0-9_\-]+',
            r'api\.telegram\.org/bot[0-9]+:[A-Za-z0-9_\-]+',
            r'slack\.com/services/[A-Z0-9]+/[A-Z0-9]+/[a-zA-Z0-9]+',
            r'https?://[^\s"\']+webhook[^\s"\']*',
            r'hook\.site/[a-zA-Z0-9]+',
            r'webhook\.site/[a-zA-Z0-9]+',
        ],
        'weight': 50,
        'desc': 'WEBHOOK - Gửi dữ liệu ra ngoài'
    },
    'KEYLOGGER': {
        'patterns': [
            r'pynput\.keyboard',
            r'keyboard\.hook',
            r'keyboard\.on_press',
            r'keyboard\.on_release',
            r'keyboard\.record',
            r'pyhook',
            r'GetAsyncKeyState',
            r'keyboard_listener',
            r'win32api\.GetKeyState',
            r'ctypes\.windll\.user32\.GetAsyncKeyState',
            r'SetWindowsHookEx',
            r'WH_KEYBOARD_LL',
            r'pythoncom\.PumpMessages',
            r'keyboard\.add_hotkey',
            r'keyboard\.wait',
        ],
        'weight': 60,
        'desc': 'KEYLOGGER - Ghi lại toàn bộ phím bấm'
    },
    'BOTNET_C2': {
        'patterns': [
            r'socket\.socket\s*\(',
            r'socket\.connect\s*\(',
            r'socket\.bind\s*\(',
            r'socket\.listen\s*\(',
            r'telnetlib',
            r'asyncore',
            r'asyncio\.start_server',
            r'threading\.Thread\s*\(',
            r'subprocess\.Popen\s*\(',
            r'os\.system\s*\(',
            r'exec\s*\([^)]+\)',
            r'eval\s*\([^)]+\)',
            r'__import__\s*\([^)]+\)',
            r'compile\s*\([^)]+\)',
            r'execfile\s*\(',
            r'BaseHTTPRequestHandler',
            r'socketserver',
            r'\.connect\s*\(\s*["\'][^\s"\']+["\']',
            r'reverse_shell',
            r'bind_shell',
            r'\bbackdoor\b',
            r'\bc2[_\-\s]?(server|panel|domain|url|address)\b',
            r'command\s*(and|&)\s*control',
        ],
        'weight': 40,
        'desc': 'BOTNET/C2 - Kết nối điều khiển từ xa'
    },
    'STEALER': {
        # Strong signals: these are specific to actually reading OTHER
        # applications' stored credentials (browser profile files, Discord
        # token grabs, etc). Generic words like "password"/"token"/"secret"
        # were removed from here - they match completely normal auth code
        # (login forms, .env loaders, API clients) and caused constant false
        # positives at a very high 45-point weight.
        'patterns': [
            r'chrome\.Default',
            r'cookies\.sqlite',
            r'Login Data',
            r'Web Data',
            r'Discord\s*token',
            r'\bkeyring\b',
            r'\bkeychain\b',
            r'extract.*token',
            r'get.*password.*chrome|get.*password.*firefox|get.*password.*browser',
        ],
        'weight': 45,
        'desc': 'STEALER - Trộm token/password/cookie từ ứng dụng khác'
    },
    'CREDENTIAL_MENTION': {
        # Weak signal only: the code merely mentions these words somewhere.
        # Very common in totally legitimate code, so this contributes a
        # small amount to the score rather than a large one.
        'patterns': [
            r'\bpassword\b',
            r'\btoken\b',
            r'\bsecret\b',
            r'\bapi_key\b',
            r'\bcredentials\b',
            r'document\.cookie',
            r'localStorage',
            r'sessionStorage',
        ],
        'weight': 3,
        'desc': 'Có nhắc đến từ khóa liên quan credential (không nhất thiết là mã độc)'
    },
    'RANSOMWARE': {
        'patterns': [
            r'Crypto\.[A-Z]{2,}',
            r'Fernet',
            r'RSA\.generate',
            r'encrypt\s*\(',
            r'decrypt\s*\(',
            r'\.encrypted',
            r'\.locked',
            r'\.crypted',
            r'ransom',
            r'bitcoin',
            r'monero',
            r'wallet',
            r'AES',
            r'blowfish',
            r'pgpy',
            r'cryptography',
            r'decrypt.*file',
            r'encrypt.*file',
        ],
        'weight': 55,
        'desc': 'RANSOMWARE - Mã hóa file đòi tiền chuộc'
    },
    'PERSISTENCE': {
        'patterns': [
            r'winreg\.SetValue',
            r'winreg\.CreateKey',
            r'startup',
            r'%APPDATA%',
            r'%USERPROFILE%',
            r'/etc/init.d',
            r'/etc/systemd',
            r'/Library/LaunchAgents',
            r'Startup',
            r'autorun',
            r'schedule',
            r'persistence',
            r'register.*startup',
            r'add.*startup',
            r'create.*service',
        ],
        'weight': 25,
        'desc': 'PERSISTENCE - Tự khởi động cùng hệ thống'
    },
    'CRYPTOMINER': {
        'patterns': [
            r'mining',
            r'cryptonight',
            r'ethash',
            r'xmrig',
            r'miner',
            r'pool\.supportxmr',
            r'stratum\+tcp',
            r'cryptopool',
            r'coin.*mining',
            r'mine.*coin',
            r'cpu.*miner',
            r'gpu.*miner',
        ],
        'weight': 35,
        'desc': 'CRYPTOMINER - Đào tiền ảo sử dụng CPU/GPU'
    },
    'REMOTE_ACCESS': {
        'patterns': [
            r'paramiko',
            r'pxssh',
            r'vnc',
            r'rdp',
            r'teamviewer',
            r'anydesk',
            r'screenconnect',
            r'ssh',
            r'telnet',
            r'remote.*access',
            r'remote.*control',
        ],
        'weight': 30,
        'desc': 'REMOTE ACCESS - Truy cập từ xa trái phép'
    },
    'OBFUSCATION': {
        'patterns': [
            r'base64\.b64decode',
            r'base64\.b85decode',
            r'base64\.a85decode',
            r'zlib\.decompress',
            r'marshal\.loads',
            r'pickle\.loads',
            r'codecs\.decode',
            r'bytes\.fromhex',
            r'int\.from_bytes',
            r'exec\s*\(\s*compile\s*\(',
            r'eval\s*\(\s*["\'][^"\']*["\']\s*\)',
            r'__import__\s*\(\s*["\']marshal["\']',
            r'__import__\s*\(\s*["\']zlib["\']',
            r'__import__\s*\(\s*["\']base64["\']',
        ],
        'weight': 30,
        'desc': 'MÃ HÓA/OBFUSCATION - Che giấu mã nguồn'
    }
}

# ============ PATTERN ĐÃ COMPILE SẴN (Tối ưu tốc độ) ============
# re.compile() một lần khi module được load, thay vì compile lại pattern
# ở mỗi lần quét file -> nhanh hơn đáng kể khi quét nhiều file / file lớn.
COMPILED_MALICIOUS_PATTERNS = {
    category: {
        'compiled': [re.compile(p, re.IGNORECASE | re.DOTALL) for p in info['patterns']],
        'weight': info['weight'],
        'desc': info['desc'],
    }
    for category, info in MALICIOUS_PATTERNS.items()
}

# ============ IMPORT NGUY HIỂM ============
DANGEROUS_IMPORTS = {
    'pynput': 'KEYLOGGER - Ghi lại phím bấm',
    'keyboard': 'KEYLOGGER - Ghi lại phím bấm',
    'pyhook': 'KEYLOGGER - Ghi lại phím bấm',
    'win32api': 'API WINDOWS - Truy cập hệ thống',
    'ctypes': 'API WINDOWS - Gọi trực tiếp hàm hệ thống',
    'socket': 'MẠNG - Kết nối Internet/Server',
    'telnetlib': 'MẠNG - Kết nối từ xa',
    'asyncore': 'MẠNG - Server/C2',
    'subprocess': 'THỰC THI - Chạy lệnh hệ thống',
    'marshal': 'MÃ HÓA - Nạp bytecode',
    'pickle': 'MÃ HÓA - Nạp dữ liệu tuần tự',
    'cryptography': 'MÃ HÓA - Mã hóa dữ liệu',
    'Crypto': 'MÃ HÓA - Mã hóa dữ liệu',
    'requests': 'MẠNG - Gửi HTTP request',
    'urllib': 'MẠNG - Gửi HTTP request',
    'aiohttp': 'MẠNG - Gửi HTTP async',
    'paramiko': 'REMOTE - SSH từ xa',
    'psutil': 'HỆ THỐNG - Quét thông tin hệ thống',
    'pyautogui': 'CHỤP MÀN - Chụp màn hình',
    'keyring': 'LƯU TRỮ - Lấy mật khẩu lưu trữ',
}

# ============ HÀM TIỆN ÍCH ============

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def detect_encoding(data: bytes) -> str:
    encodings = ['utf-8', 'utf-16', 'utf-32', 'cp1252', 'latin-1', 'ascii', 'cp437', 'cp850']
    for enc in encodings:
        try:
            data.decode(enc)
            return enc
        except Exception:
            continue
    return 'utf-8'

def extract_strings(data: bytes) -> List[str]:
    strings = []
    current = b''
    for b in data:
        if 32 <= b <= 126 or b in [9, 10, 13]:
            current += bytes([b])
        else:
            if len(current) >= 4:
                try:
                    strings.append(current.decode('utf-8', errors='ignore'))
                except Exception:
                    pass
            current = b''
    if len(current) >= 4:
        try:
            strings.append(current.decode('utf-8', errors='ignore'))
        except Exception:
            pass
    return strings

def check_suspicious_strings(strings: List[str]) -> List[Tuple[str, str, str]]:
    suspicious = []
    
    webhook_patterns = [
        re.compile(r'discord\.(com|app)\.(com|net)/api/webhooks/[a-zA-Z0-9_\-]+/[a-zA-Z0-9_\-]+'),
        re.compile(r'api\.telegram\.org/bot[0-9]+:[A-Za-z0-9_\-]+'),
        re.compile(r'https?://[^\s"\']*webhook[^\s"\']*'),
    ]
    ip_pattern = re.compile(r'\b(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b')
    url_pattern = re.compile(r'https?://[^\s\'"<>\[\]]+')
    
    for s in strings:
        for wp in webhook_patterns:
            if wp.search(s):
                suspicious.append(('WEBHOOK', s[:200], 'Phát hiện webhook'))
                break
        
        if ip_pattern.search(s):
            ip = ip_pattern.search(s).group()
            if not ip.startswith(('127.', '192.168.', '10.', '172.16.', '172.17.', '172.18.', '172.19.', '172.20.', '172.21.', '172.22.', '172.23.', '172.24.', '172.25.', '172.26.', '172.27.', '172.28.', '172.29.', '172.30.', '172.31.')):
                suspicious.append(('IP_LẠ', s[:200], f'IP: {ip}'))
        
        urls = url_pattern.findall(s)
        for url in urls:
            suspicious.append(('URL', url[:200], f'URL: {url}'))
        
        if 'password' in s.lower() or 'token' in s.lower() or 'secret' in s.lower():
            suspicious.append(('CREDENTIAL', s[:200], 'Chứa từ khóa password/token/secret'))
        
        if 'api_key' in s.lower() or 'apikey' in s.lower():
            suspicious.append(('API_KEY', s[:200], 'Chứa API key'))
        
        if 'bitcoin' in s.lower() or 'monero' in s.lower() or 'wallet' in s.lower():
            suspicious.append(('CRYPTO_WALLET', s[:200], 'Chứa ví crypto'))
        
        if 'steal' in s.lower() or 'grab' in s.lower():
            if 'token' in s.lower() or 'password' in s.lower():
                suspicious.append(('STEALER', s[:200], 'Từ khóa steal/grab kết hợp với token/password'))
    
    return suspicious

# ============ GIẢI MÃ SIÊU VIP ============

def decode_obfuscated_code_ultimate(code: str) -> Dict[str, str]:
    """Giải mã obfuscation - Bao gồm SHENRON, ENJULY, các loại mã hóa"""
    decoded = {}
    
    # 1. BASE64
    b64_patterns = [
        r'base64\.b64decode\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)',
        r'base64\.b64decode\s*\(\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\)',
        r'base64\.b64decode\s*\(\s*__import__\s*\(\s*["\']base64["\']\s*\)\s*\.\s*b64decode\s*\(\s*[\'"]([^\'"]+)[\'"]',
        r'base64\.b64decode\s*\(\s*[a-zA-Z_][a-zA-Z0-9_]*\s*\+\s*["\'][^\'"]*["\']',
    ]
    for pattern in b64_patterns:
        matches = re.findall(pattern, code)
        for match in matches:
            try:
                if isinstance(match, tuple):
                    match = match[0] if match else ''
                if match and len(match) > 10:
                    # Thử decode base64
                    try:
                        decoded_str = base64.b64decode(match).decode('utf-8', errors='ignore')
                        if len(decoded_str) > 20:
                            decoded['base64'] = decoded_str
                    except Exception:
                        # Thử với padding
                        try:
                            decoded_str = base64.b64decode(match + '==' if len(match) % 4 else match).decode('utf-8', errors='ignore')
                            if len(decoded_str) > 20:
                                decoded['base64_padded'] = decoded_str
                        except Exception:
                            pass
            except Exception:
                pass
    
    # 2. ZLIB
    zlib_patterns = [
        r'zlib\.decompress\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)',
        r'zlib\.decompress\s*\(\s*base64\.b64decode\s*\(\s*[\'"]([^\'"]+)[\'"]',
        r'zlib\.decompress\s*\(\s*[a-zA-Z_][a-zA-Z0-9_]*\s*\)',
    ]
    for pattern in zlib_patterns:
        matches = re.findall(pattern, code)
        for match in matches:
            try:
                if isinstance(match, tuple):
                    match = match[0] if match else ''
                if match and len(match) > 10:
                    data = base64.b64decode(match) if len(match) % 4 == 0 else base64.b64decode(match + '==')
                    decoded_str = zlib.decompress(data).decode('utf-8', errors='ignore')
                    if len(decoded_str) > 20:
                        decoded['zlib'] = decoded_str
            except Exception:
                pass
    
    # 3. HEX
    hex_patterns = [
        r'bytes\.fromhex\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)',
        r'binascii\.unhexlify\s*\(\s*[\'"]([^\'"]+)[\'"]',
        r'int\.from_bytes\s*\(.*?\)',
        r'codecs\.decode\s*\(\s*[\'"]([^\'"]+)[\'"]\s*,\s*["\']hex["\']',
    ]
    for pattern in hex_patterns:
        matches = re.findall(pattern, code)
        for match in matches:
            try:
                if isinstance(match, tuple):
                    match = match[0] if match else ''
                if match and len(match) > 10:
                    hex_bytes = bytes.fromhex(match)
                    decoded_str = hex_bytes.decode('utf-8', errors='ignore')
                    if len(decoded_str) > 20:
                        decoded['hex'] = decoded_str
            except Exception:
                pass
    
    # 4. MARSHAL
    # SECURITY: never call marshal.loads() on data pulled from the file being
    # scanned. marshal.loads on untrusted bytes can crash the interpreter or
    # execute attacker-controlled code objects - the exact opposite of what a
    # malware scanner should do. We only report that marshal usage was found
    # and show a safe preview of the raw (still-encoded) payload.
    marshal_patterns = [
        r'marshal\.loads\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)',
        r'marshal\.loads\s*\(\s*base64\.b64decode\s*\(\s*[\'"]([^\'"]+)[\'"]',
        r'__import__\s*\(\s*["\']marshal["\']\)\s*\.\s*loads\s*\(\s*[\'"]([^\'"]+)[\'"]',
    ]
    for pattern in marshal_patterns:
        matches = re.findall(pattern, code)
        for match in matches:
            if isinstance(match, tuple):
                match = match[0] if match else ''
            if match and len(match) > 10:
                decoded['marshal_raw_payload_UNSAFE_NOT_EXECUTED'] = (
                    f"[marshal.loads() phát hiện - KHÔNG thực thi để đảm bảo an toàn] "
                    f"payload (base64/raw, {len(match)} ký tự): {match[:200]}"
                )
    
    # 5. PICKLE
    # SECURITY: same reasoning as marshal above - pickle.loads() on untrusted
    # data is arbitrary code execution. Never deserialize it, just flag it.
    pickle_patterns = [
        r'pickle\.loads\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)',
        r'pickle\.loads\s*\(\s*base64\.b64decode\s*\(\s*[\'"]([^\'"]+)[\'"]',
    ]
    for pattern in pickle_patterns:
        matches = re.findall(pattern, code)
        for match in matches:
            if isinstance(match, tuple):
                match = match[0] if match else ''
            if match and len(match) > 10:
                decoded['pickle_raw_payload_UNSAFE_NOT_EXECUTED'] = (
                    f"[pickle.loads() phát hiện - KHÔNG thực thi để đảm bảo an toàn] "
                    f"payload (base64/raw, {len(match)} ký tự): {match[:200]}"
                )
    
    # 6. exec với chuỗi dài (SHENRON style)
    exec_patterns = [
        r'exec\s*\(\s*["\']([^\'"]+)["\']\s*\)',
        r'exec\s*\(\s*["\']([^\'"]+)["\']\s*\.\s*replace\s*\(',
        r'eval\s*\(\s*["\']([^\'"]+)["\']\s*\)',
    ]
    for pattern in exec_patterns:
        matches = re.findall(pattern, code, re.DOTALL)
        for match in matches:
            if isinstance(match, tuple):
                match = match[0] if match else ''
            if match and len(match) > 100:
                decoded['exec_string'] = match[:5000]
    
    # 7. URL Decode
    url_patterns = [
        r'urllib\.parse\.unquote\s*\(\s*[\'"]([^\'"]+)[\'"]',
        r'urllib\.parse\.unquote_plus\s*\(\s*[\'"]([^\'"]+)[\'"]',
    ]
    for pattern in url_patterns:
        matches = re.findall(pattern, code)
        for match in matches:
            try:
                if isinstance(match, tuple):
                    match = match[0] if match else ''
                if match:
                    decoded_str = urllib.parse.unquote(match)
                    if len(decoded_str) > 20:
                        decoded['url_decode'] = decoded_str
            except Exception:
                pass
    
    return decoded

def deep_decode_all_layers(code: str, max_depth: int = 5) -> Dict[str, str]:
    """Giải mã nhiều lớp - Đệ quy giải mã"""
    all_decoded = {}
    current_code = code
    depth = 0
    
    while depth < max_depth:
        new_decoded = decode_obfuscated_code_ultimate(current_code)
        if not new_decoded:
            break
        
        # Lưu kết quả
        for key, value in new_decoded.items():
            if value and len(value) > 20:
                all_decoded[f'{key}_layer_{depth}'] = value[:10000]
                # Thử giải mã tiếp với code đã giải mã
                if len(value) > 100:
                    next_level = deep_decode_all_layers(value, max_depth=2)
                    for k2, v2 in next_level.items():
                        if v2 and len(v2) > 20:
                            all_decoded[f'{k2}_layer_{depth+1}'] = v2[:10000]
        
        # Lấy decoded string đầu tiên để tiếp tục
        if new_decoded:
            current_code = list(new_decoded.values())[0]
        depth += 1
    
    return all_decoded

# ============ PHÂN TÍCH CHI TIẾT ============

def analyze_code_deep(code: str) -> Dict:
    """Phân tích sâu từng dòng code"""
    result = {
        'total_lines': len(code.split('\n')),
        'functions': [],
        'classes': [],
        'imports': [],
        'has_main': False,
        'has_try_except': False,
        'has_while_true': False,
        'has_network': False,
        'has_file_ops': False,
        'has_system_calls': False,
        'has_exec_eval': False,
        'has_obfuscation': False,
        'has_webhook': False,
        'dangerous_patterns': [],
        'variables': [],
        'strings': [],
    }
    
    # Tìm functions
    func_matches = re.findall(r'def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(', code)
    result['functions'] = list(set(func_matches))
    
    # Tìm classes
    class_matches = re.findall(r'class\s+([a-zA-Z_][a-zA-Z0-9_]*)', code)
    result['classes'] = list(set(class_matches))
    
    # Tìm imports
    import_matches = re.findall(r'(?:import|from)\s+([a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)*)', code)
    result['imports'] = list(set(import_matches))
    
    # Tìm variables
    var_matches = re.findall(r'([a-zA-Z_][a-zA-Z0-9_]*)\s*=', code)
    result['variables'] = list(set(var_matches))[:20]
    
    # Tìm strings
    str_matches = re.findall(r'["\']([^"\']+)["\']', code)
    result['strings'] = [s for s in str_matches if len(s) > 5][:20]
    
    # Kiểm tra main
    if re.search(r'if\s+__name__\s*==\s*["\']__main__["\']', code):
        result['has_main'] = True
    
    # Kiểm tra try/except
    if re.search(r'try\s*:', code) and re.search(r'except', code):
        result['has_try_except'] = True
    
    # Kiểm tra while True
    if re.search(r'while\s+True', code):
        result['has_while_true'] = True
    
    # Kiểm tra mạng
    if re.search(r'socket|requests|urllib|aiohttp|httpx|http\.client', code):
        result['has_network'] = True
    
    # Kiểm tra file operations
    if re.search(r'open\s*\(|os\.remove|os\.rename|shutil\.|pathlib', code):
        result['has_file_ops'] = True
    
    # Kiểm tra system calls
    if re.search(r'os\.system|subprocess|os\.popen', code):
        result['has_system_calls'] = True
    
    # Kiểm tra exec/eval
    if re.search(r'exec\s*\(|eval\s*\(|compile\s*\(', code):
        result['has_exec_eval'] = True
    
    # Kiểm tra obfuscation
    obfuscation_keywords = ['base64', 'zlib', 'marshal', 'pickle', 'exec', 'eval', 'compile', 'fromhex', 'unhexlify']
    for kw in obfuscation_keywords:
        if re.search(rf'\b{kw}\b', code, re.IGNORECASE):
            result['has_obfuscation'] = True
            break
    
    # Kiểm tra webhook
    if re.search(r'discord.*webhook|telegram.*bot|webhook', code, re.IGNORECASE):
        result['has_webhook'] = True
    
    return result

def check_url_safety_ultimate(url: str) -> Dict:
    """Kiểm tra URL an toàn"""
    result = {
        'url': url,
        'safe': False,
        'status': 'Unknown',
        'threats': [],
        'details': []
    }
    
    try:
        parsed = urllib.parse.urlparse(url)
        hostname = parsed.netloc or parsed.hostname or ''
        
        malicious_keywords = [
            'discord', 'webhook', 'hook', 'steal', 'grab', 'bot', 'c2', 
            'mining', 'coin', 'crypt', 'wallet', 'pay', 'bitcoin', 'monero',
            'ransom', 'malware', 'virus', 'trojan', 'backdoor', 'exploit',
            'phishing', 'fake', 'scam', 'hack', 'crack', 'keygen'
        ]
        
        shortening = ['bit.ly', 'tinyurl', 'goo.gl', 'is.gd', 'shorturl.at', 'cutt.ly', 'ow.ly', 'buff.ly']
        
        for kw in malicious_keywords:
            if kw in hostname.lower():
                result['threats'].append(f'⚠️ Domain chứa "{kw}" - Rất có thể độc hại')
                result['status'] = '🔴 NGUY HIỂM'
        
        for short in shortening:
            if short in hostname.lower():
                result['threats'].append('⚠️ URL bị rút gọn - Có thể ẩn link độc hại')
                result['status'] = '🟡 NGHI NGỜ'
        
        if not result['threats']:
            # Kiểm tra xem có phải domain hợp lệ không
            if '.' in hostname and len(hostname) > 3:
                result['safe'] = True
                result['status'] = '✅ AN TOÀN'
            else:
                result['status'] = '⚠️ KHÔNG XÁC ĐỊNH'
            
    except Exception as e:
        result['status'] = f'Lỗi: {str(e)[:50]}'
    
    return result

# ============ QUÉT FILE SIÊU VIP ============

def scan_file_ultimate(filepath: str) -> Dict:
    """Quét file Python SIÊU VIP - Bản Vũ Trụ 2.0"""
    result = {
        'file': filepath,
        'filename': os.path.basename(filepath),
        'size': 0,
        'hash_md5': '',
        'hash_sha256': '',
        'encoding': 'utf-8',
        'is_encrypted': False,
        'obfuscated': False,
        'obfuscation_level': 0,
        'obfuscation_methods': [],
        'score': 0,
        'risk': 'AN_TOÀN',
        'findings': [],
        'webhooks': [],
        'urls': [],
        'ips': [],
        'dangerous_imports': [],
        'detected': {
            'keylogger': False,
            'botnet': False,
            'stealer': False,
            'ransomware': False,
            'persistence': False,
            'cryptominer': False,
            'remote_access': False,
        },
        'decoded_layers': {},
        'code_analysis': {},
        'url_safety': [],
        'error': None,
    }
    
    try:
        with open(filepath, 'rb') as f:
            raw_data = f.read()
            result['size'] = len(raw_data)
            result['hash_md5'] = hashlib.md5(raw_data).hexdigest()
            result['hash_sha256'] = hashlib.sha256(raw_data).hexdigest()[:32]
            
            if len(raw_data) == 0:
                result['findings'].append('File rỗng')
                result['risk'] = '🟡 TRỐNG'
                return result
            
            # Phát hiện encoding
            encoding = detect_encoding(raw_data)
            result['encoding'] = encoding
            
            try:
                code = raw_data.decode(encoding, errors='ignore')
            except Exception:
                code = raw_data.decode('utf-8', errors='ignore')
            
            # Phân tích code
            analysis = analyze_code_deep(code)
            result['code_analysis'] = analysis
            
            # Trích xuất chuỗi
            strings = extract_strings(raw_data)
            
            # Kiểm tra chuỗi đáng ngờ
            suspicious = check_suspicious_strings(strings)
            for stype, svalue, desc in suspicious:
                if stype == 'WEBHOOK':
                    result['webhooks'].append(svalue)
                    result['findings'].append(f'🔴 {stype}: {desc[:100]}')
                    result['score'] += 50
                elif stype == 'IP_LẠ':
                    result['ips'].append(svalue)
                    result['findings'].append(f'🌐 {stype}: {desc[:100]}')
                    result['score'] += 10
                elif stype == 'URL':
                    result['urls'].append(svalue)
                    result['findings'].append(f'🔗 {stype}: {desc[:100]}')
                    result['score'] += 5
                elif stype == 'CREDENTIAL':
                    result['findings'].append(f'🔑 {stype}: {desc[:100]}')
                    result['score'] += 15
                elif stype == 'API_KEY':
                    result['findings'].append(f'🔑 {stype}: {desc[:100]}')
                    result['score'] += 15
                elif stype == 'CRYPTO_WALLET':
                    result['findings'].append(f'💰 {stype}: {desc[:100]}')
                    result['score'] += 25
                elif stype == 'STEALER':
                    result['findings'].append(f'🕵️ {stype}: {desc[:100]}')
                    result['score'] += 30
            
            # GIẢI MÃ OBFUSCATION - NHIỀU LỚP
            decoded_layers = deep_decode_all_layers(code, max_depth=5)
            if decoded_layers:
                result['obfuscated'] = True
                result['obfuscation_level'] = len(decoded_layers)
                result['decoded_layers'] = decoded_layers
                result['findings'].append(f'🔀 PHÁT HIỆN OBFUSCATION: {len(decoded_layers)} lớp mã hóa')
                result['score'] += 30
                
                # Liệt kê các phương thức obfuscation
                methods = []
                for key in decoded_layers.keys():
                    if 'base64' in key.lower():
                        methods.append('Base64')
                    elif 'zlib' in key.lower():
                        methods.append('Zlib')
                    elif 'hex' in key.lower():
                        methods.append('Hex')
                    elif 'marshal' in key.lower():
                        methods.append('Marshal')
                    elif 'pickle' in key.lower():
                        methods.append('Pickle')
                    elif 'exec' in key.lower():
                        methods.append('Exec/String')
                result['obfuscation_methods'] = list(set(methods))
            
            # Quét pattern nguy hiểm (dùng pattern đã compile sẵn)
            for category, info in COMPILED_MALICIOUS_PATTERNS.items():
                for compiled_pattern in info['compiled']:
                    if compiled_pattern.search(code):
                        result['findings'].append(f'⚠️ {category}: {info["desc"]}')
                        result['score'] += info['weight']
                        
                        if category == 'KEYLOGGER':
                            result['detected']['keylogger'] = True
                        elif category == 'BOTNET_C2':
                            result['detected']['botnet'] = True
                        elif category == 'STEALER':
                            result['detected']['stealer'] = True
                        elif category == 'RANSOMWARE':
                            result['detected']['ransomware'] = True
                        elif category == 'PERSISTENCE':
                            result['detected']['persistence'] = True
                        elif category == 'CRYPTOMINER':
                            result['detected']['cryptominer'] = True
                        elif category == 'REMOTE_ACCESS':
                            result['detected']['remote_access'] = True
                        break
            
            # Kiểm tra imports nguy hiểm
            for imp, desc in DANGEROUS_IMPORTS.items():
                if re.search(rf'(?:import|from)\s+{imp}', code, re.IGNORECASE):
                    result['dangerous_imports'].append(imp)
                    result['findings'].append(f'📦 IMPORT: {imp} - {desc}')
                    result['score'] += 8
            
            # Kiểm tra URLs
            for url in result['urls']:
                safety = check_url_safety_ultimate(url)
                result['url_safety'].append(safety)
                if not safety['safe'] and safety['threats']:
                    for threat in safety['threats']:
                        result['findings'].append(f'🔗 URL NGUY HIỂM: {threat} - {url[:50]}')
                        result['score'] += 10
            
            # Tổng hợp kết luận
            result['score'] = min(result['score'], 100)
            
            if result['score'] >= 70:
                result['risk'] = '🔴 NGUY HIỂM CAO - CÓ MÃ ĐỘC'
            elif result['score'] >= 40:
                result['risk'] = '🟡 NGHI NGỜ - CẦN KIỂM TRA'
            elif result['score'] >= 15:
                result['risk'] = '🟠 CẢNH BÁO - CÓ DẤU HIỆU ĐÁNG NGỜ'
            else:
                result['risk'] = '✅ AN TOÀN - KHÔNG PHÁT HIỆN MÃ ĐỘC'
                
    except Exception as e:
        result['error'] = str(e)
        result['findings'].append(f'❌ LỖI: {str(e)}')
    
    return result

# ============ IN KẾT QUẢ ============

def print_result_ultimate(result: Dict):
    """In kết quả chi tiết"""
    if not result:
        return
    
    print(f"\n{Colors.CYAN}{'═'*75}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}📁 {result.get('filename', 'Unknown')}{Colors.RESET}")
    print(f"{Colors.DIM}📂 {result.get('file', '')}{Colors.RESET}")
    print(f"{Colors.CYAN}{'═'*75}{Colors.RESET}")
    
    if result.get('error'):
        print(f"{Colors.RED}❌ LỖI: {result['error']}{Colors.RESET}")
        return
    
    # Thông tin cơ bản
    print(f"{Colors.DIM}📏 Size: {result['size']:,} bytes | 🔐 MD5: {result.get('hash_md5', 'N/A')[:16]}... | 📝 Encoding: {result.get('encoding', 'utf-8')}{Colors.RESET}")
    
    # Điểm và rủi ro
    score = result['score']
    risk = result['risk']
    if 'NGUY HIỂM' in risk:
        risk_color = Colors.RED
    elif 'NGHI NGỜ' in risk:
        risk_color = Colors.YELLOW
    elif 'CẢNH BÁO' in risk:
        risk_color = Colors.ORANGE
    else:
        risk_color = Colors.GREEN
    
    print(f"\n{Colors.BOLD}📊 ĐIỂM: {Colors.RESET}{Colors.YELLOW if score > 30 else Colors.GREEN}{score}/100{Colors.RESET} {risk_color}{risk}{Colors.RESET}")
    
    # Phát hiện chính
    detected = result.get('detected', {})
    detections = []
    if detected.get('keylogger'):
        detections.append(f"{Colors.RED}⌨️ KEYLOGGER{Colors.RESET}")
    if detected.get('botnet'):
        detections.append(f"{Colors.RED}🤖 BOTNET/C2{Colors.RESET}")
    if detected.get('stealer'):
        detections.append(f"{Colors.RED}🕵️ STEALER{Colors.RESET}")
    if detected.get('ransomware'):
        detections.append(f"{Colors.RED}💀 RANSOMWARE{Colors.RESET}")
    if detected.get('persistence'):
        detections.append(f"{Colors.YELLOW}🔄 PERSISTENCE{Colors.RESET}")
    if detected.get('cryptominer'):
        detections.append(f"{Colors.YELLOW}⛏️ CRYPTOMINER{Colors.RESET}")
    if detected.get('remote_access'):
        detections.append(f"{Colors.YELLOW}📡 REMOTE ACCESS{Colors.RESET}")
    
    if detections:
        print(f"\n{Colors.BOLD}{Colors.RED}🚨 PHÁT HIỆN MÃ ĐỘC:{Colors.RESET}")
        for d in detections:
            print(f"  {d}")
    
    # Obfuscation
    if result.get('obfuscated'):
        print(f"\n{Colors.YELLOW}🔀 PHÁT HIỆN OBFUSCATION:{Colors.RESET}")
        print(f"  {Colors.YELLOW}📊 Số lớp: {result.get('obfuscation_level', 0)}{Colors.RESET}")
        if result.get('obfuscation_methods'):
            print(f"  {Colors.YELLOW}🔧 Phương thức: {', '.join(result['obfuscation_methods'])}{Colors.RESET}")
    
    # Phân tích code
    analysis = result.get('code_analysis', {})
    if analysis:
        print(f"\n{Colors.CYAN}📊 PHÂN TÍCH CODE:{Colors.RESET}")
        print(f"  {Colors.DIM}📄 Tổng dòng: {analysis.get('total_lines', 0)}{Colors.RESET}")
        if analysis.get('functions'):
            print(f"  {Colors.DIM}🔧 Functions: {', '.join(analysis['functions'][:5])}{'...' if len(analysis['functions']) > 5 else ''}{Colors.RESET}")
        if analysis.get('classes'):
            print(f"  {Colors.DIM}📦 Classes: {', '.join(analysis['classes'][:5])}{'...' if len(analysis['classes']) > 5 else ''}{Colors.RESET}")
        
        flags = []
        if analysis.get('has_main'): flags.append('✅ Main')
        if analysis.get('has_try_except'): flags.append('🛡️ Try/Except')
        if analysis.get('has_while_true'): flags.append('🔄 While True')
        if analysis.get('has_network'): flags.append('🌐 Mạng')
        if analysis.get('has_file_ops'): flags.append('📁 File')
        if analysis.get('has_system_calls'): flags.append('⚙️ System')
        if analysis.get('has_exec_eval'): flags.append('⚡ Exec/Eval')
        if flags:
            print(f"  {Colors.DIM}{' | '.join(flags)}{Colors.RESET}")
    
    # Webhooks
    if result.get('webhooks'):
        print(f"\n{Colors.RED}🚨 WEBHOOKS ({len(result['webhooks'])}):{Colors.RESET}")
        for w in result['webhooks']:
            print(f"  {Colors.RED}➜ {w[:100]}{Colors.RESET}")
    
    # URLs
    if result.get('urls'):
        print(f"\n{Colors.YELLOW}🔗 URLS ({len(result['urls'])}):{Colors.RESET}")
        for url in result['urls'][:5]:
            safety = None
            for s in result.get('url_safety', []):
                if s['url'] == url:
                    safety = s
                    break
            if safety:
                icon = '✅' if safety['safe'] else '❌'
                status = safety.get('status', 'Unknown')
                print(f"  {Colors.YELLOW}{icon} {url[:60]} -> {status}{Colors.RESET}")
                if safety.get('threats'):
                    for t in safety['threats']:
                        print(f"    {Colors.RED}⚠️ {t}{Colors.RESET}")
            else:
                print(f"  {Colors.YELLOW}➜ {url[:70]}{Colors.RESET}")
        if len(result['urls']) > 5:
            print(f"  ... và {len(result['urls'])-5} URL khác")
    
    # IPs
    if result.get('ips'):
        print(f"\n{Colors.YELLOW}🌐 IP LẠ:{Colors.RESET}")
        for ip in result['ips']:
            print(f"  {Colors.YELLOW}➜ {ip[:100]}{Colors.RESET}")
    
    # Imports
    if result.get('dangerous_imports'):
        print(f"\n{Colors.PURPLE}📦 IMPORT NGUY HIỂM:{Colors.RESET}")
        for imp in list(set(result['dangerous_imports']))[:10]:
            desc = DANGEROUS_IMPORTS.get(imp, '')
            print(f"  {Colors.PURPLE}• {imp} -> {desc}{Colors.RESET}")
    
    # Mã giải mã
    if result.get('decoded_layers'):
        print(f"\n{Colors.GREEN}🔓 MÃ GIẢI MÃ ({len(result['decoded_layers'])} lớp):{Colors.RESET}")
        for i, (key, value) in enumerate(list(result['decoded_layers'].items())[:3]):
            print(f"  {Colors.GREEN}[{i+1}] {key[:30]}{Colors.RESET}")
            lines = value.split('\n')[:3]
            for line in lines:
                if line.strip():
                    print(f"    {Colors.DIM}{line[:80]}{Colors.RESET}")
            if len(value.split('\n')) > 3:
                print(f"    {Colors.DIM}... {len(value.split('\n'))-3} dòng{Colors.RESET}")
        if len(result['decoded_layers']) > 3:
            print(f"  {Colors.DIM}... và {len(result['decoded_layers'])-3} lớp khác{Colors.RESET}")
    
    # Kết luận
    print(f"\n{Colors.CYAN}{'═'*75}{Colors.RESET}")
    print(f"{Colors.BOLD}📝 KẾT LUẬN:{Colors.RESET}")
    
    if result['score'] >= 70:
        print(f"{Colors.RED}🚨 FILE CÓ MÃ ĐỘC NGUY HIỂM! KHÔNG CHẠY!{Colors.RESET}")
        if result.get('webhooks'):
            print(f"{Colors.RED}⚠️ Có webhook gửi dữ liệu ra ngoài{Colors.RESET}")
        if result.get('detected', {}).get('keylogger'):
            print(f"{Colors.RED}⚠️ Có keylogger ghi lại phím bấm{Colors.RESET}")
        if result.get('detected', {}).get('stealer'):
            print(f"{Colors.RED}⚠️ Có stealer trộm token/password{Colors.RESET}")
    elif result['score'] >= 40:
        print(f"{Colors.YELLOW}⚠️ FILE NGHI NGỜ! CẦN KIỂM TRA KỸ{Colors.RESET}")
        if result.get('obfuscated'):
            print(f"{Colors.YELLOW}⚠️ Mã bị che giấu (obfuscated) - Cần giải mã để xác định{Colors.RESET}")
    elif result['score'] >= 15:
        print(f"{Colors.ORANGE}⚠️ FILE CÓ DẤU HIỆU ĐÁNG NGỜ{Colors.RESET}")
    else:
        print(f"{Colors.GREEN}✅ FILE AN TOÀN, KHÔNG PHÁT HIỆN MÃ ĐỘC{Colors.RESET}")
    
    print(f"{Colors.CYAN}{'═'*75}{Colors.RESET}\n")

def find_file_anywhere(filename: str) -> Optional[str]:
    """Tìm file ở mọi nơi - Downloads, Desktop, Current, Subfolders"""
    # Các thư mục cần tìm
    search_dirs = [
        os.getcwd(),
        os.path.join(os.path.expanduser('~'), 'Downloads'),
        os.path.join(os.path.expanduser('~'), 'Desktop'),
        os.path.join(os.path.expanduser('~'), 'Documents'),
        os.path.join(os.path.expanduser('~'), 'Music'),
        os.path.join(os.path.expanduser('~'), 'Videos'),
        os.path.join(os.path.expanduser('~'), 'Pictures'),
        os.path.dirname(sys.argv[0]),
    ]
    
    # Các đuôi file có thể
    extensions = ['', '.py', '.pyw', '.pyc', '.pyo']
    
    for search_dir in search_dirs:
        if not os.path.exists(search_dir):
            continue
        for ext in extensions:
            full_path = os.path.join(search_dir, filename + ext)
            if os.path.exists(full_path) and os.path.isfile(full_path):
                return full_path
    
    # Tìm trong subfolders (sâu 3 cấp)
    for search_dir in search_dirs:
        if not os.path.exists(search_dir):
            continue
        try:
            for root, dirs, files in os.walk(search_dir):
                depth = root.replace(search_dir, '').count(os.sep)
                if depth > 3:
                    continue
                for f in files:
                    if f == filename or f == filename + '.py' or f == filename + '.pyw':
                        return os.path.join(root, f)
        except Exception:
            pass
    
    return None

# ============ MAIN ============

def main():
    clear_screen()
    
    
    print(f"{Colors.BOLD}{Colors.GREEN}🔍 CÔNG CỤ QUÉT MÃ ĐỘC PYTHON - BẢN VŨ TRỤ 2.0{Colors.RESET}")
    print(f"{Colors.YELLOW}📌 PHÁT HIỆN: Webhook | Botnet | Keylogger | Stealer | Ransomware{Colors.RESET}")
    print(f"{Colors.YELLOW}📌 TÍNH NĂNG: Giải mã SHENRON/ENJULY | Check URL | Phân tích chi tiết{Colors.RESET}\n")
    
    while True:
        print(f"{Colors.CYAN}{'━'*75}{Colors.RESET}")
        print(f"{Colors.BOLD}📂 NHẬP TÊN FILE PYTHON (VD: test.py hoặc shenron.py){Colors.RESET}")
        print(f"{Colors.DIM}  Tool sẽ tự tìm trong Downloads, Desktop, Documents và thư mục hiện tại{Colors.RESET}")
        print(f"{Colors.DIM}  (Nhập 'exit' để thoát){Colors.RESET}")
        target = input(f"{Colors.GREEN}➜ {Colors.RESET}").strip()
        
        if target.lower() in ['exit', 'quit', 'q']:
            print(f"{Colors.GREEN}👋 Tạm biệt!{Colors.RESET}")
            break
        
        if not target:
            print(f"{Colors.RED}❌ Vui lòng nhập tên file!{Colors.RESET}")
            continue
        
        # Tìm file ở mọi nơi
        found_path = find_file_anywhere(target)
        
        if not found_path:
            print(f"{Colors.RED}❌ Không tìm thấy file: {target}{Colors.RESET}")
            print(f"{Colors.YELLOW}💡 Hãy nhập đúng tên file (bao gồm cả .py nếu có){Colors.RESET}")
            print(f"{Colors.YELLOW}💡 Hoặc nhập đường dẫn đầy đủ: C:\\Users\\...\\file.py{Colors.RESET}")
            continue
        
        print(f"\n{Colors.GREEN}✅ Đã tìm thấy: {found_path}{Colors.RESET}\n")
        
        print(f"{Colors.CYAN}⏳ Đang quét...{Colors.RESET}\n")
        
        start_time = time.time()
        result = scan_file_ultimate(found_path)
        elapsed = time.time() - start_time
        
        print_result_ultimate(result)
        
        print(f"{Colors.DIM}⏱️ Thời gian: {elapsed:.2f}s | 📊 Phát hiện: {len(result.get('findings', []))} vấn đề{Colors.RESET}\n")
        
        if result['score'] >= 70:
            print(f"{Colors.RED}{Colors.BOLD}{Colors.BLINK}🚨🚨🚨 CẢNH BÁO: FILE CÓ MÃ ĐỘC NGUY HIỂM! 🚨🚨🚨{Colors.RESET}")
            print(f"{Colors.RED}⚠️ KHÔNG CHẠY FILE NÀY TRÊN HỆ THỐNG CỦA BẠN!{Colors.RESET}")
        
        cont = input(f"{Colors.YELLOW}🔄 Quét file khác? (y/n): {Colors.RESET}").strip().lower()
        if cont not in ['y', 'yes']:
            print(f"{Colors.GREEN}👋 Tạm biệt!{Colors.RESET}")
            break

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⏹️ Đã dừng{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        input("Nhấn Enter để thoát...")
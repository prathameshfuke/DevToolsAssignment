#!/usr/bin/env python3
import requests
import time
import hashlib
import base64
import json
import random

BASE_URL = "http://51.195.24.179:8000"

KEY = b"CandidateTestKey"
IV = b"CandidateTest_IV"
HASH_SECRET = "283939393964666866646664686466736a68646673686a6464686664683536353629"

def aes_encrypt(data):
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    plaintext = json.dumps(data).encode('utf-8')
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))
    return base64.b64encode(ciphertext).decode('utf-8')

def solve_math(c1, c2, c3):
    a = int(base64.b64decode(c1).decode())
    b = int(base64.b64decode(c2).decode())
    c = int(base64.b64decode(c3).decode())
    return ((a * b) + c) % 1000

def solve_sequence(seq):
    decoded = [int(base64.b64decode(s).decode()) for s in seq]
    return decoded[-1] + decoded[-2]

def solve_hash_chain(start, iterations):
    result = start
    for _ in range(iterations):
        result = hashlib.sha256(result.encode()).hexdigest()
    return result

def md5_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

def hash_credentials(email, password):
    email_hash = md5_hash(email)
    password_hash = md5_hash(password)
    combined = f"{email_hash}:{password_hash}:{HASH_SECRET}"
    combined_hash = md5_hash(combined)
    return email_hash, password_hash, combined_hash

def register():
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json',
        'Origin': BASE_URL,
        'Referer': f'{BASE_URL}/',
    })

    username = f"user_{int(time.time())}"
    email = f"{username}@example.com"
    password = "SecurePass123!"

    print(f"[*] Registering: {username}")

    # Step 0: Initial handshake
    print("[*] Step 0: Integrity handshake...")
    resp = session.post(f"{BASE_URL}/api/v1/integrity/handshake", json={})
    if not resp.ok:
        print(f"[-] Handshake failed: {resp.status_code} - {resp.text}")
        return
    print("    Handshake OK")

    # Step 1: Init - get challenges
    print("[*] Step 1: Getting challenges...")
    resp = session.get(f"{BASE_URL}/api/v1/init")
    if not resp.ok:
        print(f"[-] Init failed: {resp.status_code} - {resp.text}")
        return
    
    init_data = resp.json()
    request_token = init_data['request_token']
    session_id = init_data['session_id']
    math_proof = solve_math(init_data['c1'], init_data['c2'], init_data['c3'])
    seq_proof = solve_sequence(init_data['seq'])
    hash_proof = solve_hash_chain(init_data['hc_s'], init_data['hc_i'])
    
    print(f"    Math proof: {math_proof}")
    print(f"    Seq proof: {seq_proof}")
    print(f"    Hash proof: {hash_proof[:20]}...")

    # Step 2: Device check
    print("[*] Step 2: Device fingerprint verification...")
    resp = session.post(f"{BASE_URL}/api/v1/device_check", json={
        'webgl_vendor': 'Google Inc. (NVIDIA)',
        'webgl_renderer': 'ANGLE (NVIDIA, NVIDIA GeForce GTX 1080 Direct3D11 vs_5_0 ps_5_0)',
        'request_token': request_token,
        'math_proof': math_proof,
        'canvas_fingerprint': hashlib.md5(str(time.time()).encode()).hexdigest()
    })
    
    if not resp.ok:
        print(f"[-] Device check failed: {resp.text}")
        return
    
    v_token = resp.json()['v_token']
    print(f"    v_token: {v_token[:20]}...")

    # Step 3: Security verification
    print("[*] Step 3: Security verification...")
    encrypted_payload = aes_encrypt({
        'timestamp': int(time.time() * 1000),
        'user_hash': sha256_hash(username),
        'nonce': str(random.random())[2:10],
        'session': session_id
    })
    
    resp = session.post(f"{BASE_URL}/api/v1/security_verify", json={
        'payload': encrypted_payload,
        'seq_proof': seq_proof,
        'v_token': v_token
    })
    
    if not resp.ok:
        print(f"[-] Security verification failed: {resp.text}")
        return
    print("    Verification passed")

    # Step 4: Geo validation
    print("[*] Step 4: Geo validation...")
    resp = session.post(f"{BASE_URL}/api/v1/geo_validate", json={
        'country': 'IN',
        'timezone': 'Asia/Kolkata',
        'currency': 'INR',
        'hash_proof': hash_proof
    })
    
    if not resp.ok:
        print(f"[-] Geo validation failed: {resp.text}")
        return
    
    final_token = resp.json()['final_token']
    print(f"    final_token: {final_token[:20]}...")

    # Generate mouse movement data
    base_time = int(time.time() * 1000)
    mouse_data = [
        {'x': random.randint(100, 800), 'y': random.randint(100, 600), 't': base_time + i * 50}
        for i in range(20)
    ]

    # Step 5: Complete registration
    print("[*] Step 5: Completing registration...")
    email_hash, password_hash, credential_proof = hash_credentials(email, password)
    
    resp = session.post(f"{BASE_URL}/api/v1/complete_registration", json={
        'username': username,
        'email': email,
        'password': password,
        'email_hash': email_hash,
        'password_hash': password_hash,
        'credential_proof': credential_proof,
        'final_token': final_token,
        'mouse_data': mouse_data[:5]
    })
    
    if resp.ok:
        result = resp.json()
        print("\n" + "=" * 60)
        print(f"[SUCCESS] {result.get('message', 'Registration complete!')}")
        if 'flag' in result:
            print(f"[FLAG] {result['flag']}")
        print("=" * 60)
    else:
        print(f"[-] Registration failed: {resp.text}")

if __name__ == "__main__":
    register()

# usage: python3 promo.py CODE URL PRICE  -> prints JS entry for PROMOS array
import sys,os,json,base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
code,url,price=sys.argv[1].strip().upper(),sys.argv[2],int(sys.argv[3])
salt=os.urandom(16);iv=os.urandom(12)
key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=150000).derive(code.encode())
ct=AESGCM(key).encrypt(iv,json.dumps({"u":url,"p":price}).encode(),None)
b=lambda v:base64.b64encode(v).decode()
print(json.dumps({"s":b(salt),"i":b(iv),"c":b(ct)}))

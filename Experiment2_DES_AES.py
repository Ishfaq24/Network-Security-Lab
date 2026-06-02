from Crypto.Cipher import DES, AES
from Crypto.Util.Padding import pad, unpad

des_key=b"12345678"
des=DES.new(des_key,DES.MODE_ECB)
cipher=des.encrypt(pad(b"HELLO",8))
print("DES:",cipher)
print(unpad(des.decrypt(cipher),8))

aes_key=b"1234567890123456"
aes=AES.new(aes_key,AES.MODE_ECB)
cipher=aes.encrypt(pad(b"HELLO NETWORK SECURITY",16))
print("AES:",cipher)
print(unpad(aes.decrypt(cipher),16))

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

key=RSA.generate(2048)
pub=key.publickey()

cipher=PKCS1_OAEP.new(pub)
enc=cipher.encrypt(b"HELLO")

dec=PKCS1_OAEP.new(key).decrypt(enc)
print(dec.decode())

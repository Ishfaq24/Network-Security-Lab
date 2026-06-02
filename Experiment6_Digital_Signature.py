from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

key=RSA.generate(2048)
msg=b"HELLO"

h=SHA256.new(msg)
signature=pkcs1_15.new(key).sign(h)

pkcs1_15.new(key.publickey()).verify(h, signature)
print("Signature Verified")

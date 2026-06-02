import hashlib

msg="HELLO"

print("MD5:", hashlib.md5(msg.encode()).hexdigest())
print("SHA1:", hashlib.sha1(msg.encode()).hexdigest())
print("SHA256:", hashlib.sha256(msg.encode()).hexdigest())

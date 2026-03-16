#!/usr/bin/env python3
"""Bit-level I/O stream for compression algorithms."""
import sys

class BitWriter:
    def __init__(self): self.buffer=0; self.count=0; self.bytes=bytearray()
    def write_bit(self, bit):
        self.buffer=(self.buffer<<1)|bit; self.count+=1
        if self.count==8: self.bytes.append(self.buffer); self.buffer=0; self.count=0
    def write_bits(self, value, n):
        for i in range(n-1,-1,-1): self.write_bit((value>>i)&1)
    def flush(self):
        if self.count>0:
            self.buffer<<=(8-self.count)
            self.bytes.append(self.buffer)
        return bytes(self.bytes)

class BitReader:
    def __init__(self, data):
        self.data=data; self.byte_pos=0; self.bit_pos=0
    def read_bit(self):
        if self.byte_pos>=len(self.data): return 0
        bit=(self.data[self.byte_pos]>>(7-self.bit_pos))&1
        self.bit_pos+=1
        if self.bit_pos==8: self.bit_pos=0; self.byte_pos+=1
        return bit
    def read_bits(self, n):
        value=0
        for _ in range(n): value=(value<<1)|self.read_bit()
        return value

if __name__ == "__main__":
    w=BitWriter()
    values=[(42,8),(7,3),(255,8),(1,1),(0,1)]
    for val,bits in values: w.write_bits(val,bits)
    data=w.flush()
    print(f"Wrote {sum(b for _,b in values)} bits -> {len(data)} bytes: {data.hex()}")
    r=BitReader(data)
    for val,bits in values:
        read=r.read_bits(bits)
        print(f"  Read {bits} bits: {read} (expected {val}) {'✅' if read==val else '❌'}")

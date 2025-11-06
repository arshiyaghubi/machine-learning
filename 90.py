import binascii
message = "فوری حمله"
code = message.encode("utf - 32")
print("utf 32" , code)
mhex = binascii.hexlify(code)
print("mhex :", mhex)

# decode
dehex = binascii.unhexlify(mhex)
print(dehex)
decode = dehex.decode("utf-32")
print(decode)
x = decode[::-1]
print(x)
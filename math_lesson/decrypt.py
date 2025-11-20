cipher = [111, 115, 107, 111, 108, 99, 116, 102, 123, 109, 52, 116, 104, 95, 49, 115, 95, 118, 51, 114, 121, 95, 99, 48, 48, 108, 125]
flag = []

for char in cipher:
    flag.append(chr(char))

print(''.join(flag))
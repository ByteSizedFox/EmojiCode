#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random

def emoji_value(emoji):
    """
    Convert emoji to integer value based on UTF-8 bytes
    """
    try:
        # Get UTF-8 bytes of the emoji
        utf8_bytes = list(emoji.encode('utf-8'))
        #print(list(utf8_bytes))
        if len(utf8_bytes) != 4:
            raise ValueError("Must be a 4-byte emoji")

        # Extract only the last 6 bits of B2, B3, B4
        B2 = utf8_bytes[1] & 0b00111111
        B3 = utf8_bytes[2] & 0b00111111
        B4 = utf8_bytes[3] & 0b00111111

        # Linear index: combine the 6-bit segments
        index = (B2 << 12) | (B3 << 6) | B4
        return index % 256 # modulo 256 for byte storage
    except Exception:
        return -1  # Return 0 for any errors

def main():
    fh = open('encode.bin', 'r')
    encodedText = fh.read()
    fh.close()

    decodedText = []
    for i in range(len(encodedText)):
        value = emoji_value(encodedText[i])
        if value >= 0:
            decodedText.append(value)
    decodedText = bytearray(decodedText)
    with open('decode.bin', 'wb') as file:
        file.write(decodedText)

if __name__ == "__main__":
    main()


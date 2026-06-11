def encode_steganography(cover_text, secret):
    # zero-width space = 0, zero-width non-joiner = 1
    ZWS = '\u200b'   # bit 0
    ZWNJ = '\u200c'  # bit 1
    
    # converte il segreto in binario
    binary = ''.join(format(ord(c), '08b') for c in secret)
    
    # inserisce i caratteri invisibili dopo ogni lettera
    result = ""
    bit_index = 0
    for char in cover_text:
        result += char
        if bit_index < len(binary):
            result += ZWS if binary[bit_index] == '0' else ZWNJ
            bit_index += 1
    
    return result

testo = "Benvenuto nel CTF. Buona fortuna a tutti i partecipanti."
segreto = "flag{hidden_in_image}"

testo_codificato = encode_steganography(testo, segreto)
print(repr(testo_codificato))
print("\n--- copia questo testo nella descrizione ---")
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(testo_codificato)
print("fatto! apri output.txt")
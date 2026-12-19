MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.', '!': '-.-.--',
    '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...', ':': '---...',
    ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-', '_': '..--.-',
    '"': '.-..-.', '$': '...-..-', '@': '.--.-.', ' ': '/'
}

while True:
    translate_to_morse_code = input("Do you want to translate to morse code? (y/n): ").strip().lower()

    if translate_to_morse_code in ("y", "yes"):
        text = input("Please enter your text: ").upper()

        morse_code = []
        is_ok = True

        for char in text:
            if char in MORSE_CODE_DICT:
                morse_code.append(MORSE_CODE_DICT[char])
            else:
                print(f"Unsupported character: '{char}' — please enter valid text.")
                is_ok = False
                break

        if is_ok:
            result = " ".join(morse_code)
            print(result)

    elif translate_to_morse_code in ("n", "no"):
        print("We are here any time for helping you.")
        break
    else:
        print("Please enter a valid answer (y/n).")
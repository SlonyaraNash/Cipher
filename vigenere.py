alphabet = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

def vigenere(text, key, encrypt = True):
    text = text.lower()
    key = key.lower()

    key_shifts = []
    for i in key:
        if i in alphabet:
            key_shifts.append(alphabet.index(i))

    result = []
    j = 0
    for i in text:
        if i in alphabet:
            ci = alphabet.index(i)
            shift = key_shifts[j % len(key_shifts)]
            if not encrypt:
                result.append(alphabet[(ci - shift) % len(alphabet)])
            else:
                result.append(alphabet[(ci + shift) % len(alphabet)])
            j += 1
        else:
            result.append(i)

    return ''.join(result)


print(vigenere(text='Привет мир, как ваши дела?', key='ключ', encrypt=True))
print(vigenere(text='Привет мир, как ваши дела?', key='ключ', encrypt=False))

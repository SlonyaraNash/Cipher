class CipherMaster:
    alphabet = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

    def process_text(self, text, shift, is_encrypt):
        new_text = text.lower()
        result = []
        if is_encrypt == True:
            for i in new_text:
                if i in self.alphabet:
                    old_i = self.alphabet.index(i)
                    new_i = (old_i + shift) % len(self.alphabet)
                    result.append(self.alphabet[new_i])
                else:
                    result.append(i)

            return ''.join(result)
        else:
            for i in new_text:
                if i in self.alphabet:
                    old_i = self.alphabet.index(i)
                    new_i = (old_i - shift) % len(self.alphabet)
                    result.append(self.alphabet[new_i])
                else:
                    result.append(i)

            return ''.join(result)


# Проверка:
cipher_master = CipherMaster()
print(cipher_master.process_text(
    text='Привет мир, как ваши дела?',
    shift=3,
    is_encrypt=True
))
print(cipher_master.process_text(
    text='Пзрв ксецх Зёсу, в фхцжзрх 4 нцуфг',
    shift=3,
    is_encrypt=False
))

#дан список :{....}
#добавить каждому ключу число ранное длине этого ключа
words = {'test': 'test_value', 'europe': 'eur', 'dollar': 'usd', 'ruble': 'rub'}

keyses = list(words.keys())
i = 0

while i < len(keyses):
    key = keyses[i]
    key_len = len(key)
    words[f'{key}{key_len}'] = words[key]
    del words[key]
    i += 1

print(words)
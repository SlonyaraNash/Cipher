import rsa

(bob_pub, bob_priv) = rsa.newkeys(1024)
print('публичный ключ боба: ', bob_pub)
print('приватный ключ боба: ', bob_priv)

message = 'Привет Боб! Мы сегодня идем гулять?'.encode('utf8')

crypto = rsa.encrypt(message, bob_pub)
print('сообщение от алисы к бобу: ', crypto)

message = rsa.decrypt(crypto, bob_priv)
print(message.decode('utf8'))
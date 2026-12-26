import secrets
import string

tamanho = 16
caracteres = string.ascii_letters + string.digits + string.punctuation
senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))

print("A tua nova palavra-passe segura é:")
print(senha)


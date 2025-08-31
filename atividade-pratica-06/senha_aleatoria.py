import random
import string

# Solicita a quantidade de caracteres
tamanho = int(input("Digite o tamanho da senha: "))

# Conjunto de caracteres (letras, números e especiais)
caracteres = string.ascii_letters + string.digits + string.punctuation

# Gera a senha aleatória
senha = ''.join(random.choice(caracteres) for _ in range(tamanho))

print(f"Senha gerada: {senha}")

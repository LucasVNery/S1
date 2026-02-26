from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
chave_privada = rsa.generate_private_key(public_exponent=65537, key_size=4096)
chave_publica = chave_privada.public_key()

mensagem = b"Mensagem secreta via RSA"

texto_cifrado = chave_publica.encrypt(
    mensagem,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None  
    )
)

texto_original = chave_privada.decrypt(
    texto_cifrado,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print(f"Chave Privada: {chave_privada}")
print(f"Chave Pública: {chave_publica}")
# print(f"Criptografada: {texto_cifrado}")
print(f"Original: {texto_original.decode()}")
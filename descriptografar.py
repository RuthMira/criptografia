#!/usr/bin/env python3
"""
descriptografar.py

Descriptografa a mensagem cifrada usando a chave privada RSA.
"""

from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes

def descriptografar_mensagem(private_key_path: str = "chave_privada.pem", arquivo_mensagem: str = "mensagem_cifrada.txt"):
    with open(private_key_path, "rb") as f:
        chave_privada = serialization.load_pem_private_key(f.read(), password=None)

    with open(arquivo_mensagem, "rb") as f:
        mensagem_cifrada = f.read()

    mensagem = chave_privada.decrypt(
        mensagem_cifrada,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print("🔓 Mensagem descriptografada com sucesso!")
    print("   Conteúdo original:", mensagem.decode("utf-8"))

if __name__ == "__main__":
    descriptografar_mensagem()

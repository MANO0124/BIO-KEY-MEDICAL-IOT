from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os


def derive_aes_key(session_key_hex):
    """
    Convert session key (hex string) to 32-byte AES key.
    Ensures proper AES-256 length.
    """
    key_bytes = bytes.fromhex(session_key_hex)

    if len(key_bytes) < 32:
        raise ValueError("Session key must be 64 hex characters (32 bytes)")

    return key_bytes[:32]


def encrypt_data(key_bytes, plaintext):
    """
    Encrypt plaintext using AES-256-CBC.
    Returns IV and ciphertext.
    """

    iv = os.urandom(16)

    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext.encode()) + padder.finalize()

    cipher = Cipher(
        algorithms.AES(key_bytes),
        modes.CBC(iv),
        backend=default_backend()
    )

    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    return iv, ciphertext


def decrypt_data(key_bytes, iv, ciphertext):
    """
    Decrypt AES-256-CBC encrypted data.
    """

    cipher = Cipher(
        algorithms.AES(key_bytes),
        modes.CBC(iv),
        backend=default_backend()
    )

    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(128).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()

    return plaintext.decode()

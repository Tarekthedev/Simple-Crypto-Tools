import base64

def xor_crypt(data:bytes, key:str):
    """Encrypts the plaintext using XOR encryption with the provided key."""
    if not key:
        raise ValueError("Key cannot be empty")
    
    b_key = key.encode("utf-8")
    x=[]
    for i, b_text_letter in enumerate(data):
        x.append(b_text_letter ^ b_key[i % len(b_key)]) # ^ = XOR, and the key is repeated if it's shorter than the plaintext by the modulo operator (%).
    return bytes(x)  # Return the result as a base64 encoded string for safe transmission/storage.

def xor_encrypt(text:str, key:str):
    return base64.b64encode(xor_crypt(text.encode("utf-8"), key)).decode("utf-8")  #makes it to base64 string for the user to read it, and decodes it to utf-8 so it can be printed out.

def xor_decrypt(text:str, key:str):
    return xor_crypt(base64.b64decode(text), key).decode("utf-8")



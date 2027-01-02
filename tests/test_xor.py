import src.xor as xor

def test_xor():
    assert xor.xor_encrypt("Hello","key") == 'IwAVBwo='
    assert xor.xor_decrypt(xor.xor_encrypt("Hello, how are you?","key"),"key") == "Hello, how are you?"

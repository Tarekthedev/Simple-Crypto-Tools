import src.caesar as caesar

def test_caesar():
    assert caesar.codiere("abc", "d") == "def"
    assert caesar.decodiere("def", "d") == "abc"
    assert caesar.auto_decoder("Mabl bl tg xqtfiex mxqm yhk mxlmbgz max tnmh-wxvhwxk.", "en") == "This is an example text for testing the auto-decoder."
    assert caesar.auto_decoder("Zwo eop aej Xaeoleahpatp bün zwo Paopaj zao Wqpk-Zaykzano.", "de") == "Das ist ein Beispieltext für das Testen des Auto-Decoders."
    print("All tests passed!")

test_caesar()   
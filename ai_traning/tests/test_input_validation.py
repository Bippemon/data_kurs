import app.input_validation as iv

def test_validate_email():
    assert iv.validate_email("simon@mail.com") == True
    assert iv.validate_email("simon") == False
    

def test_validate_username():
    assert iv.validate_username("simon") == True
    assert iv.validate_username("no") == False
    assert iv.validate_username("simonsimonsimo") == False
    assert iv.validate_username("simon.a1") == False
    assert iv.validate_username("51m0n") == True

def test_validate_password():
    assert iv.validate_password("Jonas21!") == True
    assert iv.validate_password("jen") == False
    assert iv.validate_password("simon10832") == False 
    assert iv.validate_password("Benkeboi890..,") == True
    assert iv.validate_password("ko98Apc==") == True
    
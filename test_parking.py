from parking import parking_fee, is_valid_code 



def test_free_hous_1_151():
    assert parking_fee(4) == 2

def test_free_hous_2_151():
    assert parking_fee(2) == 0

def test_free_hous_3_151():
    assert parking_fee(3) == 1

def test_free_hous_4_151():
    assert parking_fee(6) == 4

def test_free_hous_5_151():
    assert parking_fee(7) == 5

def test_free_hous_6_151():
    assert parking_fee(8) == 5

def test_free_hous_7_151():
    assert parking_fee(0) == 0



def test_is_valid_code():
    assert is_valid_code("jashjdoa") == False
    assert is_valid_code("ddljaijwe") == False
    assert is_valid_code("ddljaijwe1234") == True
    assert is_valid_code("ddljaijwe12345") == False
    assert is_valid_code("ddljaijw  e12345") == False
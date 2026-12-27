from parking import member_discount

def test_discount_1_151():
    assert member_discount(5) == 0

def test_discount_2_151():
    assert member_discount(6) == 10
    
def test_discount_3_151():
    assert member_discount(0) == 0
    

def test_discount_4_151():
    assert member_discount(7) == 10
    

def test_discount_5_151():
    assert member_discount(3) == 0
    
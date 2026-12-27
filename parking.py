FREE_HOURS = 2
RATE = 1
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_fee(hours):
    """
    check parking hours and caculate parking fee 151
    input :
        int hours 
    output :
        int fee
    """
    if hours <= FREE_HOURS :
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee


def is_valid_code(code):
    """
    cheke code and authorize code
    input:
        string code
    output:
        True or False
    """
    if len(code) < MAX_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if " " in code:
        return False
    return True



def member_discount(count):
    """
    check the members and set discount
    input:
        int count of members
    output: 
        number of discount (0 or 10 percent) 
    """
    if count >= 6: 
        return 10
    return 0

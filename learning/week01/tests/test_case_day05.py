from learning.week01.case_learning import multiply, check_status

def test_multiply():
    assert multiply(3,4) == 12

def test_check_status():
    assert check_status("已结案") == True

def test_check_status2():
    assert check_status("111") == False

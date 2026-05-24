import Lab2.Testing_Bmi as bmi

def test_bmi_normal_weight():
    assert(bmi.calculate_bmi(1.7,60)==0)

def test_bmi_over_weight():
    assert(bmi.calculate_bmi(1.7,80)==1)

def test_bmi_under_weight():
    assert(bmi.calculate_bmi(1.5,40)==-1)
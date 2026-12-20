
from my_functions import weight_difference, average 

def test_average_of_one():
    assert average([5]) == 5

def test_weight_difference_normal():
    assert weight_difference(2000, 1500) == 500

def test_weight_difference_negative():
    assert weight_difference(1500, 2000) == -500

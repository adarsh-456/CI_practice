import pytest

# functions to test squre

def square(n):
    return n**2

# functions to test cube
def cube(n):
    return n**3

# fucntion to test fifth power
def fifth_power(n):
    return n**5


# Testing the square function
assert square(2) == 4, "Test failed :square(2) should be 4"
assert square(3) == 9, " Test failed : square(3)  should be 9"

# Testing the cube function
assert cube(2) ==  8, "Test failed : cube(2) should be 8"
assert cube(3) == 27, "Test failed : cube(3) should be 27"

# Testing the fifth power fuction 
assert fifth_power(2) == 32, "Test failed : fifth_power(2) should be 32"
assert fifth_power(3) == 243, "Test failed : fifth_power(3) should be 243"

# Test for the invalid  input 
def test_invalid_input():
    with pytest.raises(TypeError):
        square("string")
#Stephanie Heimbrecht, 7-19-25
#Lab 9 - unit tests to test the "myMath" functions

from myMath import add

def test_add():
    assert add(1,2)==3
    assert add(-1,-1)==-2
    assert add(0,0)==0

from myMath import subtract

def test_sub():
    assert subtract(1,2)==-1
    assert subtract(-1,-1)==0
    assert subtract(0,0)==0
from myMath import multiply
def test_mult():
    assert multiply(1,2)==2
    assert multiply(-1,-1)==1
    assert multiply(0,0)==0
    
from myMath import divide

def test_div():
    assert divide(6,2)==3
    assert divide(-1,-1)==1
    assert divide(0,1)==0
    
from myMath import power

def test_pow():
    assert power(1,2)==1
    assert power(2,2)==4
    assert power(0,0)==1
    
from myMath import factorial

def test_fact():
    assert factorial(1)==1
    assert factorial(6)==(6*5*4*3*2*1)
    assert factorial(0)==1

from myMath import is_prime

def test_prim():
    assert is_prime(3)==True
    assert is_prime(4)==False
    assert is_prime(9)==False

from myMath import sum_of_digits

def test_sumdig():
    assert sum_of_digits(12)==3
    assert sum_of_digits(2)==2
    assert sum_of_digits(0)==0

from myMath import gcd

def test_gcd():
    assert gcd(1,2)==1
    assert gcd(6,8)==2
    assert gcd(6,9)==3

from myMath import fib

def test_fib():
    assert fib(1)==1
    assert fib(0)==0
    assert fib(6)==8

from myMath import lcm

def test_lcm():
    assert lcm(1,2)==2
    assert lcm(2,6)==12
    assert lcm(18,3)==18

from myMath import square_root

def test_sqrt():
    assert square_root(9)==3
    assert square_root(4)==2
    assert square_root(36)==6

from myMath import abs_diff

def test_abs():
    assert abs_diff(1,2)==1
    assert abs_diff(-1,-2)==1
    assert abs_diff(0,0)==0

from myMath import log

def test_log():
    assert log(100)==2
    assert log(1)==0
    assert log(10)==1

from myMath import mod

def test_mod():
    assert mod(1,2)==1
    assert mod(6,3)==0
    assert mod(9,4)==1

from myMath import mean

def test_mean():
    assert mean([2,2])== 2
    assert mean([3,2,1])==2
    assert mean([2,4])==3

from myMath import median

def test_median():
    assert median([0,2,2])== 2
    assert median([3,2,1])==2
    assert median([2,4,0])==2

from myMath import mode

def test_mode():
    assert mode([2,2])== 2
    assert mode([3,2,1,3])==3
    assert mode([2,4,4])==4

from myMath import celsius_to_fahrenheit

def test_cel():
    assert celsius_to_fahrenheit(0)== 32
    assert celsius_to_fahrenheit(66)== 150
    assert celsius_to_fahrenheit(45)==113

from myMath import fahrenheit_to_celsius

def test_faren():
    assert fahrenheit_to_celsius(32)== 0
    assert fahrenheit_to_celsius(150)== 66
    assert fahrenheit_to_celsius(113)==45

from myMath import inverse

def test_inverse():
    assert inverse(2)== 0.5
    assert inverse(4)== 0.25
    assert inverse(10)==0.1

from myMath import triangular_number

def test_trian():
    assert triangular_number(1)==1
    assert triangular_number(2)== 3
    assert triangular_number(3)==6
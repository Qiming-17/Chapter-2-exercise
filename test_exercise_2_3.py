from math_utils.primes import isprime
def test_isprime():
    assert isprime(2)
    assert isprime(3)
    assert not isprime(4)
    assert isprime(13)
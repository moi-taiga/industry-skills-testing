def factorial(n):
    """
    Calculate the factorial of a given number.

    :param int n: The factorial to calculate
    :return: The resultant factorial
    """
    # ensure n is an integer    
    if not isinstance(n, int):
        raise TypeError("Factorial is only defined for integers.")
    # ensure n is a positive integer
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    factorial = 1
    for i in range(1, n + 1):
        factorial = factorial * i
    return factorial

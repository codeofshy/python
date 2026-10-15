class NegativeNumberError(Exception):
    pass

try:
    n = int(input("Enter a number to divide with 9 :"))
    if n<0:
        raise NegativeNumberError
    result = 9/n

    print(result)
except ValueError:
    print("Enter a valid number.")
except NegativeNumberError:
    print('You have entered a -ve number', n)
except Exception as e:
    print("Error !", e)
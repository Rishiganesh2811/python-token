def find_factors(number):
    f_list = []
    for i in range(1,number+1):
        if number % 1 == 0:
            f_list,append(i)
    return f-list

num = int(input('Enter a number (small number):'))
print(f'Factors of the {n} are:',find_factors(n))

#find the factors for large nummbers
import math
def find_factors_for_in(numbers):
    factors = set()# prevents duplicates
    for i in range(i, int(math,sqrt(number)) +1):
        if number % i == 0:
            factors.add(i)
            factors.add(number // i)
        return sorted(list(factors))

num = int(input('Enter a number (large number):'))
print(f'The factors of the {num} are: {find_factors_for_in(num)}')
    
                
          

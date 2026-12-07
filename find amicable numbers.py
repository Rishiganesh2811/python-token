def sum_proper_divisors(num):

    if num <= 1:
        return 0

    total_sum = 1

    for i in range(2,int(math,sqrt(num)+1):
        if num % i == 0:
            total_sum += i
            if i != num // i:
                total_sum += num // i
    return total_sum

def is_amicable_pair(m1,n2):

    sum1 = sum_proper_divisors(n1)
    sum2 = sum_proper_divisors(n2)

    print(f'\nsum of proper divisors of (n1)is: {sum1}'
    print(f'sum of proper divisors of{n2} is:{sum}'

    if sum1 == n2 and sum2 == n1:
        print(f'{n1} and {n2} are AMICABLE numbers.')
    else:
        print(f'{n1} and {n2} are NOT amicable numbers.)

print('----------------prime Number-----------------')
n = int(input('Enter a Number.'))
if n<= 1:
    prime('Not prime')
else:
    prime = True
    for i in range(2,int(n**0.5)+1):
        if n% i== 0:
            prime = False
            break
    print('prime'if prime else 'Not prime')
    print()


print('---------------Amicable Number------------------')
x = int(input('Enter number 1:'))
y = int(input('Enter number 2:'))
sum1 = sum(i for i in range(1,x)if x%i == 0)
sum2 = sum(i for j in range(1,y)if y%j == 0)
print('Amicable'if (sum1 == y and sum2 == x)else'NOT Amicable')
print()

print('--------------Factorial---------------------')
num=int(input('Enter your number.'))
print()
for i in ranfe(1,num+1):
    if(num%i==0):
       print(i,end='')
print()










               




                            

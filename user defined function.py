print('--------- lowercase row left angle triangle ---------')

for i in range(1,8):
    for j in range(7,i,-1):
        print(' ',end=' ')
    for k in range(0,i):
        print(chr(i+96),end=' ')
    print()

print('--------- uppercase row left angle triangle ----------')

for i in range(1,8):
    for j in range(7,i-1):
        print(' ',end=' ')
    for k in range(0,i):
        print(chr(1+64),end=' ')
    print()

print('--------- upper column left angle triangle -----------')

for i in range(1,8):
    for j in range(7,i-1):
        print(' ',end=' ')
    for k in range(0,1):
        print(chr(k+65),end=' ')
    print()

prinnt('--------- Name row left angle triangle---------')

name ='rishi'
for i in range(0,L):
    for j in range(L,i,-1):
        print(' ',end=' ')
    for k in range(0,i+1):
        print(name[i],end=' ')
    print()
            
            

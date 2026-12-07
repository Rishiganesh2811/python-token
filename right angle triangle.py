Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> name='rishi'
>>> for i in range(0,len(name)):
...     for j in range(0,i+1):
...         print(name[i],end=' ')
...     print()
... 
...     
r 
i i 
s s s 
h h h h 
i i i i i 
>>> 
>>> for i in range(len(name),0,-1):
...     for j in range(0,i):
...         print(name[i-1],end=' ')
...     print()
... 
...     
i i i i i 
h h h h 
s s s 
i i 
r 

for i in range(1,6):
    for j in range(5,i,-1):
        print(' ',end=' ')
    for k in range(0,i):
        print('*',end=' ')
    print()

    
        * 
      * * 
    * * * 
  * * * * 
* * * * * 
for i in range(1,6):
    for j in range(5,i,-1):
        print(' ',end=' ')
    for k in range(0,i):
        print(i,end=' ')
    print()

    
        1 
      2 2 
    3 3 3 
  4 4 4 4 
5 5 5 5 5 

for i in range(1,6):
    for j in range(5,i,-1):
        print(' ',end=' '):
            
SyntaxError: invalid syntax
for i in range(1,6):
    for j in range(5,i,-1):
        print(' ',end=' ')
    for k in range(0,i):
        print('*',end=' ')
    print()

    
        * 
      * * 
    * * * 
  * * * * 
* * * * * 

for i in range(1,6):
    for j in range(5,i,-1):
        print(' ',end='')
    for k in range(0,i):
        print(i,end=' ')
    print()

    
    1 
   2 2 
  3 3 3 
 4 4 4 4 
5 5 5 5 5 

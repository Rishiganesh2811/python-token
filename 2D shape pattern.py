print('Available choices of 2D shapes')
print('----------------------------')
print('1.Heart shape pattern')
print('2.Square shape pattern')
print('3.Recctangle Shape patter')
print('4.Triangle shape pattern')
print('5.Exit')

while True:
    choice = int(input('Enter your choice:'))
    print()
    if choices == 1:
        Heart()
    elif choise == 2:
        square()
    elif choice == 3:
        rectangle()
    elif choice == 4:
        triangle()
    elif choice == 5:
        exit()
    else:
        print('Invalid choice')
        brreak
                 

Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# python tokens
# --------------

# it means python LANGUAGE COMPONENTS

# identifiers
# literals
# operators
# keywords
# comments
# quotations

# IDENTIFIERS
# -----------

# identifier means VARIABLES / VALUE CONTAINERS
# identifier in python are like functions / class / modules...

# rules
# ------

# identifiers cannot be a keyword, built in function
# identifiers cannot start with numbers
# identifiers can start with alphabets, _

name = 'rk'

age = 41

city = 'dindigul'

# literals
# --------

# checking the exact datatype of a value stored in an identifier

type(name)
<class 'str'>
type(age)
<class 'int'>
type(city)
<class 'str'>
type(34.323)
<class 'float'>
name
'rk'

# identifiers
# ------------ types
# -------------------

# private identifiers
# strong private identifiers
# magical method identifiers(starts and ends with __)

_name = 'rajesh'

__name = 'vinirk'

a = 50
b = 30

a+b
80

sum((a,b))
80

a--b
80
def add():
    return a+b

add()
80
ad = lambda a,b:a+b
ad(a,b)
80
a.__add__(b)
80


# operators
# ---------

# arithmetic operators (+ - * / % //)
# logical operators(and or not)
# relational operator(> >= < <= == !=)
# assignment operator(= += -= *= /= %= //=)
# membership operator(in not in)
# identity operators(is is not)


# identity operators(is, is not)
# ------------------------------

a = 300

b = 20

a
300

b
20

a is 300
False
a == 300
True

a = 30
a is 30
True

a is 30
True

a is 4000
False
a is not 4000
True

# membership operators (in, not in)

# app: contact book / dialpad launcher / searching a place in gmaps

'r' in 'rajesh'
True

'r' in 'alvina'
False

'r' not in 'vini'
True

'r' not in 'alvirk'
False

# arithemtic operators(+ - * / % //)
# ----------------------------------

20 + 40
60
30 - 20
10

30 * 5
150

300 / 10
30.0

35/4
8.75
35//4
8
35%4
3


divmod(35,4)
(8, 3)

# logical operators(and or not)

a
30

b
20


a==30 and b==20
True
# 30==30 and 20==20

a==2 and b==20
False

a==2 or b==20
True


a
30

a is 20
False

a is not 30
False

a != 30
False

# relational operators


rk = 41
santhosh = 25


rk > santhosh
True
41 > 25
True

20 > 30
False
20 > 20
False
20 >= 20
True
20 < 20
False
20 <= 20
True

# > >= < <= == !=

# assignment operators (= += -= *= /= %= //=)
# -------------------------------------------

# unlike other operators, assignment operators keep on UPDATING the original value all time

a=10

a
10

a=20
a
20


a
20
a
20
a
20
>>> a+=30  # a = a + 30
>>> a
50
>>> a-=10 # a = a - 10
>>> 
>>> a
40
>>> 
>>> a*=5  # a = a * 5
>>> 
>>> a
200
>>> 
>>> a/=4  # a = a / 4
>>> 
>>> a
50.0
>>> a = int(a)
>>> 
>>> a
50
>>> a//=10  # a = a // 10
>>> 
>>> a
5

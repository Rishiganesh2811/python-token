# 6.Case-Insentive string Replacement
print('Case-Insentive string Replacement')S
text = input("Enter original string:")
target = input("Enter word to replace:")
replacement = input("Enter replacement word:")
result = ""
i = 0
n = len(text)
m = len(target)
while i < n:
    if text[i : i + m].lower() == target.lower():
        result += replacement
        i += m
    else:
        result += text[i]
        i += 1
print("Result string:",result)
# 9.Remove Everything Except Alphanumeric Characters
print('Remove Everything Except Alphanumeric Characters')
text = input("Enter s strinf:")
result = ""
for char in text:
    if char.isalnum():
        result += char
print("Result string:",result)

#10.Remove All the while Spaces from a String
print('Remove All white Spaces from a String')
text = input("Enter the string:")
result =[]
inside = False
current = ""
quote_char = ""
for char in text:
    if char in ['"','"']:
        if not inside:
            inside = True
            quote_char = char
        elif char == quote_char:
            inside = False
            result.append(current)
            current = ""




        
            
            










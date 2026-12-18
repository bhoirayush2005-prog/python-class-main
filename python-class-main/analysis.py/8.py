text = """
my name is rahul.
my email is rahul@gmail.com.
contact me at 987654321.
my alternate  number is 123456789.
"""


text ="call me at 987654321 or 123456789"
numbers=[]

for word in text.split():
    if word.isdigit():
        numbers.append(word)
print(numbers)

import re
text = "my contact number is 987654321"
result = re.findall(r'\d+',text)
print(result)

#Basic matchinng charesters
import re
text = "python is powerful"

print(re.findall("python",text))
print(re.findall("power",text))


#understanding repetation operations
text = "a aa aaa aaaa b ab abb"

print(re.findall(r'a*',text))
print(re.findall(r'a+',text))
print(re.findall(r'a?',text))


#charecter classes 
text = "pyThon123 Java 456 C++"

print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]+',text))


# grouping example

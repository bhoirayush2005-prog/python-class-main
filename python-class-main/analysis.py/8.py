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
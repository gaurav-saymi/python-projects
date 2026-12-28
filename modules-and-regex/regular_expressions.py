import re

##### IMPORTANT REGEX pattern matching sequences

# \d matches any decimal digit, including 0 to 9.

# \w matches any word character: letters, digits, and the underscore (_).

# \s matches any whitespace character, such as a space, a tab, or a new line.

# \D, \W, and \S match the opposite of their lowercase versions. For example, \D matches any character that is not a digit.


sentence = "The cat sat on the mat."

print(re.search('cat', sentence))

result = re.search('cat', sentence)

print(result.group())

print(result.span())



print(re.search(r'\D+', sentence))

newvar = "Name123"
print(re.search('\d', newvar))

print(re.search('\d+', newvar))

print(re.search('\d*', newvar))

print(re.search('w*', newvar))

print(re.search(r'w*', newvar))

print(re.search(r'a*', newvar))

print(re.search(r'New*', newvar))

print(re.search(r'Name', newvar))

print(re.search(r'Name*', newvar))

newvar2 = "Naaaameee111222"


# print(re.search('Na*'), newvar2)
# Traceback (most recent call last):
#   File "<python-input-48>", line 1, in <module>
#     print(re.search('Na*'), newvar2)
#           ~~~~~~~~~^^^^^^^
# TypeError: search() missing 1 required positional argument: 'string'

#  print(re.search('Na'), newvar2)
# Traceback (most recent call last):
#   File "<python-input-50>", line 1, in <module>
#     print(re.search('Na'), newvar2)
#           ~~~~~~~~~^^^^^^
# TypeError: search() missing 1 required positional argument: 'string'


#  print(re.search("Na*"), newvar2)
# Traceback (most recent call last):
#   File "<python-input-53>", line 1, in <module>
#     print(re.search("Na*"), newvar2)
#           ~~~~~~~~~^^^^^^^
# TypeError: search() missing 1 required positional argument: 'string'



#  print(re.search("Na*"), newvar2)
# Traceback (most recent call last):
#   File "<python-input-59>", line 1, in <module>
#     print(re.search("Na*"), newvar2)
#           ~~~~~~~~~^^^^^^^
# TypeError: search() missing 1 required positional argument: 'string'
#  print(re.search(r'Name*', newvar))
# <re.Match object; span=(0, 4), match='Name'>


print(re.search(r'Na*', newvar2))
# <re.Match object; span=(0, 5), match='Naaaa'>



newvar2 = "Naaaameee111222"

print(re.search(r'Na*', newvar2))
# <re.Match object; span=(0, 5), match='Naaaa'>



paint = "My favorite color"

print(re.search(r'a?',paint))
# <re.Match object; span=(0, 0), match=''>


print(re.search(r'fa?',paint))
# <re.Match object; span=(3, 5), match='fa'>


number = "42 333 1995"

print(re.search(r'\d{2}\d{3}', number))
# None

print(re.search(r'\d{2}''\d{3}', number))
# <python-input-89>:1: SyntaxWarning: invalid escape sequence '\d'
# None

print(re.search(r'\d{2}', number))
# <re.Match object; span=(0, 2), match='42'>

print(re.search(r'\d{3}', number))
# <re.Match object; span=(3, 6), match='333'>


print(re.search(r'\d{4}', number))
# <re.Match object; span=(7, 11), match='1995'>


# print(re.search(r'\d{2}','\d{3}', number)) --> gives an error cause we are using search instead of findall and not using the {n,m} sequence.
# <python-input-105>:1: SyntaxWarning: invalid escape sequence '\d'
# <unknown>:2: SyntaxWarning: invalid escape sequence '\d'
# <unknown>:1: SyntaxWarning: invalid escape sequence '\d'
# Traceback (most recent call last):
#   File "<python-input-105>", line 1, in <module>
#     print(re.search(r'\d{2}','\d{3}', number))
#           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
#   File "C:\Users\gaura\AppData\Local\Programs\Python\Python313\Lib\re\__init__.py", line 177, in search
#     return _compile(pattern, flags).search(string)
#            ~~~~~~~~^^^^^^^^^^^^^^^^
#   File "C:\Users\gaura\AppData\Local\Programs\Python\Python313\Lib\re\__init__.py", line 350, in _compile
#     p = _compiler.compile(pattern, flags)
#   File "C:\Users\gaura\AppData\Local\Programs\Python\Python313\Lib\re\_compiler.py", line 748, in compile
#     p = _parser.parse(p, flags)
#   File "C:\Users\gaura\AppData\Local\Programs\Python\Python313\Lib\re\_parser.py", line 980, in parse
#     p = _parse_sub(source, state, flags & SRE_FLAG_VERBOSE, 0)
#                                   ~~~~~~^~~~~~~~~~~~~~~~~~
# TypeError: unsupported operand type(s) for &: 'str' and 'int'

#To find all matches using regular expression for numbers use the following.
print(re.findall(r'\d{2,5}', number))
# ['42', '333', '1995']

#### Additional functions in Python regex
times = "The time is 10:30pm"

# fullmatch only gives result if the entire string matches the format we are looking for.
print(re.fullmatch(r'\d+:\d+', times))
# None

# fullmatch won't work if we just add a space after the number or the format we want
times = "The time is 10:30 pm"
print(re.fullmatch(r'\d+:\d+', times))
# None

# To find all matches we can use the findall function of regex
print(re.findall(r'\d+:\d+', times))
['10:30']
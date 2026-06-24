text = "   hello python world 123   "
# strip
text = text.strip()
print("strip:", text)
# upper
print("upper:", text.upper())
# lower
print("lower:", text.lower())
# title
print("title:", text.title())
# capitalize
print("capitalize:", text.capitalize())
# split
words = text.split()
print("split:", words)
# join
print("join:", "-".join(words))
# replace
print("replace:", text.replace("python","java"))
# startswith
print("starts with hello:", text.startswith("hello"))
# endswith
print("ends with 123:", text.endswith("123"))
# find
print("find python:", text.find("python"))
# rfind
print("rfind hello:", text.rfind("hello"))
# count
print("count o:", text.count("o"))
# isdigit
num = "12345"
print("isdigit:", num.isdigit())
# isalpha
name = "python"
print("isalpha:", name.isalpha())
# isalnum
user = "user123"
print("isalnum:", user.isalnum())
# isspace
space = "   "
print("isspace:", space.isspace())
# lstrip
x = "   hello"
print("lstrip:", x.lstrip())
# rstrip
y = "hello   "
print("rstrip:", y.rstrip())
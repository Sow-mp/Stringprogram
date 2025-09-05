str="hello"
print(str.capitalize())
print(str.casefold())
str="@@@@@@hi hlo"
print(str.lstrip("@"))
str="@@@@@@ hi hlo @@@@@@"
print(str.rstrip("@"))
print(str.strip("@"))
str="   hello  "
print(str.strip())
str="hello world.jpg"
print(str.removeprefix("hello"))
print(str.removesuffix(".jpg"))
str=" have a nice day "
print(str.strip(" "))
str="hi howru"
print(str.partition(","))
print(str.count("h",0,8))
print(str.center(20,"#"))
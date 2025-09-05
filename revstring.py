#each character reverse
def reverse_string(s):
    rev=" "
    for char in s:
        rev=char+rev
    print("rev:",rev)

reverse_string("hi how r u")
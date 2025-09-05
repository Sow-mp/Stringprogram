

def most_freq(s):
    char_count={}
    for char in s:
        if char in char_count:
            char_count[char]+=1
        else:
            char_count[char]=1

    max_char=" "
    max_count=0
    for char,count in char_count.items():
          if count>max_count:
              max_char=char
              max_count=count
    return max_char,max_count


print(most_freq("helloooo"))
print(most_freq("python"))


def most_frq(s):
    chr_count={}
    for char in s:
        if char in chr_count:
               chr_count[char]+=1
        else:
           chr_count[char] = 1
    max_char=" "
    max_c=0
    for char,count in chr_count.items():
        if count>max_c:
            max_char=char
            max_c=count
    return max_char,max_c

print(most_frq("hell"))
s="this is"
wrds=s.split()
res=[w for w in wrds if len(w)%2==0]
res1=" ".join(res)
print(res1)





s = "This is a python language"

# split the sentence into words
wrds = s.split()

# filter words with even length
even_wrds = [w for w in wrds if len(w) % 2 == 0]

# Join the filtered words back into a sentence
res = " ".join(even_wrds)
print(res)

s="pyth is a lang"
w1=s.split()

e=[w for w in w1 if len(w)%2==0]
r=" ".join(e)
print(r)


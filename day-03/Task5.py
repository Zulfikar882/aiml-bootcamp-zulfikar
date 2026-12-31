from collections import defaultdict

employees = [("AI", "Asha"), ("Web", "Ravi"), ("AI", "Meera"),
             ("HR", "Dev"), ("Web", "Priya")]

company= defaultdict(list)

for department, name in employees:
    
    company[department].append(name)


print(dict(company))
    
    



from collections import namedtuple

people = [("Asha", 22, "Ahmedabad"), ("Ravi", 25, "Surat")]

Peoples=namedtuple("Person",["name","age","city"])

for names in people:
    p=Peoples(*names)
    print(p.name)
    print(p.city)
    print(p[2])



# TODO 1: Person naam ka saancha banao
# TODO 2: har tuple ko Person banao
# TODO 3: city ko index se aur naam se print karo

# Look it up: namedtuple small class se kab behtar, kab kharab?
# Mera jawab:




from collections import deque

searches = ["python", "regex", "numpy", "pandas", "git", "docker"]

history= deque(maxlen=5)


for i in searches:
    history.append(i)
    print(list(history))


# PDF hint: history = deque(maxlen=?)
# TODO 1: history banao
# TODO 2: loop mein ek-ek search add karo
# TODO 3: har baar history print karo

# Look it up: bhar jane par maxlen kya karta hai?
# Mera jawab:



from collections import Counter

text1 = "python is fun and python is powerful"
text2 = "java is powerful and fun"


a=Counter(text1.split())
b=Counter(text2.split())

print(a-b)
print(a&b)
print(a|b)
print(a)
print(b)
print(a.keys() -b.keys())

# TODO 1: dono texts ke Counter banao
# TODO 2: -, &, | teeno print karo
# TODO 3: sirf text1 wale words nikalo
# TODO 4: sirf text2 wale words nikalo

# Look it up: -, & aur | ka word counts mein kya matlab hai?
# Mera jawab:


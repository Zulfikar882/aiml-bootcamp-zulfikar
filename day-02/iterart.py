# it = iter([1, 2, 3])                                
# print(next(it))          
# print(next(it))
# print(next(it))
# print(next(it))


# 1
# 2
# 3
# Traceback (most recent call last):
#   File "c:\Users\Zulfi\aiml-bootcamp-zulfikar\day-02\iterart.py", line 5, in <module>
#     print(next(it))
#           ^^^^^^^^
# StopIteration


it = iter([1, 2, 3])                                
while True :
    print(next(it))
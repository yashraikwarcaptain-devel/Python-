letter ='''dear <|name|>,
you are selected on
!<|date|>'''
#chaining
print(letter.replace("<|name|>","yash").replace("<|date|>","24,oct,2026"))
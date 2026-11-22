class animal:
    def sound(self):
        print("it's my animal ")
class dog(animal):
    def sound(self):
        print("dog say's :woff-woff ")        

class cat(animal):
    def sound(self):
        print("cat say's :meow-meoww ")        
        
class wolf(animal):
    def sound(self):
        print("wolf say's :howllll.... ")        
        
class sheep(animal):
    def sound(self):
        print("sheep say's :bah-bah-black_sheep ")
def make_sound(animal):
    animal.sound()
dogy=dog()
caty=cat()
wolfy=wolf() 
sheepy=sheep()
make_sound(dogy)
make_sound(caty)
make_sound(wolfy)
make_sound(sheepy)           
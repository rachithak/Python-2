#parent class
class animal
    def speak(self):
        print("animal speaks")
#child class overriding the speak method
class dog(animal)
    def speak(self):
        print("wolf,wolf")
class cat(animal)
    def speak(self):
        print("meow.meow")
    def make_animal_speak(animal)
        animal.speak()
Dog=dog   
Cat=cat
    make_animal_speak(dog)
    make_animal_speak(cat)    
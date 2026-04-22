from abc import ABC, abstractmethod


class Animal(ABC):

    def move(self):
        pass

class Human(Animal):

    def move(self):
        print("I can walk and run.")

class Cat(Animal):

    def move(self):
        print("I can meow, purr and attract people"
              " with my irresistable charm!")

class Dog(Animal):

    def move(self):
        print("I can bark and run on 4 legs.")

class Tiger(Animal):

    def move(self):
        print("I can roar and hunt down preys.")

class Snake(Animal):

    def move(self):
        print("I can crawl and I am venomous.")

R= Human()
R.move()

C= Cat()
C.move()

D= Dog()
D.move()

T= Tiger()
T.move()

S= Snake()
S.move()
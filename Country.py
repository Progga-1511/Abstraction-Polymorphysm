class India:

    def capital(self):
        print("The capital of India is New Delhi.")
    def language(self):
        print("Hindi is the most widely spoken language of India.")
    def type(self):
        print("India is a developing country.")

class USA:

    def capital(self):
        print("The capital of USA is Washington, D.C.")
    def language(self):
        print("English is the most widely spoken language in USA.")
    def type(self):
        print("USA is a developed country.")

class Japan:

    def capital(self):
        print("The capital of Japan is Tokyo.")

    def language(self):
        print("Japanese is the most widely spoken language in Japan.")

    def type(self):
        print("Japan is a developed country.")

obj_ind=India()
obj_usa=USA()
obj_jpn=Japan()

for country in (obj_usa, obj_jpn, obj_ind):
    country.capital()
    country.language()
    country.type()
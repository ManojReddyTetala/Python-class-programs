class abc:
    def method(self, name):
        self.name = name
        print("This is Manoj", self.name)

classref = abc()
classref.method("Reddy")

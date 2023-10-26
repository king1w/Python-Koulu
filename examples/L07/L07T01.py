class human:
    def __str__(self):
        return f"{self.name},{self.age}"
    name = ""
    age = ""

Adam = human()
Adam.name = "Adam"
Adam.age = "18"

Eva = human()
Eva.name = "Eva"
Eva.age = "18"

print(Adam, "\n", Eva)
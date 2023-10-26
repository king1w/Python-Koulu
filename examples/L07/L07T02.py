class cat:
    def __init__(self, name="", color="", says=""):
        self.name = name
        self.color = color
        self.says = says

    def __str__(self):
        return f"{self.name},{self.color},\n {self.says}"
    name = ""
    color = ""
    says = "says: Meoooow!"

kit = cat("Kit", "Black", "Kit says Meooow!")
kat = cat("Kat", "white", "Kat says Meooow!")


print(kit,"\n",kat)
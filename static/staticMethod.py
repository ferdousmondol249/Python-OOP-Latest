class StaticMethod:

    @staticmethod
    def add(a,b):
        return a+b
    

print(StaticMethod.add(2,3))


# static method can be called without creating object, directly can be called
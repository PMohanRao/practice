class RangeError(Exception):
    pass
try:
    marks=int(input("enter the marks: "))
    name=input("your name: ")

    if marks>100 or marks<0:
        raise RangeError("out of range of marks")
    
except ValueError:
    print("invalid inputs")
except RangeError as e:
    print(e)

else:
    if marks>=60:
        print("firest class")
    elif marks>=45:
        print("second class")
    elif marks>=35:
        print("third classs")
    else:
        print("fail")
finally:
    print("program successfully")
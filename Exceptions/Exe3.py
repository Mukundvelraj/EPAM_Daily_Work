value = int(input("Enter the value : "))
try:
    if value != 0:
        if value % 2 == 0:
            print(f"The even value is {value}")
    else:
        raise ZeroDivisionError ("The Value entered is Zero")
    Total = value + "Str"
except TypeError  as TE:
    print(f"The Error : {TE}")
except ZeroDivisionError as Ze:
    print(f"The Error for Zerodivison: {Ze}")



''
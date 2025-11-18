"""Create a function that opens a file and reads its content. Handle FileNotFoundError and PermissionError.
"""

try:
    data = "C/Users/MukundVelraj/Desktop/EPAM_Practice_Program/Exceptions/Doc.txt"
    File = open(data,'r')
    content = File.read()
    print(content)
except FileNotFoundError:
    print("Error The File Not Found in the Folder")
except PermissionError:
    print("Error : Only Authorized people can access the file")
except Exception as E:
    print(f"The Exeception issue : {E}")
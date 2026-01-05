#Write a program to display the type of variable, its memory address, and size in bytes
import sys
def main():
    dataType=input("Is the variable you want to set a string or of other data type \n if string write str \n if other write othr\n")
    if dataType=="str":
        var=input("Enter your string: ")
    elif dataType=="othr":
        var=int(input("Enter your data: "))
    varInfo(var)

def varInfo(variable):
    print(f"Data type: {type(variable)}")
    print(f"Data memory address: {id(variable)}")
    print(f"Data size:{sys.getsizeof(variable)}")

if __name__=="__main__":
    main()
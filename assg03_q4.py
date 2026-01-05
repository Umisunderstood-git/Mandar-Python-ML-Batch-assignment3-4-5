#write a function that does not return anything but prints a message 
#In python if we dont mention return then it will give the value- None 
def main():
    name=input("Enter your name:")
    r=greet(name)
    print(r)



def greet(name):
    print(f"Good Day! {name}")


if __name__=="__main__":
    main()

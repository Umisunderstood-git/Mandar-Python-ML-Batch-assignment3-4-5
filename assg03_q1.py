

def main():
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the first number: "))
    ans=multiply(num1,num2)
    print(f"Multiplication of {num1} and {num2} is {ans}")

def multiply(no1,no2):
    a=no1*no2
    return a

#starter code
if __name__=="__main__":
    main()
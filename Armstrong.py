def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    total = sum(int(d)**power for d in digits)
    return total == num

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    print(f"{n} is an Armstrong number." if is_armstrong(n) else f"{n} is not an Armstrong number.")

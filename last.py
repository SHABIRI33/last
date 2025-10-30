filename = input("enter file name:")

try:
    with open(filename,"r") as f:
        lines = f.readline()
        last_10 = lines[0:-10]
        print("\nlast 10 line:\n")
        for line in last_10:
            print(line,end="")
except FileNotFoundError:  
    print("Error: File not found.")          
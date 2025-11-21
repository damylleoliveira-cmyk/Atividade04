N = int(input())

for _ in range(N):
    X = int(input())
    i = 2
    primo = True

    if X < 2:  
        primo = False

    while i * i <= X:
        if X % i == 0:   
            primo = False
            break
        i += 1

    if primo:   
        print(f"{X} eh primo")
    else:
        print(f"{X} nao eh primo")

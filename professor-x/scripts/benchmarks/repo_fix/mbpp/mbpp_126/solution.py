def sum(a,b): 
    sum = 0
    for i in range (1,min(a,b)): 
        if (a % i == 0 or b % i == 0): 
            sum += i 
    return sum
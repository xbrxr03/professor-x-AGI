def next_Power_Of_2(n): 
    count = 0; 
    if (n or not(n & (n - 1))): 
        return n   
    while( n != 0): 
        n >>= 1
        count += 1
    return 1 << count; 
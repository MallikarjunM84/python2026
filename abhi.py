for i in range(7):
    for j in range(5):
        if (j==0 or j==4) and i!=0 or(i==0 or i==3) and 0<j<4:
            print("#",end=" ")
        else:
            print(" " ,end=" ")
    print(" ",end=" ")

    for j in range(5):
        if j==0 or (j==4 and i not in[0,3,6]) or (i in [0,3,6]and j<4):
            print("#",end=" ")
        else:
            print(" ",end= " ")
    print(" ",end=" ")

    for j in range(5):
        if j==0 or j==4 or i==3:
            print("#",end=" ")
        else:
            print(" ",end=" ")
    print(" ",end=" ")

    for i in range(5):
        if i==0 or i==6 or j==2:
            print("#",end=" ")
        else:
            print(" ",end=" ")
    print()            


    

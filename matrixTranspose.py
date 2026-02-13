rows=int(input("enter the rows"))
cols=int(input("enter the matrix"))
print("enter the matrix A")
a=[]
for i in range(rows):
    row=[]
    for j in range(cols):
        row.append(int(input(f"A[{i+1}][{j+1}]:")))
    a.append(row)
t=[]
for i in range(cols):
    row=[]
    for j in range(rows):
        row.append(a[j][i])
    t.append(row)
print("original")
for row in a:
    print(row)
print("transpose")    
for row in t:
    print(row)                
        
        
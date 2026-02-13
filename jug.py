def water_jug_without_bfs():
A = 0  # 4-liter jug
B = 0  # 3-liter jug

print("A B")  
print(A, B)  

# Step 1: Fill jug B  
B = 3  
print(A, B)  

# Step 2: Pour B into A  
pour = min(B, 4 - A)  
A += pour  
B -= pour  
print(A, B)  

# Step 3: Fill jug B again  
B = 3  
print(A, B)  

# Step 4: Pour B into A until A is full  
pour = min(B, 4 - A)  
A += pour  
B -= pour  
print(A, B)  

if A == 2 or B == 2:  
    print("✔ Goal achieved: 2 liters obtained")

water_jug_without_bfs() in this min function what it do
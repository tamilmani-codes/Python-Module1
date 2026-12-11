P = float(input())
T = float(input())
SI = float(input())

# SI = P * R * T / 100

R = (SI * 100) / (P * T)

print(f"Rate of Interest :{R : .2f}")
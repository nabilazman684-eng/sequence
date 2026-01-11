name = input("what is your name?\n")
print("please insert your mark")
BM = int(input("Bahasa Melayu:"))
BI = int(input("Bahasa Inggeris:"))
SN = int(input("Sains:"))
total = BM+BI+SN
avg = total/3
print("\nName:", name)
print(f"Total marks:{total:.2f}\nAverage marks:{avg:.2f}")
# number_a = int(input("how many apples should i remove?: "))
# removed = 0
# while removed < number_a:
#     print("apple removed")
#     removed += 1
#
#
# obstacles = (int)(input("how many obstacles must i avoid?: "))
# avoided = 0
# while avoided < obstacles:
#     print("Avoiding....")
#     avoided += 1
#     print(f"... done, obstacle {avoided} avoided")

# bars = (int)(input("how many bars i should charge?; "))
# charged = 1
# while charged <= bars:
#     print(f"{charged} bar charged")
#     charged += 1
#     while charged <= 5:
#         print("bar charged")
#         charged += 1
#     while charged >= 6:
#         print("cannot charge that much")
#         charged = 1
# SEQ = int(input("add a number to the sequence: "))
# for count in range(1,10,10):
#     print("#########")
#     print("#       #")
#     print("# O   O #")
#     print("|   V   |")
#     print("|  ---  |")
#     print("|_______|")
# number = int(input("Enter a number: "))
# i = 0
# for number in range(i, 10,):
#     i+=1
#     print(f"{i}"
rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))
for i in range(0, rows):
    for j in range(columns):
        print(":)", end='')
    print()
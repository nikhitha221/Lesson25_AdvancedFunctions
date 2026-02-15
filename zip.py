set1 = [1, 3, 5]
set2 = [6, 2, 4]
set3 = zip(set1, set2)
print("The zip of set1 and set2 is: ", list(set3))

list1 = (1, 4, 6)
list2 = (3, 5, 7)
print("The combined result of list 1 and list 2 is: ", list(zip(list1, list2[::-1])))

stocks = ["tcs", "infosys", "amazon"]
prices = [1146, 2023, 2985]
dict = {x:y for x, y in zip(stocks, prices)}
print(dict)
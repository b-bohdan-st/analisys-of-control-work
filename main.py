#===1===
# temp = [float(i) for i in input().split()]
# avg = sum(temp)/len(temp)
# print(f"Середня: {avg}")
# for i in temp:
#     if i > avg:
#         print(f"Вище середньої: {i}")

#===2=== variant 1
# text1 = []
# text = str(input(""))
# text = text.lower()
# text = text.split()
#
# for i in text:
#     text1.append(i.strip('.,!?;:"\''))
#
# result = {}
# for i in text1:
#     result[i] = result.get(i, 0) + 1
#
# print(result)

#===2=== variant 2
# row = input("Enter some text: ")
# clean = ""
# r = ".,!?:;"
# for i in row:
#     if i not in r:
#         clean += i
# clear = clean.split(",")
# print(len(clean))
# a = list(map(lambda x: len(x), clear))
# print(clear[a.index(max(a))])

#===3===
# items = [("bread", 25), ("milk", 30), ("cheese", 80), ("apple", 15)]
# names = ""
# prices = []
# for i in items:
#     prices.append(i[1])
# index_max_price = prices.index(min(prices))
# for i in items:
#     names += f"{i[0]}, "
#
# print(f"Найменше коштує: {items[index_max_price][0]}")
# print(f"Лише назви товарівitems: {names.rstrip(", ")}")

#===4===
# results = {"Ivan": 12, "Olena": 8, "Petro": 6, "Oksana": 10, "Andriy": 4}
# good_grades_names = []
# for i in results:
#     if results[i] >= 6:
#         good_grades_names.append(i)
# names = ""
# for i in good_grades_names:
#     names += f"{i}, "
# print(f"Склали тест: {names.rstrip(", ")}")
# print(f"Середній бал: {int(sum(results.values()) / len(results))}")
# grades = []
# for i in results:
#     grades.append(results[i])
# max_grade = max(grades)
# for key, value in results.items():
#     if value == max_grade:
#         print(f"Найвищий бал має: {key}")

#===5===
# prices = [100, 250, 75, 300]
# uah_to_usd = list(map(lambda x: x / 42.5, prices))
# print(uah_to_usd)

#===6===
# numbers = [12, 5, 7, 20, 33, 40, 55, 60]
# print(list(filter(lambda x: x % 5 == 0 and x % 2 == 0, numbers)))

# ===7===
# data = ["Ivan 25 Kyiv", "Olena 30 Lviv", "Petro 19 Odesa", "Oksana 22 Kharkiv"]
# data_split = []
# for i in data:
#     data_split.append(i.split())
# dictionaries = []
# for i in data_split:
#     dictionaries.append(dict(name = i[0], age = int(i[1]), city = i[2]))
# print(dictionaries)
# names = []
# for i in dictionaries:
#     if i['age'] > 21:
#         names.append(i['name'])
# print(f'Вік більше 21 мають: {names}')

#===8===
# grades = [("Ivan", 85), ("Olena", 92), ("Petro", 74), ("Oksana", 88)]
# sorted_grades = sorted(grades, key=lambda x: x[1])
# best_student = list(max(sorted_grades, key=lambda x: x[1]))[0]
# print(sorted_grades)
# print(f"Найкращий студент - {best_student}")
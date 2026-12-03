numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

Change_None = 0
numbers[4] = Change_None
Changed_Number = round(sum(numbers)/len(numbers), 2)
numbers[4] = Changed_Number
# TODO заменить значение пропущенного элемента средним арифметическим

print("Измененный список:", numbers)

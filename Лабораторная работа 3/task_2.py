# TODO Напишите функцию find_common_participants
def find_common_participants(group_a, group_b, separator=","):
    names_a = set(group_a.split(separator))
    names_b = set(group_b.split(separator))
    return sorted(names_a & names_b)

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

common = find_common_participants(participants_first_group, participants_second_group, "|")
print("Общие участники групп: {common}")
# TODO Провеьте работу функции с разделителем отличным от запятой

first_alt = "Иванов;Петров;Сидоров"
second_alt = "Петров;Сидоров;Смирнов"

common_alt = find_common_participants(first_alt, second_alt, ";")
print("Общие участники (другой разделительь): {common_alt}")
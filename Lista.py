names = ["Alice", "Bob", "Charlie", "Diana"]

print("Ursprunglig lista:")
for name in names:
    print(name)

names[0] = "Anne Onym"
print("\nEfter att första namnet ändrats:")
for name in names:
    print(name)

names.append("Erik")
print("\nEfter att ett nytt namn lagts till:")
for name in names:
    print(name)

print("\nAntal namn i listan:", len(names))

removed_name = names.pop()
print("\nEfter att sista namnet tagits bort (pop):", removed_name)
for name in names:
    print(name)

while True:
    new_name = input("\nSkriv in ett nytt namn (eller 'stop' för att sluta): ")
    if new_name.lower() == "stop":
        break
    names.append(new_name)
    print("Nuvarande lista:")
    for name in names:
        print(name)

print("\nTa bort namn:")
index_to_remove = input("Vilket index vill du ta bort? (0-" + str(len(names)-1) + "): ")
if index_to_remove.isdigit():
    index_to_remove = int(index_to_remove)
    if 0 <= index_to_remove < len(names):
        removed = names.pop(index_to_remove)
        print("Tog bort:", removed)
    else:
        print("Ogiltigt index!")
else:
    print("Det måste vara en siffra!")

print("\nSlutgiltig lista:")
for name in names:
    print(name)

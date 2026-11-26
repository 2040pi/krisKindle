import json
import random

with open("names.json", "r") as file:
    data = json.load(file)

names = []
for name in data:
    names.append(name)

def removeNamesFromList(namesList: list, gifterName: str, names: list):
    namesListCopy = namesList.copy()
    namesListCopy.remove(gifterName)
    for name in names:
        if name in namesListCopy:
            namesListCopy.remove(name)
    return namesListCopy

possibleRecipients = {}
for name in names:
    # print(name)
    # print(data[name])
    possibleRecipients.update({name: removeNamesFromList(names, name, data[name])})

rounds = 0
successful = False
while not successful:
    rounds += 1
    print(rounds)
    successful = True
    recipients = {}
    remainingNames = names.copy()

    for gifter in names:
        recipient = random.choice(remainingNames)
        remainingNames.remove(recipient)

        if recipient not in possibleRecipients[gifter]:
            successful = False
            break

        recipients[gifter] = recipient

print(recipients)

with open('output.json', 'w') as file:
    json.dump(recipients, file)
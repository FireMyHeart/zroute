import random

people = ["Ваня", "Таня", "Федя", "Петя", "Маша", "Николай"]

count = 1

chosen = random.sample(people, count)

for person in chosen:
    print(person)
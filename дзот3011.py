#1

import random

n = int(input())
total = 0
for i in range(n):
    roll = random.randint(1, 6)
    print("бросок", i + 1, ":", roll)
    total += roll
print("сумма:", total)

#2

import random

line = input()
names = []
for name in line.split(","):
    name = name.strip()
    if name != "":
        names.append(name)

if len(names) == 0:
    print("список пуст")
else:
    print("выбран:", random.choice(names))

#3

import random

n = int(input())
questions = []
for i in range(n):
    questions.append(input())
random.shuffle(questions)
for i in range(len(questions)):
    print(i + 1, ". ", questions[i], sep="")

#4

import random

n = int(input())
k = int(input())
ticket = random.sample(range(1, n + 1), k)
ticket.sort()
print(ticket)

#5

import random

my_score = 0
comp_score = 0
options = ["камень", "ножницы", "бумага"]
for i in range(5):
    print("раунд", i + 1)
    player = input("Твой ход: ").lower()
    if player not in options:
        print("некорректный ввод, раунд пропущен")
        continue
    comp = random.choice(options)
    print("компьютер:", comp)
    if player == comp:
        print("ничья")
    elif (player == "камень" and comp == "ножницы") or (player == "ножницы" and comp == "бумага") or (player == "бумага" and comp == "камень"):
        print("ты выиграл раунд")
        my_score += 1
    else:
        print("ты проиграл раунд")
        comp_score += 1
print("итог:", my_score, ":", comp_score)

#6

import random

secret = random.randint(1, 100)
win = False
for i in range(1, 8):
    guess = int(input("попытка " + str(i) + ": "))
    if guess == secret:
        print("угадал с", i, "попытки!")
        win = True
        break
    elif guess < secret:
        print("больше")
    else:
        print("меньше")
if win == False:
    print("попытки кончились. было:", secret)

#7

import random

n = int(input())
heads = 0
tails = 0
for i in range(n):
    if random.randint(0, 1) == 0:
        heads += 1
    else:
        tails += 1
print("орлов:", heads, "(" + str(round(heads / n * 100, 1)) + "%)")
print("решек:", tails, "(" + str(round(tails / n * 100, 1)) + "%)")

#8

import random

n = int(input())
common = 0
rare = 0
legendary = 0
for i in range(n):
    roll = random.randint(1, 100)
    if roll <= 70:
        common += 1
    elif roll <= 95:
        rare += 1
    else:
        legendary += 1
print("обычных:", common)
print("редких:", rare)
print("легендарных:", legendary)

#9

import random

n = int(input())
counts = {}
for s in range(2, 13):
    counts[s] = 0
for i in range(n):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    counts[d1 + d2] += 1
max_count = 0
for s in counts:
    print("сумма", s, ":", counts[s])
    if counts[s] > max_count:
        max_count = counts[s]
print("чаще всего выпадали суммы:", end=" ")
for s in counts:
    if counts[s] == max_count:
        print(s, end=" ")
print()

#10

import random

names = [n.strip() for n in input().split(",") if n.strip()]
seed = int(input())
rng = random.Random(seed)
rng.shuffle(names)
print("пары:")
i = 0
while i < len(names):
    if i + 1 < len(names):
        p1 = names[i]
        p2 = names[i + 1]
        winner = rng.choice([p1, p2])
        print(p1, "против", p2, "— победил", winner)
        i += 2
    else:
        print(names[i], "проходит дальше без игры")
        i += 1


#os

#1

from pathlib import Path

p = Path(input())
print("имя файла:", p.name)
print("без расширения:", p.stem)
print("расширение:", p.suffix)
print("папка:", p.parent)

#2

from pathlib import Path

p = Path(input())
print("абсолютный путь:", p.resolve())
if not p.exists():
    print("такого пути нет")
elif p.is_file():
    print("это файл")
elif p.is_dir():
    print("это папка")
else:
    print("другой объект")

#3

from pathlib import Path

p = Path(input())
if not p.is_dir():
    print("это не папка")
else:
    folders = []
    files = []
    for item in p.iterdir():
        if item.is_dir():
            folders.append(item.name)
        elif item.is_file():
            files.append(item.name)
    folders.sort()
    files.sort()
    print("папки:", folders)
    print("файлы:", files)

#4

from pathlib import Path

project = input()
base = Path(project)
(base / "src").mkdir(parents=True, exist_ok=True)
(base / "data" / "raw").mkdir(parents=True, exist_ok=True)
(base / "data" / "processed").mkdir(parents=True, exist_ok=True)
print((base / "src").resolve())
print((base / "data" / "raw").resolve())
print((base / "data" / "processed").resolve())

#5
from pathlib import Path

folder = Path(input())
ext = input()
if not ext.startswith("."):
    ext = "." + ext
ext = ext.lower()
found = []
for item in folder.iterdir():
    if item.is_file() and item.suffix.lower() == ext:
        found.append(item.name)
found.sort()
print("найдено:", found)
print("всего:", len(found))

#6

from pathlib import Path

folder = Path(input())
k = int(input())
files = []
for item in folder.iterdir():
    if item.is_file():
        files.append((item.name, item.stat().st_size))
files.sort(key=lambda x: (-x[1], x[0]))
for i in range(min(k, len(files))):
    print(files[i][0], "-", files[i][1], "байт")

#7

from pathlib import Path

folder = Path(input())
stats = {}
for item in folder.rglob("*"):
    if item.is_file():
        ext = item.suffix.lower()
        if ext == "":
            ext = "без расширения"
        size = item.stat().st_size
        if ext not in stats:
            stats[ext] = [0, 0]
        stats[ext][0] += 1
        stats[ext][1] += size
for ext in stats:
    print(ext, "- файлов:", stats[ext][0], ", размер:", stats[ext][1], "байт")

#8

from pathlib import Path

def show_tree(path, depth, max_depth):
    if depth > max_depth:
        return
    folders = []
    files = []
    for item in path.iterdir():
        if item.is_dir():
            folders.append(item)
        else:
            files.append(item)
    folders.sort(key=lambda x: x.name)
    files.sort(key=lambda x: x.name)
    for f in folders:
        print("  " * depth + f.name + "/")
        show_tree(f, depth + 1, max_depth)
    for f in files:
        print("  " * depth + f.name)
root = Path(input())
max_depth = int(input())
print(root.name + "/")
show_tree(root, 1, max_depth)

#9

from pathlib import Path

folder = Path(input())
for item in folder.iterdir():
    if item.is_file():
        ext = item.suffix.lower().replace(".", "")
        if ext == "":
            ext = "no_extension"
        target_dir = folder / ext
        target_dir.mkdir(exist_ok=True)
        target_file = target_dir / item.name
        count = 1
        while target_file.exists():
            target_file = target_dir / f"{item.stem}_{count}{item.suffix}"
            count += 1
        item.rename(target_file)

#10

from pathlib import Path

dir1 = Path(input())
dir2 = Path(input())
files1 = {}
for item in dir1.rglob("*"):
    if item.is_file():
        rel = item.relative_to(dir1)
        files1[str(rel)] = item.stat().st_size
files2 = {}
for item in dir2.rglob("*"):
    if item.is_file():
        rel = item.relative_to(dir2)
        files2[str(rel)] = item.stat().st_size
only1 = []
only2 = []
diff = []
for path in files1:
    if path not in files2:
        only1.append(path)
    elif files1[path] != files2[path]:
        diff.append(path)
for path in files2:
    if path not in files1:
        only2.append(path)
only1.sort()
only2.sort()
diff.sort()
print("только в первой:", only1)
print("только во второй:", only2)
print("разный размер:", diff)


#time

#1

import time

n = int(input())
for i in range(n, 0, -1):
    print(i)
    time.sleep(1)
print("время вышло!")

#2

import time
import random

input("нажми Enter, чтобы начать...")
delay = random.uniform(2, 5)
time.sleep(delay)
print("жми Enter!")
start = time.perf_counter()
input()
end = time.perf_counter()
print("время реакции:", round((end - start) * 1000, 1), "мс")

#3
import time

n = int(input())
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
def sum_func(n):
    return sum(range(1, n + 1))
times_loop = []
times_func = []
for i in range(5):
    start = time.perf_counter()
    r1 = sum_loop(n)
    times_loop.append(time.perf_counter() - start)
    start = time.perf_counter()
    r2 = sum_func(n)
    times_func.append(time.perf_counter() - start)
times_loop.sort()
times_func.sort()
print("суммы совпали:", r1 == r2)
print("цикл:", round(times_loop[2] * 1000, 3), "мс")
print("sum():", round(times_func[2] * 1000, 3), "мс")


#datetime

#1

from datetime import datetime

s = input()
try:
    d = datetime.strptime(s, "%d.%m.%Y")
    days = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
    print(days[d.weekday()])
except ValueError:
    print("ошибка даты")

#2

from datetime import datetime, date

s = input()
d = datetime.strptime(s, "%d.%m.%Y").date()
today = date.today()
diff = (d - today).days
if diff > 0:
    print("осталось дней:", diff)
elif diff < 0:
    print("срок прошёл", -diff, "дней назад")
else:
    print("сдача сегодня!")

#3

from datetime import datetime, timedelta

s = input()
n = int(input())
d = datetime.strptime(s, "%d.%m.%Y")
for i in range(n):
    print(d.strftime("%d.%m.%Y"))
    d = d + timedelta(days=7)

#4

from datetime import datetime, timedelta

date_str = input()
start_str = input()
end_str = input()
date = datetime.strptime(date_str, "%d.%m.%Y")
start_time = datetime.strptime(start_str, "%H:%M")
end_time = datetime.strptime(end_str, "%H:%M")
start = date.replace(hour=start_time.hour, minute=start_time.minute)
end = date.replace(hour=end_time.hour, minute=end_time.minute)
if end <= start:
    end = end + timedelta(days=1)
duration = end - start
hours = duration.seconds // 3600
minutes = (duration.seconds % 3600) // 60
print("конец смены:", end.strftime("%d.%m.%Y %H:%M"))
print("длительность:", hours, "ч", minutes, "мин")
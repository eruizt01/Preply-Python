# Python Dictionaries: Cheat Sheet (with examples)

All examples use the same small datasets, so you can follow them from section to section.
`# →` shows the output or result of each line.

```python
# Datasets used throughout
scores  = {"Ana": 91, "Ben": 74, "Carla": 88}

student = {
    "name": "Ana",
    "grades": [91, 85, 78],
    "address": {"city": "Santiago", "zip": "8320000"},
}

school = {
    "class_a": {"teacher": "Ruiz", "students": ["Ana", "Ben"]},
    "class_b": {"teacher": "Soto", "students": ["Carla"]},
}

people = [
    {"name": "Ana", "age": 30},
    {"name": "Ben", "age": 25},
]
```

---

## 1. Create

### Four ways to build the same dict
```python
scores = {"Ana": 91, "Ben": 74}                 # literal (default choice)
scores = dict(Ana=91, Ben=74)                   # keyword form (string keys only)
scores = dict([("Ana", 91), ("Ben", 74)])       # from a list of pairs

names  = ["Ana", "Ben"]
points = [91, 74]
scores = dict(zip(names, points))               # from two lists

# All four → {'Ana': 91, 'Ben': 74}
```

### Empty dict
```python
empty = {}          # → {}
empty = dict()      # → {}   (same)
```

### Same value for every key
```python
dict.fromkeys(["Ana", "Ben"], 0)      # → {'Ana': 0, 'Ben': 0}
dict.fromkeys(["Ana", "Ben"])         # → {'Ana': None, 'Ben': None}
```

### Comprehension
```python
{name: 0 for name in names}                         # → {'Ana': 0, 'Ben': 0}
{name: len(name) for name in names}                 # → {'Ana': 3, 'Ben': 3}
{n: p + 5 for n, p in scores.items()}               # → {'Ana': 96, 'Ben': 79}
```

---

## 2. Access single values

```python
scores = {"Ana": 91, "Ben": 74, "Carla": 88}
```

### By key with brackets
```python
scores["Ana"]          # → 91
scores["Zoe"]          # → KeyError: 'Zoe'
```

### With `.get()`
```python
scores.get("Ana")        # → 91
scores.get("Zoe")        # → None
scores.get("Zoe", 0)     # → 0      (your default)
```

### Membership and size
```python
"Ana" in scores            # → True
"Zoe" in scores            # → False
91 in scores               # → False  (in checks KEYS, not values)
91 in scores.values()      # → True
len(scores)                # → 3
```

| Syntax | Use when |
|---|---|
| `d[key]` | The key must exist (a crash signals a bug) |
| `d.get(key, default)` | The key may be missing and a fallback makes sense |
| `key in d` | You need to branch on whether the key exists |

---

## 3. Access nested structures

Chain from left to right. Each `[...]` goes one level deeper:
- **dict** level → use a **key**: `["name"]`
- **list** level → use an **index**: `[0]`, `[-1]`, `[0:2]`

### Dict → list
```python
student["grades"]          # → [91, 85, 78]
student["grades"][0]       # → 91          first
student["grades"][-1]      # → 78          last
student["grades"][0:2]     # → [91, 85]    slice
len(student["grades"])     # → 3
student["grades"][10]      # → IndexError: list index out of range
```

### Dict → dict
```python
student["address"]                         # → {'city': 'Santiago', 'zip': '8320000'}
student["address"]["city"]                 # → 'Santiago'
student["phone"]["mobile"]                 # → KeyError: 'phone'

# Safe chain: returns None instead of crashing at any level
student.get("address", {}).get("city")     # → 'Santiago'
student.get("phone", {}).get("mobile")     # → None
```

### Dict → dict → list
```python
school["class_a"]                          # → {'teacher': 'Ruiz', 'students': ['Ana', 'Ben']}
school["class_a"]["teacher"]               # → 'Ruiz'
school["class_a"]["students"]              # → ['Ana', 'Ben']
school["class_a"]["students"][1]           # → 'Ben'
school["class_b"]["students"][-1]          # → 'Carla'
len(school["class_a"]["students"])         # → 2
```

### List → dict (typical JSON / API data)
```python
people[0]                                  # → {'name': 'Ana', 'age': 30}
people[0]["name"]                          # → 'Ana'
people[-1]["age"]                          # → 25

[p["name"] for p in people]                # → ['Ana', 'Ben']
[p for p in people if p["age"] > 26]       # → [{'name': 'Ana', 'age': 30}]

next(p for p in people if p["name"] == "Ben")           # → {'name': 'Ben', 'age': 25}
next((p for p in people if p["name"] == "Zoe"), None)   # → None (not found)
```

### How to read a chain
```
school["class_a"]["students"][1]

school           → dict
["class_a"]      → dict    {'teacher': 'Ruiz', 'students': ['Ana', 'Ben']}
["students"]     → list    ['Ana', 'Ben']
[1]              → str     'Ben'
```
Lost? Run `print(type(x))` at each level: dict → use a key, list → use an index.

---

## 4. Modify nested values

Each line runs in order on `student` and `school` from the top.

### Inner list
```python
student["grades"].append(88)
student["grades"]                          # → [91, 85, 78, 88]

student["grades"][0] = 95
student["grades"]                          # → [95, 85, 78, 88]
```

### Inner dict
```python
student["address"]["city"] = "Valparaíso"
student["address"]                         # → {'city': 'Valparaíso', 'zip': '8320000'}

student["address"]["country"] = "Chile"
student["address"]                         # → {'city': 'Valparaíso', 'zip': '8320000', 'country': 'Chile'}
```

### Create a list if missing, then append
```python
student.setdefault("tags", []).append("honors")
student["tags"]                            # → ['honors']

student.setdefault("tags", []).append("athlete")
student["tags"]                            # → ['honors', 'athlete']   (existing list reused)
```

### New branch
```python
school["class_c"] = {"teacher": "Lagos", "students": []}
school["class_c"]["students"].append("Diego")
school["class_c"]                          # → {'teacher': 'Lagos', 'students': ['Diego']}
```

### `update()` vs index assignment
```python
# update() works on dict KEYS at one level
student["address"].update({"zip": "2340000"})
student["address"]       # → {'city': 'Valparaíso', 'zip': '2340000', 'country': 'Chile'}

# update() cannot target a list index. It replaces the WHOLE value:
student.update({"grades": [100, 100]})
student["grades"]        # → [100, 100]

# To change one list item, use index assignment:
student["grades"][1] = 90
student["grades"]        # → [100, 90]
```
Rule: `update()` for dict keys, `[index] =` for list items.

---

## 5. Add / Update (flat dict)

Each line runs in order.
```python
scores = {"Ana": 91, "Ben": 74}

scores["Carla"] = 88                       # insert
# → {'Ana': 91, 'Ben': 74, 'Carla': 88}

scores["Ana"] = 95                         # overwrite
# → {'Ana': 95, 'Ben': 74, 'Carla': 88}

scores.update({"Ben": 80, "Diego": 62})    # overwrite + insert at once
# → {'Ana': 95, 'Ben': 80, 'Carla': 88, 'Diego': 62}

scores.setdefault("Ana", 0)                # → 95   key exists: returns value, no change
scores.setdefault("Elena", 0)              # → 0    key missing: adds it
# → {'Ana': 95, 'Ben': 80, 'Carla': 88, 'Diego': 62, 'Elena': 0}
```

### Merge two dicts
```python
a = {"Ana": 91, "Ben": 74}
b = {"Ben": 80, "Carla": 88}

a | b          # → {'Ana': 91, 'Ben': 80, 'Carla': 88}   new dict, b wins on conflicts
a              # → {'Ana': 91, 'Ben': 74}                a unchanged

a |= b         # in-place merge (same as a.update(b))
a              # → {'Ana': 91, 'Ben': 80, 'Carla': 88}
```

---

## 6. Remove

Each line runs in order.
```python
scores = {"Ana": 91, "Ben": 74, "Carla": 88, "Diego": 62}

del scores["Ana"]
# → {'Ben': 74, 'Carla': 88, 'Diego': 62}

scores.pop("Ben")          # → 74   (returns the removed value)
# → {'Carla': 88, 'Diego': 62}

scores.pop("Zoe", None)    # → None (safe, no change)
scores.pop("Zoe")          # → KeyError: 'Zoe'
del scores["Zoe"]          # → KeyError: 'Zoe'

scores.popitem()           # → ('Diego', 62)   removes the LAST inserted pair
# → {'Carla': 88}

scores.clear()
# → {}
```

---

## 7. The three views

```python
scores = {"Ana": 91, "Ben": 74, "Carla": 88}

scores.keys()          # → dict_keys(['Ana', 'Ben', 'Carla'])
scores.values()        # → dict_values([91, 74, 88])
scores.items()         # → dict_items([('Ana', 91), ('Ben', 74), ('Carla', 88)])

list(scores.keys())    # → ['Ana', 'Ben', 'Carla']
list(scores.values())  # → [91, 74, 88]
list(scores.items())   # → [('Ana', 91), ('Ben', 74), ('Carla', 88)]
```

### Views are live
```python
k = scores.keys()
scores["Diego"] = 62
k                      # → dict_keys(['Ana', 'Ben', 'Carla', 'Diego'])   updated automatically

snapshot = list(scores.keys())     # frozen copy, won't update
```

### Set operations on keys
```python
a = {"Ana": 91, "Ben": 74, "Carla": 88}
b = {"Ben": 80, "Elena": 95}

a.keys() & b.keys()    # → {'Ben'}                          in both
a.keys() - b.keys()    # → {'Ana', 'Carla'}                 only in a
a.keys() | b.keys()    # → {'Ana', 'Ben', 'Carla', 'Elena'} in either
a.keys() ^ b.keys()    # → {'Ana', 'Carla', 'Elena'}        in exactly one
# (sets are unordered: printed order may vary)
```

### Set operations on items
```python
{"Ben": 74}.items() <= a.items()    # → True    pair exists in a
{"Ben": 80}.items() <= a.items()    # → False   key matches, value doesn't
```

### Values are NOT set-like
```python
a.values() & b.values()
# → TypeError: unsupported operand type(s) for &: 'dict_values' and 'dict_values'
```

| Method | Returns | Set ops (`& \| - ^`)? |
|---|---|---|
| `d.keys()` | keys | Yes |
| `d.values()` | values | No |
| `d.items()` | `(key, value)` tuples | Yes, if values are hashable |

---

## 8. Iterate

### Flat dict
```python
scores = {"Ana": 91, "Ben": 74}

for k in scores:                 # keys (default)
    print(k)
# → Ana
#   Ben

for v in scores.values():
    print(v)
# → 91
#   74

for k, v in scores.items():
    print(f"{k}: {v}")
# → Ana: 91
#   Ben: 74

for i, (k, v) in enumerate(scores.items()):
    print(i, k, v)
# → 0 Ana 91
#   1 Ben 74
```

### Dict of dicts (loop outer, then inner)
```python
classes = {
    "class_a": {"teacher": "Ruiz", "room": 101},
    "class_b": {"teacher": "Soto", "room": 205},
}

for cls, info in classes.items():
    print(cls)
    for key, value in info.items():
        print(f"  {key}: {value}")
# → class_a
#     teacher: Ruiz
#     room: 101
#   class_b
#     teacher: Soto
#     room: 205
```

### Dict → dict → list (third loop for the list)
```python
for cls, info in school.items():
    print(cls, info["teacher"])
    for s in info["students"]:          # list: loop directly, no .items()
        print(f"  {s}")
# → class_a Ruiz
#     Ana
#     Ben
#   class_b Soto
#     Carla
```

### List of dicts
```python
for p in people:
    print(p["name"], p.get("age", "?"))
# → Ana 30
#   Ben 25
```

### Modify values while looping (safe)
```python
for info in classes.values():
    info["room"] += 100

classes
# → {'class_a': {'teacher': 'Ruiz', 'room': 201},
#    'class_b': {'teacher': 'Soto', 'room': 305}}
```

### Delete while looping (iterate over a copy)
```python
stock = {"x": 0, "y": 3, "z": 0}

for k in list(stock):                  # list() makes a snapshot
    if stock[k] == 0:
        del stock[k]
stock                                  # → {'y': 3}

# Same result with a comprehension (builds a new dict)
stock = {"x": 0, "y": 3, "z": 0}
{k: v for k, v in stock.items() if v != 0}     # → {'y': 3}
```

---

## 9. Common patterns

```python
scores = {"Ana": 91, "Ben": 74, "Carla": 88, "Diego": 62, "Elena": 88}
```

### Totals and averages
```python
sum(scores.values())                       # → 403
sum(scores.values()) / len(scores)         # → 80.6
```

### Max / min
```python
max(scores, key=scores.get)                # → 'Ana'          key only
min(scores, key=scores.get)                # → 'Diego'
max(scores.items(), key=lambda kv: kv[1])  # → ('Ana', 91)    (key, value)
max(scores.values())                       # → 91             value only
```

### Sorting
```python
sorted(scores)                             # → ['Ana', 'Ben', 'Carla', 'Diego', 'Elena']   by key

sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
# → [('Ana', 91), ('Carla', 88), ('Elena', 88), ('Ben', 74), ('Diego', 62)]

dict(sorted(scores.items(), key=lambda kv: kv[1]))
# → {'Diego': 62, 'Ben': 74, 'Carla': 88, 'Elena': 88, 'Ana': 91}   back to a dict
```

### Filtering
```python
{k: v for k, v in scores.items() if v >= 80}   # → {'Ana': 91, 'Carla': 88, 'Elena': 88}
[k for k, v in scores.items() if v >= 80]      # → ['Ana', 'Carla', 'Elena']
```

### Inverting (unique values)
```python
capitals = {"Chile": "Santiago", "France": "Paris"}
{v: k for k, v in capitals.items()}            # → {'Santiago': 'Chile', 'Paris': 'France'}
```

### Inverting with repeated values
```python
# Naive inversion LOSES data: Carla is overwritten by Elena (both 88)
{v: k for k, v in scores.items()}
# → {91: 'Ana', 74: 'Ben', 88: 'Elena', 62: 'Diego'}

# Group with if/else
by_score = {}
for name, s in scores.items():
    if s in by_score:
        by_score[s].append(name)       # list exists: append
    else:
        by_score[s] = [name]           # first time: create list

# Group with setdefault (same result, one line)
by_score = {}
for name, s in scores.items():
    by_score.setdefault(s, []).append(name)

# Both → {91: ['Ana'], 74: ['Ben'], 88: ['Carla', 'Elena'], 62: ['Diego']}
```

### Counting
```python
fruits = ["apple", "pear", "apple"]
counts = {}
for f in fruits:
    counts[f] = counts.get(f, 0) + 1
counts                                     # → {'apple': 2, 'pear': 1}
```

---

## 10. Gotchas

### Assignment is not copying
```python
a = {"Ana": 91}
b = a                  # same dict, two names
b["Ben"] = 74
a                      # → {'Ana': 91, 'Ben': 74}   a changed too!

c = a.copy()           # real (shallow) copy
c["Zoe"] = 50
a                      # → {'Ana': 91, 'Ben': 74}   a unchanged
```

### `.copy()` is shallow
```python
import copy

s1 = {"grades": [91, 85]}
s2 = s1.copy()
s2["grades"].append(78)
s1                     # → {'grades': [91, 85, 78]}   inner list is shared!

s3 = copy.deepcopy(s1)
s3["grades"].append(100)
s1                     # → {'grades': [91, 85, 78]}   unchanged
```

### `fromkeys` with a list shares ONE list
```python
d = dict.fromkeys(["Ana", "Ben"], [])
d["Ana"].append(91)
d                      # → {'Ana': [91], 'Ben': [91]}   both changed!

d = {k: [] for k in ["Ana", "Ben"]}   # fix: separate lists
d["Ana"].append(91)
d                      # → {'Ana': [91], 'Ben': []}
```

### Keys must be hashable
```python
{("Ana", "Ben"): 1}    # → {('Ana', 'Ben'): 1}   tuple OK
{["Ana", "Ben"]: 1}    # → TypeError: unhashable type: 'list'
```

### Deleting while iterating
```python
stock = {"x": 0, "y": 3}
for k in stock:
    del stock[k]
# → RuntimeError: dictionary changed size during iteration
# Fix: for k in list(stock): ...
```

### Missing nested level
```python
student["phone"]["mobile"]                     # → KeyError: 'phone'
student.get("phone", {}).get("mobile")         # → None
```

### Methods need parentheses
```python
scores.keys            # → <built-in method keys of dict object at 0x...>
scores.keys()          # → dict_keys(['Ana', 'Ben', 'Carla'])
```

### `+=` vs `=+`
```python
x = 5
x += 1                 # → 6   increment
x = 5
x =+ 1                 # → 1   just assigns +1
```

### Insertion order is preserved (Python 3.7+)
```python
d = {"b": 2, "a": 1}
d["c"] = 3
list(d)                # → ['b', 'a', 'c']   order of insertion, not alphabetical
```
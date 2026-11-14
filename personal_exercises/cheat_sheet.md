# Python Dictionaries: Quick Cheat Sheet

## Create
```python
d = {"a": 1, "b": 2}
d = dict(a=1, b=2)
d = dict([("a", 1), ("b", 2)])     # from pairs
d = dict.fromkeys(["a", "b"], 0)   # {'a': 0, 'b': 0}
d = {k: v for k, v in pairs}       # comprehension
```

## Access
```python
d["a"]              # KeyError if missing
d.get("z")          # None if missing
d.get("z", 0)       # default if missing
"a" in d            # membership checks KEYS
```

## Add / Update
```python
d["c"] = 3                    # insert or overwrite
d.update({"d": 4})            # merge in place
d.setdefault("e", [])         # set only if missing, returns value
merged = d1 | d2              # new merged dict (3.9+), d2 wins
```

## Remove
```python
del d["a"]           # KeyError if missing
d.pop("b")           # remove and return value
d.pop("z", None)     # safe pop
d.popitem()          # remove last inserted pair
d.clear()            # empty it
```

## The three views
| Method | Returns | Set ops? |
|---|---|---|
| `d.keys()` | keys | ✅ `& \| - ^` |
| `d.values()` | values | ❌ |
| `d.items()` | `(key, value)` tuples | ✅ if values are hashable |

The views are **live**: they reflect later changes to the dict.

## Iterate
```python
for k in d: ...                  # keys (default)
for v in d.values(): ...
for k, v in d.items(): ...       # unpack pairs
for k in list(d): del d[k]       # copy first if mutating
```

## Common patterns
```python
sum(d.values())                                  # total
max(d, key=d.get)                                # key with max value
max(d.items(), key=lambda kv: kv[1])             # (key, value) of max
sorted(d.items(), key=lambda kv: kv[1], reverse=True)  # sort by value
{v: k for k, v in d.items()}                     # invert (unique values)
{k: v for k, v in d.items() if v > 0}            # filter
d1.keys() & d2.keys()                            # shared keys
d.get(k, 0) + 1                                  # counting idiom
```

## Gotchas
- Keys must be **hashable** (str, int, tuple). Lists can't be keys.
- Dicts keep **insertion order** (3.7+).
- `d.copy()` is **shallow**, so nested dicts stay shared. Use `copy.deepcopy(d)` for a fully independent copy.
- Deleting from a dict while iterating over it raises `RuntimeError`.

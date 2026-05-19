'''
-------------
- Practice # 01
-------------
child1={
    "name": "zain",
    "age": 18
}
child2={
    "name": "umer",
    "Age": 23
}
myfamily={
    "child1":child1,
    "child2":child2
}

print(myfamily)


----------------
- Practice # 02
----------------
'''

family={
    "child1": {
        "name": "zain",
        "Age": 18
},
    "child2": {
        "name": "rafay",
        "Age": 17
}
}

for x,y in family.items():
    print(x)

    for z in y:
        print(z,y[z])

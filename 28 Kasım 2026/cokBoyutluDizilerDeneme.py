a = [
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
]

print(a)

for i in range(len(a)):
    print("Katman:", i + 1)
    for j in range(len(a[i])):
        print(a[i][j])
    print()
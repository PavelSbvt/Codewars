mas = [[1,2,3],[4,5,6],[7,8,9]]

for item in mas:
    for i in range(len(mas)):
        if i % 2 == 0:
            item = mas[i]
        else:
            mas[i] = mas[i].reverse()
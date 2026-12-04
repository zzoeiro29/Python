def open_or_senior(data):
    data2 = []
    for i in range(0, len(data)):
        idade = data[i][0]
        handcap = data[i][1]
        if idade >= 55 and handcap > 7:
            data2.append("Senior")
        else:
            data2.append("Open")
    return data2
print(open_or_senior([(45, 12),(55,21),(19, -2),(104, 20)]))
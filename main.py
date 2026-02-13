x = [1, 2, 5, 3, 7]
y = [2.5, 5, 12.5, 7.5, 17.5]


# y = 2x+x/2
weight = 0
epoch = 70
bias = 0
predicter = lambda num: weight * num + bias
for _ in range(1, epoch):
    for idx in range(len(x)):
        prediction = predicter(x[idx])
        weight += (y[idx] - prediction) / 10

print(weight)
print(predicter(8))
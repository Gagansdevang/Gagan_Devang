# Problem-2.py

def generate_series(a: int):
    series = []
    for i in range(a):
        series.append(2 * i + 1)  # generate odd numbers
    return series

if __name__ == "__main__":
    a = int(input("Enter a number: "))
    print(generate_series(a))

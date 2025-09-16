# Problem-3.py

def generate_series_v2(a: int):
    series = []
    for i in range(1, a + 1, 2):  # only odd numbers <= a
        series.append(i)
    return series

if __name__ == "__main__":
    a = int(input("Enter a number: "))
    print(generate_series_v2(a))

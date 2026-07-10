"""
Напиши функцію bubble_sort(numbers), яка сортує список цілих чисел за зростанням
за допомогою алгоритму Bubble Sort.
"""


def bubble_sort(numbers):
    length = len(numbers)
    for i in range(0, length):
        for j in range (0, length - i - 1):
            if numbers[j] > numbers[j + 1]:
                temp = numbers[j]
                numbers[j] = numbers[j + 1]
                numbers[j + 1]= temp
    return numbers


def selection_sort(numbers):
    n = len(numbers)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j
            temp = numbers [i]
            numbers[i] = numbers[min_index]
            numbers[min_index] = temp

            return numbers
            

def main():
    numbers = [5, 2, 9, 1, 5, 6]
    result_bubble = bubble_sort(numbers)
    result_selection = selection_sort(numbers)
    print(f"{result_bubble=}\n{result_selection=}")



if __name__ == "__main__":
    main()


#TODO: quick sort first 
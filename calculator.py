def calculate_average(marks):
    return sum(marks) / len(marks)

def main():
    marks = [80, 85, 90]
    average = calculate_average(marks)
    print("Student Average:", average)

if __name__ == "__main__":
    main()

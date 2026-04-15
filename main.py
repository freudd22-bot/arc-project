from solver import solve_task

def main():
    # مثال بسيط (يمكن استبداله ببيانات ARC الحقيقية)
    input_grid = [
        [0, 0, 1],
        [0, 1, 0],
        [1, 0, 0]
    ]

    output = solve_task(input_grid)

    print("Input:")
    for row in input_grid:
        print(row)

    print("\nOutput:")
    for row in output:
        print(row)

if __name__ == "__main__":
    main()
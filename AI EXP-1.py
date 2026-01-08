from constraint import Problem, AllDifferentConstraint

def solve_8_queens():
    problem = Problem()

    queens = range(8)
    problem.addVariables(queens, range(8))

    problem.addConstraint(AllDifferentConstraint(), queens)
    for i in queens:
        for j in queens:
            if i < j:
                problem.addConstraint(lambda x, y, i=i, j=j: abs(x - y) != abs(i - j), (i, j))

    solutions = problem.getSolutions()
    for solution in solutions:
        print("Solution:")
        for row in range(8):
            line = ""
            for col in range(8):
                if solution[col] == row:
                    line += "Q "
                else:
                    line += ". "
            print(line)
        print()

if __name__ == "__main__":
    solve_8_queens()
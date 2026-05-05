class NQueensSolver:
    def __init__(self, n):
        self.n = n
        self.solutions = []

    def solve(self):
        self.backtrack(0, [])
        return self.solutions

    def backtrack(self, row, board):
        if row == self.n:
            self.solutions.append([''.join(['Q' if i == col else '.' for i in range(self.n)]) for col in board])
            return
        for col in range(self.n):
            if self.is_safe(row, col, board):
                self.backtrack(row + 1, board + [col])

    def is_safe(self, row, col, board):
        for i in range(row):
            if board[i] == col or board[i] - i == col - row or board[i] + i == col + row:
                return False
        return True


def main():
    n = 4
    solver = NQueensSolver(n)
    solutions = solver.solve()
    for i, solution in enumerate(solutions):
        print(f"Solution {i+1}:")
        for row in solution:
            print(row)
        print()


if __name__ == "__main__":
    main()
def get_board():
    row1 = ["_", "_", "_"]
    row2 = ["_", "_", "_"]
    row3 = ["_", "_", "_"]

    board = [row1, row2, row3]
    return board


def make_user_move(board: list[list[str]]) -> None:
    get_row = int(input("Виберіть рядок (1, 2 чи 3):"))
    if get_row < 1 or get_row > 3:
        print("Неправильний номер рядка!")
        return

    get_place = int(input("Виберіть місце (1, 2 чи 3):"))
    if get_place < 1 or get_place > 3:
        print("Неправильний номер місця!")
        return

    get_symbol = input("Що ставимо? (X чи O)").lower()
    if get_symbol != "x" and get_symbol != "o":
        print("Неправильний символ!")
        return

    if board[get_row - 1][get_place - 1] != "_":
        print("Це місце зайнято!")
        return

    board[get_row - 1][get_place - 1] = get_symbol


def no_winner(board: list[list[str]]) -> bool:
    for row in board:
        if "_" in row:
            return False
    print("Нічия!")
    return True


def check_winner(board: list[list[str]]) -> bool:
    if board[0][0] == board[0][1] == board[0][2] != "_":
        print(f"Переможець --- {board[0][0]}")
        return True

    if board[1][0] == board[1][1] == board[2][2] != "_":
        print(f"Переможець --- {board[1][0]}")
        return True

    if board[2][0] == board[2][1] == board[2][2] != "_":
        print(f"Переможець --- {board[2][0]}")
        return True

    if board[0][0] == board[1][0] == board[2][0] != "_":
        print(f"Переможець --- {board[0][0]}")
        return True

    if board[0][1] == board[1][1] == board[2][1] != "_":
        print(f"Переможець --- {board[0][1]}")
        return True

    if board[0][2] == board[1][2] == board[2][2] != "_":
        print(f"Переможець --- {board[0][2]}")
        return True

    if board[0][0] == board[1][1] == board[2][2] != "_":
        print(f"Переможець --- {board[0][0]}")
        return True

    if board[0][2] == board[1][1] == board[2][0] != "_":
        print(f"Переможець --- {board[0][2]}")
        return True


def show_board(board):
    for row in board:
        print(" ".join(row))


def main():
    board = get_board()

    while True:
        show_board(board)

        make_user_move(board)

        if check_winner(board):
            show_board(board)
            break

        if no_winner(board):
            show_board(board)
            break


main()

# Перевірте будь ласка чи все ок?
# Якщо все ок, то я розпишу документацію і кину в ДЗ, можно так зробити?

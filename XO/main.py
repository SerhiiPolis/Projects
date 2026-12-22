def get_board():
    """
    Показує гравцям ігрове поле
    :return: None
    """

    row1 = ["_", "_", "_"]
    row2 = ["_", "_", "_"]
    row3 = ["_", "_", "_"]

    board = [row1, row2, row3]
    return board


def make_user_move(board: list[list[str]]) -> None:
    """
    Просить гравця зробити хід, вибрати рядок,
    місце і символ.
    Попереджає про неправильно введені номери рядка, місця
    і символа. Попереджає чи зайняте місце ходу.
    :param board:list[list[str]] -- ігрове поле
    :return:
    """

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
    """
    Попереджає гравців про нічию
    :param board: list[list[str] -- ігрове поле
    :return:
    """
    for row in board:
        if "_" in row:
            return False
    print("Нічия!")
    return True


def check_winner(board: list[list[str]]) -> bool:
    """
    Визначає всі можливі вріанти перемоги
    і виводить на екран переможця
    :param board: list[list[str]] -- ігрове поле
    :return: True -- якщо перемога
    """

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

    return False


def show_board(board: list[list[str]]):
    """
    Показує граввцям ігрове поле після кожного
    ходу гравців
    :param board: list[list[str]] -- ігрове поле
    :return:
    """

    for row in board:
        print(" ".join(row))


def main():
    """
    Основна функція яка запускає гру "Хрестики нулики"
    - Запутує гравця на якому місці і яким символом
       гравець хоче зробити хід
    - Попереджає про можливі помилки під час гри
        і про нічию
    - Визначає переможця
    :return:
    """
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

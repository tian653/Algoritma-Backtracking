import time


def print_board(board, highlight=None, highlight_char="x"):
    n = len(board)

    print("\n   " + " ".join(str(i) for i in range(n)))
    print("  +" + "--" * n + "-+")

    for i in range(n):
        row_display = []
        for j in range(n):
            if highlight == (i, j) and board[i][j] == 0:
                row_display.append(highlight_char)
            elif board[i][j] == 1:
                row_display.append("Q")
            else:
                row_display.append(".")
        print(f"{i} | " + " ".join(row_display) + " |")

    print("  +" + "--" * n + "-+")


def is_safe(board, row, col):
    n = len(board)

    # Cek baris di sebelah kiri
    for j in range(col):
        if board[row][j] == 1:
            return False

    # Cek diagonal kiri atas
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Cek diagonal kiri bawah
    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve_n_queens(board, col, delay, step_counter):
    n = len(board)

    # Jika semua kolom terisi, solusi ditemukan
    if col >= n:
        print("\nSemua queen berhasil ditempatkan. Solusi ditemukan!")
        return True

    for row in range(n):
        step_counter[0] += 1
        print(f"\nLangkah {step_counter[0]}: Coba baris {row}, kolom {col}")
        print_board(board, highlight=(row, col))
        time.sleep(delay)

        if is_safe(board, row, col):
            print("Posisi aman, queen ditempatkan.")
            board[row][col] = 1
            print_board(board)
            time.sleep(delay)

            if solve_n_queens(board, col + 1, delay, step_counter):
                return True

            # Backtracking
            step_counter[0] += 1
            print(f"\nLangkah {step_counter[0]}: Backtrack dari baris {row}, kolom {col}")
            board[row][col] = 0
            print_board(board)
            time.sleep(delay)
        else:
            print("Posisi tidak aman, coba baris berikutnya.")
            time.sleep(delay)

    print(f"\nTidak ada posisi aman di kolom {col}, kembali ke kolom sebelumnya.")
    return False


def main():
    print("=" * 55)
    print("    VISUALISASI BACKTRACKING - N QUEENS (CLI)")
    print("=" * 55)

    try:
        n_input = input("Masukkan ukuran papan / jumlah queen [default 4]: ").strip()
        n = int(n_input) if n_input else 4

        delay_input = input("Masukkan delay animasi dalam detik [default 0.5]: ").strip()
        delay = float(delay_input) if delay_input else 0.5

        if n <= 0:
            print("Ukuran papan harus lebih dari 0.")
            return

    except ValueError:
        print("Input tidak valid. Masukkan angka.")
        return

    board = [[0 for _ in range(n)] for _ in range(n)]
    step_counter = [0]

    print("\nPapan awal:")
    print_board(board)

    print("\nMulai proses backtracking...")
    result = solve_n_queens(board, 0, delay, step_counter)

    if result:
        print("\nSolusi akhir:")
        print_board(board)
    else:
        print(f"\nTidak ditemukan solusi untuk N = {n}")
        print("Catatan: N-Queens tidak memiliki solusi untuk N = 2 dan N = 3.")


if __name__ == "__main__":
    main()

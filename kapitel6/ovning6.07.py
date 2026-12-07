matrix_string = input("Mata in en matris, (separera rader med | och kolumner med komma): ")

rows_str = matrix_string.split("|")

matrix = []
for row_str in rows_str:

    row = []
    for e in row_str.split(","):
        row.append(int(e))

    matrix.append(row)

n = len(matrix)
m = len(matrix[0]) 

if n == m:
    magical = True

    diagonal_sum = 0
    row_sums = []
    column_sums = []
    for j in range(n):
        column_sums.append(0)


    for i in range(0, n):
        diagonal_sum += matrix[i][i]
        row_sums.append(sum(matrix[i]))
        col_sum = 0
        for j in range(0, n):
            column_sums[j] += matrix[i][j]


    for i in range(n):
        for j in range(n):
            if row_sums[i] != diagonal_sum \
                    or column_sums[j] != diagonal_sum \
                    or row_sums[i] != column_sums[j]:
                        break
        if not magical: break
    
    if magical:
        print("Magisk")
    else:
        print("Ej magisk")

else:
    print("Ej magisk")


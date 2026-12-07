# exempel: 1, 2, 3 | 4, 5, 6 | 7, 8, 9
matrix_string = input("Mata in en matris, (separera rader med | och kolumner med komma): ")

rows_str = matrix_string.split("|")

matrix = []
for row_str in rows_str:

    row = []
    for e in row_str.split(","):
        row.append(int(e))

    matrix.append(row)

n = len(matrix) # antalet rader
m = len(matrix[0]) # antar att resterande kolumner är lika långa

if n == m:
    symmetrisk = True
    for i in range(n):
        for j in range(m):
            if matrix[i][j] != matrix[j][i]:
                symmetrisk = False
                break # bryter från den inre loopen, andra programmeringspråk har sätt att avsluta den yttre härifrån.

        if not symmetrisk: break # bryter den yttre loopen och sparar lite datorkraft

else: 
    print("Ej symmetrisk")



total = 36

for A in range(1, 36):
    for B in range(1, 36):
        for C in range(1, 36):
            if A + B + C == total:
                if A == 2 * B or B == 2 * A or C == 2 * A or C == 2 * B:
                    if C == A:
                        print("Idades encontradas:")
                        print("Aluno A:", A)
                        print("Aluno B:", B)
                        print("Aluno C:", C)

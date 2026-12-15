Turma = ["Henrique", "Nicolas", "Lukas", "Thiago"]

cursos = set()
listacurso = ["TDS", "SER"]

for curso in listacurso:
    cursos.add(curso)

print("Cursos: ", cursos)
print()

materiasTDS = {"História", "Geografia", "Filosofia", "Inglês"}
print("Matérias iniciais: ", materiasTDS)
print()

materiasTDS.discard("História")

print("Matérias após o discard: ", materiasTDS)
print()

materiasSER = {"Biologia", "Física", "Português", "Sociologia", "Geografia"}

intercecsao = materiasTDS & materiasSER
uniao = materiasTDS | materiasSER
diferenca = materiasTDS - materiasSER

print("Matérias preferidas do TDS: ", materiasTDS)
print()
print("Matérias preferidas do SER: ", materiasSER)
print()
print("Matérias em comum: ", intercecsao)
print()
print("Matérias exclusivas do TDS: ", diferenca)
print()
print("Todas as matérias: ", uniao)
print()
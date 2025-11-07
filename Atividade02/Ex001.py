alunos_db = [
    {"matricula": "2023001", "nome": "Ana Silva", "curso": "Sistemas de Informação"},
    {"matricula": "2023002", "nome": "João Gomes", "curso": "Engenharia de Software"},
    {"matricula": "2023003", "nome": "Maria Souza", "curso": "Ciência de Dados"}
]

print("1. Sistema Simplificado de Cadastro de Alunos")
print("-" * 40)

print("- Adicionando novo aluno...")
novo_aluno = {"matricula": "2023004", "nome": "Pedro Costa", "curso": "Redes de Computadores"}
alunos_db.append(novo_aluno)
print(f"Aluno {novo_aluno['nome']} adicionado com sucesso.")

matricula_busca = "2023002"
aluno_encontrado = next((aluno for aluno in alunos_db if aluno["matricula"] == matricula_busca), None)

if aluno_encontrado:
    print(f"\nAluno encontrado (Matrícula: {matricula_busca}):")
    print(f"Nome: {aluno_encontrado['nome']}, Curso: {aluno_encontrado['curso']}")
else:
    print(f"\nAluno com matrícula {matricula_busca} não encontrado.")

matricula_update = "2023003"
for aluno in alunos_db:
    if aluno["matricula"] == matricula_update:
        aluno["curso"] = "Segurança da Informação"
        print(f"\nCurso do aluno {aluno['nome']} atualizado para: {aluno['curso']}")
        break

print("-" * 40)
print(alunos_db)
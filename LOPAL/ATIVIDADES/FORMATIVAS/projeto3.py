# Projeto de Revisão: Sistema de Empréstimo "Biblioteca Digital"
# Você foi contratado para desenvolver o módulo de validação de empréstimos de livros de uma biblioteca comunitária. O sistema precisa coletar os dados do usuário, do livro e decidir se o empréstimo será aprovado, negado ou se haverá cobrança de taxa de segurança.
# Regras de Negócio (O que o sistema deve fazer):
# 1. Classificação do Usuário: A biblioteca atende [1] Alunos e [2] Comunidade Geral.
# 2. Limite de Dias: * Alunos podem ficar com o livro por até 14 dias de graça. A Comunidade Geral pode ficar por até 7 dias de graça.
# 3. Taxa de Renovação: Se o usuário quiser ficar mais tempo do que o limite do seu perfil, será cobrada uma taxa fixa de R$ 5,00 por dia adicional.
# 4. Restrição de Categoria: Livros da categoria "Raros" não podem ser emprestados para a Comunidade Geral, apenas para Alunos.


print("==================================================")
print("Bem-vindo à Biblioteca Digital")
print("==================================================")

print("Perfil Do Usuário")
print("[1] Aluno")
print("[2] Comunidade Geral")
tipo_usuario = int(input("Informe o tipo de usuário (1 ou 2): "))

if tipo_usuario != 1 and tipo_usuario != 2:
    print("Erro: Opção de usuário inválida! O programa será encerrado.")
else:
    print("\\n--- CATEGORIA DO LIVRO ---")
    print("[1] Normal")
    print("[2] Raro")
    categoria_livro = int(input("Informe a categoria do livro (1 ou 2): "))
    if categoria_livro != 1 and categoria_livro != 2:
        print("Erro: Opção de categoria inválida! O programa será encerrado.")
    elif tipo_usuario == 2 and categoria_livro == 2:
        print("\\n==================================================")
        print("   STATUS: EMPRÉSTIMO NEGADO")
        print("   Motivo: Livros 'Raros' são exclusivos para Alunos.")
        print("==================================================")

    else:
        print("\\n--- DETALHES DO EMPRÉSTIMO ---")
        dias_desejados = int(input("Quantos dias você deseja ficar com o livro? "))

        if dias_desejados <= 0:
            print("Erro: A quantidade de dias deve ser maior que zero.")
        else:
            if tipo_usuario == 1:
                limite_gratis = 14
                perfil_str = "Aluno"
            else:
                limite_gratis = 7
                perfil_str = "Comunidade Geral"

            taxa_total = 0.0
            if dias_desejados > limite_gratis:
                dias_adicionais = dias_desejados - limite_gratis
                taxa_total = float(dias_adicionais * 5)

            print("STATUS: Empréstimo Aprovado")
            print(f"Perfil do Usuário: {perfil_str}")
            print(f"Dias Solicitados: {dias_desejados} dias")
            print(f"Dias Gratuitos Permitidos: {limite_gratis} dias")

            if taxa_total > 0:
                print(f"Dias Adicionais: {dias_adicionais} dia(s)")
                print(f"Taxa de Renovação: R$ {taxa_total:.2f}")
            else:
                print("Taxa de Renovação: R$ 0.00 (Dentro do limite gratuito)")
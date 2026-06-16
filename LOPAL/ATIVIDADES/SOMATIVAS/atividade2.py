# 1. Registro de Operador: Peça o nome do operador e o turno (A, B ou C). Exiba: "Operador [Nome] registrado no Turno [Turno]. Boa jornada!"

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Registro de Operador") 
# janela.geometry("500x200")
# janela.configure(bg="light blue")

# def janela_registro():
#     nome = nome_usuario.get()
#     turno = turno_usuario.get()

#     if nome == "" and turno == "":
#         messagebox.showwarning("Aviso ao Operador!", "Necessário registrar nome do operador e o turno!")
#     else:
#         messagebox.showinfo("Aba de Registro", f"Operador {nome} registrado no Turno {turno}. Boa Jornada!")
    
# lbl_registro = tk.Label(janela, text="Registre seu nome:")
# lbl_registro.grid(row=0, column=0, pady=10, padx=10)
# lbl_turno = tk.Label(janela, text="Registre seu turno:")
# lbl_turno.grid(row=1, column=0, pady=10, padx=10)
# btn_clique = tk.Button(janela, text="Botão de Registro", font=("Arial, 11"), bg="#000000", fg="white", command=janela_registro)
# btn_clique.grid(row=2, column=0, pady=10, padx=10)

# nome_usuario = tk.Entry(janela, font=("Arial", 14))
# nome_usuario.grid(row=0, column=1, pady=10, padx=10)
# turno_usuario = tk.Entry(janela, font=("Arial", 14))
# turno_usuario.grid(row=1, column=1, pady=10, padx=10)

# janela.mainloop()


# 2. Cálculo de Produção: Peça a quantidade de peças produzidas em 1 hora. Calcule e exiba quantas peças serão produzidas em um turno de 8 horas.

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Cálculo de Produção")
# janela.geometry("700x200")
# janela.configure(bg="#94F8FF")

# def calcular_producao():
#     pecas = int(pecas_quantidade.get())

#     if pecas == "":
#         messagebox.showwarning("Aviso", "Por favor, digite a quantidade de peças para o cálculo!")
#     else:
#         pecas = pecas * 8
#         messagebox.showinfo("Cálculo de Produção", f"Foram produzidas {pecas} peças em um turno de 8 horas!")

# lbl_quantidade = tk.Label(janela, text="Digite a quantidade de peças produzidas em 1 hora: ")
# lbl_quantidade.grid(row=0, column=0, pady=10, padx=10)
# btn_clique = tk.Button(janela, text="Cálculo Total da Produção", font=("Arial, 11"), bg="#EFF0F0", fg="black", command=calcular_producao)
# btn_clique.grid(row=1, column=0, pady=10, padx=10)

# pecas_quantidade = tk.Entry(janela, font=("Arial, 14"))
# pecas_quantidade.grid(row=0, column=1, pady=10, padx=10)

# janela.mainloop()


# 3. Conversor de Unidade: O sistema lê uma pressão em Bar. Converta para PSI (1 Bar ≈ 14.5 PSI) e exiba com duas casas decimais.

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Conversor de Umidade")
# janela.geometry("600x200")
# janela.configure(bg="#A894FF")

# def conversor_umidade():
#     conversor = float(conversor_numero.get())

#     if conversor == "":
#         messagebox.showwarning("Aviso!", "É necessário digitar a pressão em Bar para a conversão!")
#     else:
#         conversor = conversor * 14.5
#         messagebox.showinfo("Conversão de Umidade", f"A conversão da pressão Bar par PSI foi {conversor}")

# lbl_numero = tk.Label(janela, text="Digite em Bar para fazer a conversão para PSI")
# lbl_numero.grid(row=0, column=0, pady=10, padx=10)
# btn_clique = tk.Button(janela, text="Conversor de Umidade", font=("Arial, 11"), bg="#EFF0F0", fg="black", command=conversor_umidade)
# btn_clique.grid(row=1, column=0, pady=10, padx=10)

# conversor_numero = tk.Entry(janela, font=("Arial, 14"))
# conversor_numero.grid(row=0, column=1, pady=10, padx=10)

# janela.mainloop()

# 4. Média de Qualidade: Peça 3 notas de inspeção de uma peça (0 a 10). Exiba a média aritmética simples delas.

# import tkinter as tk
# from tkinter import messagebox

# def janela_bemvindo():
# nota1 = float(um_usuario.get())
# nota2 = float(dois_usuario.get())
# nota3 = float(tres_usuario.get())


# if nota1 == "" and nota2 == "" and nota3 == "":
# messagebox.showwarning("Aviso", "Por favor, digite as notas")
# else:
# try:
            
# valor_notas = nota1 + nota2 + nota3
# resultado_final = valor_notas / 3
            
# messagebox.showinfo("Bem-Vindo", f"O resultado das notas é: {resultado_final}")
# except ValueError:
# messagebox.showerror("Erro", "Por favor, digite as notas corretamente")    

# janela = tk.Tk()
# janela.title("Exemplo 2")
# janela.geometry("300x300")
# janela.configure(bg="pink")

# lbl_mensagem = tk.Label(janela, text="Digite a primeira nota de 0 a 10")
# lbl_mensagem.grid(row=0, column=0, pady=10, padx=10)
# lbl_idade = tk.Label(janela, text="Digite a segunda nota de 0 a 10")
# lbl_idade.grid(row=1, column=0, pady=10, padx=10)
# lbl_idade = tk.Label(janela, text="Digite a terceira nota de 0 a 10")
# lbl_idade.grid(row=2, column=0, pady=10, padx=10)

# um_usuario = tk.Entry(janela, font=("Arial", 12))
# um_usuario.grid(row=0, column=1, pady=10, padx=10)
# dois_usuario = tk.Entry(janela, font=("Arial", 12))
# dois_usuario.grid(row=1, column=1, pady=10, padx=10)
# tres_usuario = tk.Entry(janela, font=("Arial", 12))
# tres_usuario.grid(row=2, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Mensagem", command=janela_bemvindo)
# btn_mensagem.grid(row=3, column=0, pady=10, padx=10)

# janela.mainloop()



# 5. Termostato Inteligente: Peça a temperatura de um motor.
# ● Abaixo de 40°C: "Baixa carga".
# ● Entre 40°C e 70°C: "Normal".
# ● Acima de 70°C: "ALERTA: Resfriamento Ativado!".

# import tkinter as tk
# from tkinter import messagebox



# def termostato_inteligentee():
#     temperatura = float(termostato_inteligente.get())

#     if temperatura < 40:
#         messagebox.showwarning("Aviso!", "Baixa carga!")
#     if temperatura <=70:
#         messagebox.showwarning("Aviso!", "Normal")
#     elif temperatura > 70:
#         messagebox.showwarning("Aviso!", "ALERTA: Resfriamento Ativado!")
#     else:
#         messagebox.showinfo("Bem-Vindo", "Por favor insira a temperatura do motor!")

# janela = tk.Tk()
# janela.title("Termostato Inteligente!")
# janela.geometry("500x200")
# janela.configure(bg="light pink")

# lbl_mensagem = tk.Label(janela, text="Digite a temperatura do motor", font=("Arial", 12))
# lbl_mensagem.grid(row=0, column=0, pady=10, padx=10)

# termostato_inteligente = tk.Entry(janela, font=("Arial", 12))
# termostato_inteligente.grid(row=0, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Aperte", command=termostato_inteligentee)
# btn_mensagem.grid(row=1, column=0, pady=10, padx=10)

# janela.mainloop()


# 6. Classificador de Lotes: O usuário insere o código do produto. Se começar com "A", exiba "Alimentos". Se "E", "Eletrônicos". Para qualquer outro, "Desconhecido".

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Classificador de Lotes!")
# janela.geometry("500x200")
# janela.configure(bg="light blue")

# def classificador_lotee():
#     classficador = classificador_lote.get()

#     if classficador == "A":
#         messagebox.showinfo("Letra A!", "Alimentos!")
#     elif classficador == "E":
#         messagebox.showinfo("Letra E!", "Eletrônicos")
#     elif classficador != "A" and "E":
#         messagebox.showwarning ("Aviso!", "Desconhecido!")
#     else:
#         messagebox.showwarning("Aviso!", "Por favor, digite a letra desejada!")


# lbl_mensagem = tk.Label(janela, text="Digite uma letra:", font=("Arial", 12))
# lbl_mensagem.grid(row=0, column=0, pady=10, padx=10)

# classificador_lote = tk.Entry(janela, font=("Arial", 12))
# classificador_lote.grid(row=0, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Exibição", command=classificador_lotee)
# btn_mensagem.grid(row=1, column=1, pady=10, padx=10)   


# janela.mainloop()


# 7. Segurança de Operação: A máquina só liga se o sensor_porta == "fechada" E o botao_emergencia == "desligado". Peça esses dois inputs e diga se a máquina pode iniciar.

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Segurança de Operação!")
# janela.geometry("500x200")
# janela.configure(bg="light green")

# def seguranca_operacao():
#     sensor_porta = ent_sensor_porta.get()
#     botao_emergencia = ent_botao_emergencia.get()

#     if sensor_porta and botao_emergencia == "fechada" and "desligado":
#         messagebox.showinfo("Aviso!", "A máquina está pronta para funcionar!")
#     if sensor_porta and botao_emergencia != "fechada" and "desligado":
#         messagebox.showwarning("Aviso!", "A máquina não está em condições de funcionamento!")
#     else:
#         messagebox.showwarning("Aviso!", "Por favor, insira a condição do sensor e do botão para a liberação da máquina")

# lbl_sensor = tk.Label(janela, text="Digite a condição do sensor: ")
# lbl_sensor.grid(row=1, column=0, pady=10, padx=10)
# lbl_botao = tk.Label(janela, text="Digite a condição do botão:")
# lbl_botao.grid(row=0, column=0, pady=10, padx=10)

# ent_sensor_porta = tk.Entry(janela, font=("Times New Roman", 11))
# ent_sensor_porta.grid(row=0, column=1, pady=10, padx=10)
# ent_botao_emergencia = tk.Entry(janela, font=("Times New Roman", 11))
# ent_botao_emergencia.grid(row=1, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Aperte para Liberação", command=seguranca_operacao)
# btn_mensagem.grid(row=2, column=1, pady=10, padx=10)


# janela.mainloop()

# 8. Cálculo de Descarte: Peça o total de peças produzidas e o total de defeituosas. Se o descarte for maior que 5% do total, exiba "Revisar Processo", caso contrário, "Processo Otimizado".

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Cáculo de Descarte!")
# janela.geometry("500x200")
# janela.configure(bg="light purple")

# def calculo_descarte():
#     totaldescarte = int(pecas_defeituosas.get())
    
#     if totaldescarte >5%:
#         messagebox.showwarning("Aviso!", "Revisar Processo!")
#     if totaldescarte < 5%:
#         messagebox.info("Aviso!", "Processo Otimizado")
#     else:
#         messagebox.showwarning("Aviso!", "Por Favor, digite o total!")

# lbl_pecas = tk.Label(janela, text="Digite o total de peças defeituosas em porcentagem:")
# lbl_pecas.grid(row=1, column=0, pady=10, padx=10)        

# pecas_defeituosas = tk.Entry(janela, font=("Times New Roman", 11))
# pecas_defeituosas.grid(row=0, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Aperte para Liberação", command=calculo_descarte)
# btn_mensagem.grid(row=2, column=1, pady=10, padx=10)

# janela.mainloop()


# 9. Validação de Medida: Uma peça deve ter entre 9.8mm e 10.2mm. Peça a medida e diga se está dentro da tolerância, acima ou abaixo.

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Validação de Medida!")
# janela.geometry("500x200")
# janela.configure(bg="purple")

# def validacao_medida():
#     medida = float(validacao_med.get())

#     if medida > 10.2:
#         messagebox.showwarning("Cuidado!", "A peça está acima da tolerância!")
#     elif medida < 9.8:
#        messagebox.showwarning("Cuidado!", "A peça abaixo da tolerância!") 
#     else:
#         messagebox.showinfo("Aviso!", "Por favro, insira o tamanho da peça!")

# lbl_pecas = tk.Label(janela, text="Digite o tamanho da peça:")
# lbl_pecas.grid(row=0, column=0, pady=10, padx=10)        

# validacao_med = tk.Entry(janela, font=("Times New Roman", 11))
# validacao_med.grid(row=0, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Validação de Medida", command=validacao_medida)
# btn_mensagem.grid(row=2, column=1, pady=10, padx=10)

# janela.mainloop()

# 10.Contagem Regressiva de Setup: Use um for para fazer uma contagem regressiva de 10 até 1 para o início de uma prensa, e finalize com "Prensa Ativada!".

# import tkinter as tk
# from tkinter import messagebox

# janela = tk.Tk()
# janela.title("Contagem Regressiva de Setup!")
# janela.geometry("500x200")
# janela.configure(bg="dark blue")

# def contagem_regressiva():
#     contagem = int(contagem_setup.get())
    
#     contagem = [1,10]
#     for contagem in range:
#         if contagem == "":
#             messagebox.showinfo("Contagem Regrassiva!", "Prensa Ativada!")
#         else:
#             messagebox.showwarning("Aviso!", "Ative a contagem regressiva para ativar a prensa!")
            
    
# lbl_regressiva = tk.Label(janela, text="Aperte o botão para começar a contagem!")
# lbl_regressiva.grid(row=0, column=0, pady=10, padx=10)        

# contagem_setup = tk.Entry(janela, font=("Times New Roman", 11))
# contagem_setup.grid(row=0, column=1, pady=10, padx=10)

# btn_mensagem = tk.Button(janela, text="Contagem Regressiva", command=contagem_regressiva)
# btn_mensagem.grid(row=2, column=1, pady=10, padx=10)  


# janela.mainloop()
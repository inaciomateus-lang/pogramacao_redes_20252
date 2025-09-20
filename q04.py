import datetime
lista_endereco = []

while True:
    endereco_ip = input("Digete um enderço IP: ")
    if endereco_ip.lower() == "fim":
        break
    lista_endereco.append(endereco_ip)

hora_agora = datetime.datetime.now() 
data_hora_rormatada = hora_agora.strftime("%d_/%m_/%Y %H_%M_%S")

abrir_arquivo = open(f"C:\\temp\\{data_hora_rormatada}.txt","w")
for endereco_ip in lista_endereco:
    print(endereco_ip)
    abrir_arquivo.write(f"{endereco_ip}\n")    

abrir_arquivo.close()

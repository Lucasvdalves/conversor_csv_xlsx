import pandas as pd

caminho_arquivo_csv = r"xpto"
caminho_saida_xlsx = r"xpto"

df = pd.read_csv(caminho_arquivo_csv, encoding='latin1', sep=';')

df.columns = [
    "Nome", "Qualificação", "Funil de Vendas", "Etapa", "Estado", "Motivo de Perda",
    "Valor Único", "Valor Recorrente", "Pausada", "Data de Criação", "Hora de Criação",
    "Data do Primeiro Contato", "Hora do Primeiro Contato", "Data do Último Contato",
    "Hora do Último Contato", "Fonte", "Campanha", "Responsável", "Tipo de Plano",
    "Contatos", "Email", "Telefone", "Responsável 2", "Status"
]

def corrigir_texto(valor):
    if isinstance(valor, str):
        try:
            return valor.encode('latin1').decode('utf-8')
        except:
            return valor  
    return valor

df_corrigido = df.applymap(corrigir_texto)

df_corrigido.to_excel(caminho_saida_xlsx, index=False)

print(" Dados e colunas corrigidos com sucesso!")
print(f" Arquivo salvo em: {caminho_saida_xlsx}")

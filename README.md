#  Conversor de CSV para XLSX com Correção de Caracteres

Este projeto simples e eficaz transforma um arquivo CSV em um arquivo XLSX, corrigindo automaticamente problemas de codificação de caracteres ao longo do processo. Perfeito para quem lida com dados que vêm com codificação `latin1` e precisam ser convertidos para `UTF-8` em planilhas Excel.

## Funcionalidades

  * **Leitura de Arquivo CSV**: Lê dados de um arquivo CSV, mesmo que a codificação seja `latin1` e o separador seja `;`.
  * **Renomeação de Colunas**: Define nomes de colunas mais claros e amigáveis para uma melhor visualização.
  * **Correção de Codificação**: Detecta e corrige automaticamente caracteres especiais problemáticos, garantindo que o texto seja exibido corretamente em UTF-8.
  * **Conversão para XLSX**: Salva o DataFrame processado em um novo arquivo no formato Excel (XLSX).

-----

## Tecnologias Utilizadas

  * **Python**: A base de todo o projeto.
  * **Pandas**: A biblioteca mais poderosa para manipulação e análise de dados em Python, usada para ler, processar e salvar os arquivos.

-----

## Como Usar

### Pré-requisitos

Certifique-se de que o **Python** e a biblioteca **Pandas** estão instalados. Se não estiverem, você pode instalá-los facilmente com `pip`:

```sh
pip install pandas openpyxl
```

### Configuração

1.  **Ajuste os caminhos**: No código, edite as variáveis `caminho_arquivo_csv` e `caminho_saida_xlsx` para os caminhos de entrada e saída desejados.

<!-- end list -->

```python
caminho_arquivo_csv = r"caminho/para/seu/arquivo.csv"
caminho_saida_xlsx = r"caminho/para/o/arquivo_saida.xlsx"
```

### Execução

Basta rodar o script diretamente no terminal:

```sh
python nome_do_seu_arquivo.py
```

Ao final da execução, você verá uma mensagem de sucesso no terminal e o arquivo `.xlsx` corrigido será salvo no caminho especificado.

-----

## ✍️ Licença

Este projeto está sob a licença **MIT**. Sinta-se à vontade para usar, modificar e distribuir o código como quiser.

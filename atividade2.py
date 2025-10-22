import psycopg # Importa a biblioteca 'psycopg' para conexão e operação com bancos de dados PostgreSQL.
import os      # Importa a biblioteca 'os' para interagir com o sistema operacional, como acessar variáveis de ambiente.

# 1. Definir a Query SQL (Clientes que não fizeram nenhum pedido)
SQL_QUERY = """
SELECT
    customer_id, # Coluna com o identificador único do cliente.
    company_name, # Coluna com o nome da empresa do cliente.
    contact_name, # Coluna com o nome da pessoa de contato.
    contact_title, # Coluna com o cargo da pessoa de contato.
    address, # Coluna com o endereço do cliente.
    city, # Coluna com a cidade do cliente.
    region, # Coluna com a região/estado do cliente.
    postal_code, # Coluna com o código postal do cliente.
    country, # Coluna com o país do cliente.
    phone, # Coluna com o telefone do cliente.
    fax # Coluna com o fax do cliente.
FROM
    customers # Seleciona os dados da tabela 'customers'.
WHERE
    customer_id NOT IN ( # Filtra os clientes cujo ID não está presente no resultado da subconsulta.
        SELECT DISTINCT customer_id FROM orders # Subconsulta: Seleciona todos os IDs de clientes distintos que possuem pedidos na tabela 'orders'.
    ) # A condição busca clientes que não têm pedidos associados.
ORDER BY customer_id; # Ordena o resultado final pelo ID do cliente.
"""

def get_db_connection():
    """Cria e retorna o objeto de conexão com o banco de dados."""
    # As variáveis de ambiente são definidas no docker-compose.yml
    conn_info = {
        "host": os.environ.get("PGHOST"),      # Obtém o endereço do servidor de banco de dados (host) da variável de ambiente.
        "database": os.environ.get("PGDATABASE"), # Obtém o nome do banco de dados da variável de ambiente.
        "user": os.environ.get("PGUSER"),      # Obtém o nome de usuário para a conexão do banco de dados.
        "password": os.environ.get("PGPASSWORD"), # Obtém a senha de usuário para a conexão do banco de dados.
        "port": os.environ.get("PGPORT"),      # Obtém a porta do servidor de banco de dados.
    }
    
    # Conecta usando as informações do ambiente
    return psycopg.connect(**conn_info) # Tenta estabelecer e retorna o objeto de conexão com o PostgreSQL usando as informações do dicionário.

def fetch_data():
    """Conecta ao BD, executa a query e retorna o cabeçalho e as linhas."""
    
    conn = None # Inicializa a variável 'conn' (conexão) como nula.
    try:
        # 1. Obter a conexão
        conn = get_db_connection() # Chama a função para obter o objeto de conexão.
        
        # 2. Criar um cursor
        with conn.cursor() as cur: # Cria um objeto cursor a partir da conexão para executar comandos SQL; o 'with' garante que o cursor seja fechado automaticamente.
            
            # 3. Executar a query
            cur.execute(SQL_QUERY) # Executa a query SQL definida em SQL_QUERY.
            
            # 4. Obter as linhas de resultado
            rows = cur.fetchall() # Busca todas as linhas de resultado retornadas pela query e armazena em 'rows'.
            
            # 5. Obter o cabeçalho (nomes das colunas)
            headers = [desc[0] for desc in cur.description] # Cria uma lista de nomes de colunas (índice 0 de cada tupla em cur.description).
            
            return headers, rows # Retorna a lista de cabeçalhos e a lista de linhas de dados.
            
    except psycopg.Error as e: # Captura exceções específicas da biblioteca psycopg (erros de banco de dados ou conexão).
        print(f"Erro ao conectar ou executar a query no BD: {e}") # Imprime a mensagem de erro.
        return [], [] # Retorna listas vazias para cabeçalhos e linhas em caso de erro.
    finally:
        # 6. Fechar a conexão
        if conn: # Verifica se a conexão foi estabelecida com sucesso (não é None).
            conn.close() # Fecha a conexão com o banco de dados para liberar recursos.

def generate_html(headers, rows, filename="clientes_sem_pedido.html"):
    """Gera um arquivo HTML com a tabela de resultados."""

    # 2. Adicionar o cabeçalho (<th>)
    for header in headers: # Itera sobre a lista de nomes de colunas.
        # Substitui "_" por " " e capitaliza a primeira letra de cada palavra (Ex: "customer_id" -> "Customer Id")
        html_content += f"                <th>{header.replace('_', ' ').title()}</th>\n" # Formata o nome da coluna para exibição e adiciona como cabeçalho de tabela (<th>).
        
    html_content += """
            </tr>
        </thead>
        <tbody>
""" # Fecha o cabeçalho da tabela e abre o corpo da tabela.
    
    # 3. Adicionar as linhas de dados (<tr> e <td>)
    for row in rows: # Itera sobre cada linha de dados retornada do banco.
        html_content += "            <tr>\n" # Inicia uma nova linha de tabela (<tr>).
        for value in row: # Itera sobre cada valor dentro da linha.
            # Garante que None (nulo) seja exibido como um campo vazio no HTML
            display_value = str(value) if value is not None else "" # Converte o valor para string ou usa uma string vazia se for None.
            html_content += f"                <td>{display_value}</td>\n" # Adiciona o valor como uma célula de dados (<td>).
        html_content += "            </tr>\n" # Fecha a linha de tabela (</tr>).
        
    html_content += """
        </tbody>
    </table>
</body>
</html>
""" # Fecha o corpo da tabela, a tabela e as tags HTML finais.

    # 4. Escrever o conteúdo no arquivo
    try:
        with open(filename, "w", encoding="utf-8") as f: # Abre o arquivo com o nome especificado em modo de escrita ('w') com codificação UTF-8.
            f.write(html_content) # Escreve todo o conteúdo HTML na memória no arquivo.
        print(f"Sucesso! Arquivo '{filename}' gerado no diretório workspace.") # Informa o sucesso da geração do arquivo.
    except Exception as e: # Captura qualquer exceção genérica que possa ocorrer durante a escrita do arquivo.
        print(f"Erro ao gerar o arquivo HTML: {e}") # Imprime a mensagem de erro de escrita de arquivo.


    if __name__ == "__main__": # Bloco de execução principal: O código dentro deste bloco será executado apenas se o script for rodado diretamente (não importado).
        print("Iniciando a busca por clientes sem pedido...") # Mensagem de status inicial.
    
    # 1. Obter os dados do banco
    headers, rows = fetch_data() # Chama a função para buscar os dados, que retorna cabeçalhos e linhas.
    
    if rows: # Verifica se a lista de linhas ('rows') não está vazia (clientes encontrados).
        print(f"Encontrados {len(rows)} clientes sem pedido.") # Informa a quantidade de clientes encontrados.
        # 2. Gerar o arquivo HTML
        generate_html(headers, rows) # Chama a função para criar o arquivo HTML com os dados.
    elif headers: # Se não houver linhas, mas houver cabeçalhos (a query rodou, mas retornou zero resultados).
        print("A query executou com sucesso, mas não encontrou clientes sem pedido.") # Mensagem de que não há clientes na condição.
    else: # Se nem linhas nem cabeçalhos foram retornados (indica erro de conexão ou execução).
        print("Não foi possível obter os dados (verifique a conexão e as variáveis de ambiente).") # Mensagem de falha na obtenção dos dados.
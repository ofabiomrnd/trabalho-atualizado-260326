import mysql.connector

class FinanceModel:
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'user': 'root',
            'password': '',
            'database': 'sistema_estoque'
        }

    def executar_query(self, sql, params=()):
        conn = mysql.connector.connect(**self.config)
        cursor = conn.cursor()
        cursor.execute(sql, params)
        res = cursor.fetchall() if cursor.description else []
        conn.commit()
        cursor.close()
        conn.close()
        return res

    # ================= ESTOQUE =================
    def get_estoque(self):
    # Esta busca traz o ID, Modelo, Cor e o Nome do Tamanho (ex: G, M, P)
        return self.executar_query('''
        SELECT e.id, e.modelo, e.cor, t.nome, e.quantidade 
        FROM estoque e 
        LEFT JOIN tamanhos t ON e.tamanho_id = t.id
    ''')

    def add_produto(self, modelo, cor, id_tamanho, qtd):
        existe = self.executar_query(
            "SELECT id, quantidade FROM estoque WHERE modelo=%s AND cor=%s AND tamanho_id=%s",
            (modelo, cor, id_tamanho)
        )
        if existe:
            self.executar_query(
                "UPDATE estoque SET quantidade=quantidade+%s WHERE id=%s",
                (qtd, existe[0][0])
            )
        else:
            self.executar_query(
                "INSERT INTO estoque (modelo, cor, tamanho_id, quantidade) VALUES (%s,%s,%s,%s)",
                (modelo, cor, id_tamanho, qtd)
            )

    # ================= FORNECEDORES =================
    def get_fornecedores(self):
        return self.executar_query("SELECT * FROM fornecedores")

    def add_fornecedor(self, nome):
        self.executar_query("INSERT INTO fornecedores (nome) VALUES (%s)", (nome,))

    # No model.py, altere para aceitar o tamanho_id:
    def add_ordem_corte(self, id_fornecedor, modelo, cor, id_tamanho, qtd):
        self.executar_query('''
            INSERT INTO ordens_corte 
            (fornecedor_id, modelo, cor, tamanho_id, quantidade, status, localizacao) 
            VALUES (%s, %s, %s, %s, %s, 'A fazer', 'Na Empresa')
        ''', (id_fornecedor, modelo, cor, id_tamanho, qtd))
        
    def get_afazeres(self):
        return self.executar_query('''
            SELECT 
                o.id, f.nome, o.modelo, o.cor, 
                o.quantidade, o.status 
            FROM ordens_corte o 
            JOIN fornecedores f ON o.fornecedor_id = f.id
            WHERE o.status = 'A fazer'
            ORDER BY o.id ASC
        ''')

    def get_em_producao(self):
        return self.executar_query('''
            SELECT 
                o.id, f.nome, o.modelo, o.cor, 
                o.quantidade, o.status, 
                o.localizacao, o.data_criacao 
            FROM ordens_corte o 
            JOIN fornecedores f ON o.fornecedor_id = f.id
            WHERE o.status != 'A fazer' AND o.status != 'Concluído'
            ORDER BY o.id DESC
        ''')

    def atualizar_corte_estagio(self, id_ordem, novo_status, nova_localizacao):
        self.executar_query(
            'UPDATE ordens_corte SET status=%s, localizacao=%s WHERE id=%s',
            (novo_status, nova_localizacao, id_ordem)
        )

    # ================= VENDAS =================
    def realizar_venda_carrinho(self, id_cliente, id_vendedor, itens):
        conn = mysql.connector.connect(**self.config)
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO vendas (cliente_id, vendedor_id) VALUES (%s, %s)",
                (id_cliente, id_vendedor)
            )
            venda_id = cursor.lastrowid

            for item in itens:
                cursor.execute(
                    "INSERT INTO itens_venda (venda_id, produto_id, quantidade) VALUES (%s, %s, %s)",
                    (venda_id, item['id'], item['qtd'])
                )

                cursor.execute(
                    "UPDATE estoque SET quantidade = quantidade - %s WHERE id = %s",
                    (item['qtd'], item['id'])
                )

            conn.commit()
            return True

        except Exception as e:
            print("Erro:", e)
            conn.rollback()
            return False

        finally:
            cursor.close()
            conn.close()

    def get_vendas(self):
        return self.executar_query('''
            SELECT 
                v.id,
                GROUP_CONCAT(CONCAT(e.modelo, ' ', e.cor, ' (', iv.quantidade, ')') SEPARATOR ', ') AS produtos,
                cl.nome,
                ven.nome,
                v.id
            FROM vendas v 
            JOIN itens_venda iv ON v.id = iv.venda_id
            JOIN estoque e ON iv.produto_id = e.id 
            JOIN clientes cl ON v.cliente_id = cl.id 
            JOIN vendedores ven ON v.vendedor_id = ven.id 
            GROUP BY v.id 
            ORDER BY v.id DESC
        ''')

    # ================= OUTROS =================
    def get_tamanhos(self): return self.executar_query("SELECT * FROM tamanhos")
    def get_clientes(self): return self.executar_query("SELECT * FROM clientes")
    def get_vendedores(self): return self.executar_query("SELECT * FROM vendedores")

    def add_tamanho(self, n): self.executar_query("INSERT INTO tamanhos (nome) VALUES (%s)", (n,))
    def add_cliente(self, n, c): self.executar_query("INSERT INTO clientes (nome, cpf) VALUES (%s,%s)", (n, c))
    def add_vendedor(self, n): self.executar_query("INSERT INTO vendedores (nome) VALUES (%s)", (n,))
    def deletar(self, tabela, id_reg): self.executar_query(f"DELETE FROM {tabela} WHERE id = %s", (id_reg,))
    
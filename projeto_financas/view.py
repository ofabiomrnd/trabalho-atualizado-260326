import tkinter as tk
from tkinter import ttk

class FinanceView(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Estoque")
        self.geometry("1200x700")

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True)

        # ================= ESTOQUE =================
        tab1 = tk.Frame(self.tabs)
        self.tabs.add(tab1, text="Estoque")

        tk.Label(tab1, text="Modelo:").pack()
        self.e_modelo = tk.Entry(tab1); self.e_modelo.pack()
        
        tk.Label(tab1, text="Cor:").pack()
        self.e_cor = tk.Entry(tab1); self.e_cor.pack()
        
        tk.Label(tab1, text="Quantidade:").pack()
        self.e_quantidade = tk.Entry(tab1); self.e_quantidade.pack()

        tk.Label(tab1, text="Tamanho:").pack()
        self.cb_tamanhos = ttk.Combobox(tab1); self.cb_tamanhos.pack()

        self.btn_add_produto = tk.Button(tab1, text="Adicionar Produto"); self.btn_add_produto.pack()
        self.btn_del_produto = tk.Button(tab1, text="Excluir Produto"); self.btn_del_produto.pack()

        self.tab_estoque = ttk.Treeview(tab1, columns=("ID","Modelo","Cor","Tamanho","Qtd"), show="headings")
        for col in ("ID","Modelo","Cor","Tamanho","Qtd"):
            self.tab_estoque.heading(col, text=col)
        self.tab_estoque.pack(fill="both", expand=True)

        # ================= TAMANHOS =================
        tab2 = tk.Frame(self.tabs)
        self.tabs.add(tab2, text="Tamanhos")

        tk.Label(tab2, text="Nome do Tamanho:").pack()
        self.e_nome_tamanho = tk.Entry(tab2); self.e_nome_tamanho.pack()
        self.btn_add_tamanho = tk.Button(tab2, text="Adicionar Tamanho"); self.btn_add_tamanho.pack()

        self.tab_tamanhos = ttk.Treeview(tab2, columns=("ID","Nome"), show="headings")
        self.tab_tamanhos.heading("ID", text="ID")
        self.tab_tamanhos.heading("Nome", text="Nome")
        self.tab_tamanhos.pack(fill="both", expand=True)

        # ================= CLIENTES =================
        tab3 = tk.Frame(self.tabs)
        self.tabs.add(tab3, text="Clientes")

        tk.Label(tab3, text="Nome do Cliente:").pack()
        self.e_nome_cliente = tk.Entry(tab3); self.e_nome_cliente.pack()
        
        tk.Label(tab3, text="CPF:").pack()
        self.e_cpf_cliente = tk.Entry(tab3); self.e_cpf_cliente.pack()
        self.btn_add_cliente = tk.Button(tab3, text="Adicionar Cliente"); self.btn_add_cliente.pack()

        self.tab_clientes = ttk.Treeview(tab3, columns=("ID","Nome","CPF"), show="headings")
        for col in ("ID","Nome","CPF"):
            self.tab_clientes.heading(col, text=col)
        self.tab_clientes.pack(fill="both", expand=True)

        # ================= VENDEDORES =================
        tab4 = tk.Frame(self.tabs)
        self.tabs.add(tab4, text="Vendedores")

        tk.Label(tab4, text="Nome do Vendedor:").pack()
        self.e_nome_vendedor = tk.Entry(tab4); self.e_nome_vendedor.pack()
        self.btn_add_vendedor = tk.Button(tab4, text="Adicionar Vendedor"); self.btn_add_vendedor.pack()

        self.tab_vendedores = ttk.Treeview(tab4, columns=("ID","Nome"), show="headings")
        for col in ("ID","Nome"):
            self.tab_vendedores.heading(col, text=col)
        self.tab_vendedores.pack(fill="both", expand=True)

        # ================= FORNECEDORES =================
        tab5 = tk.Frame(self.tabs)
        self.tabs.add(tab5, text="Fornecedores")

        tk.Label(tab5, text="Nome do Fornecedor:").pack()
        self.e_nome_fornecedor = tk.Entry(tab5); self.e_nome_fornecedor.pack()
        self.btn_add_fornecedor = tk.Button(tab5, text="Adicionar Fornecedor"); self.btn_add_fornecedor.pack()

        self.tab_fornecedores = ttk.Treeview(tab5, columns=("ID","Nome"), show="headings")
        for col in ("ID","Nome"):
            self.tab_fornecedores.heading(col, text=col)
        self.tab_fornecedores.pack(fill="both", expand=True)

        # ================= VENDAS (ATUALIZADO) =================
        tab6 = tk.Frame(self.tabs)
        self.tabs.add(tab6, text="Vendas")

        tk.Label(tab6, text="Modelo:").pack()
        self.cb_venda_modelo = ttk.Combobox(tab6); self.cb_venda_modelo.pack()
        
        tk.Label(tab6, text="Cor:").pack()
        self.cb_venda_cor = ttk.Combobox(tab6); self.cb_venda_cor.pack()
        
        tk.Label(tab6, text="Tamanho:").pack()
        self.cb_venda_tamanho = ttk.Combobox(tab6); self.cb_venda_tamanho.pack()
        
        tk.Label(tab6, text="Quantidade:").pack()
        self.e_qtd_venda = tk.Entry(tab6); self.e_qtd_venda.pack()
        self.btn_add_item = tk.Button(tab6, text="Adicionar ao Carrinho"); self.btn_add_item.pack()

        tk.Label(tab6, text="Selecionar Cliente:").pack()
        self.cb_venda_cliente = ttk.Combobox(tab6); self.cb_venda_cliente.pack()
        
        tk.Label(tab6, text="Selecionar Vendedor:").pack()
        self.cb_venda_vendedor = ttk.Combobox(tab6); self.cb_venda_vendedor.pack()
        self.btn_concluir = tk.Button(tab6, text="Finalizar Venda"); self.btn_concluir.pack()

        self.tab_carrinho = ttk.Treeview(tab6, columns=("ID","Descrição","Qtd"), show="headings")
        for col in ("ID","Descrição","Qtd"):
            self.tab_carrinho.heading(col, text=col)
        self.tab_carrinho.pack(fill="both", expand=True)

        self.tab_vendas = ttk.Treeview(tab6, columns=("ID","Produtos","Cliente","Vendedor","Data"), show="headings")
        for col in ("ID","Produtos","Cliente","Vendedor","Data"):
            self.tab_vendas.heading(col, text=col)
        self.tab_vendas.pack(fill="both", expand=True)

        # ================= CORTE =================
        tab7 = tk.Frame(self.tabs)
        self.tabs.add(tab7, text="Corte")

        tk.Label(tab7, text="Modelo:").pack()
        self.e_corte_modelo = tk.Entry(tab7); self.e_corte_modelo.pack()
        
        tk.Label(tab7, text="Cor:").pack()
        self.e_corte_cor = tk.Entry(tab7); self.e_corte_cor.pack()
        
        tk.Label(tab7, text="Tamanho:").pack()
        self.cb_corte_tamanho = ttk.Combobox(tab7); self.cb_corte_tamanho.pack()
        
        tk.Label(tab7, text="Quantidade:").pack()
        self.e_corte_qtd = tk.Entry(tab7); self.e_corte_qtd.pack()

        self.btn_add_ao_lote = tk.Button(tab7, text="Adicionar ao Lote"); self.btn_add_ao_lote.pack()

        tk.Label(tab7, text="Fornecedor:").pack()
        self.cb_corte_fornecedor = ttk.Combobox(tab7); self.cb_corte_fornecedor.pack()
        self.btn_lancar_corte = tk.Button(tab7, text="Enviar Lote"); self.btn_lancar_corte.pack()

        self.tab_lote_temp = ttk.Treeview(tab7, columns=("Modelo","Cor","Tamanho","Qtd"), show="headings")
        for col in ("Modelo","Cor","Tamanho","Qtd"):
            self.tab_lote_temp.heading(col, text=col)
        self.tab_lote_temp.pack(fill="both", expand=True)

        self.tab_afazeres = ttk.Treeview(tab7, columns=("ID","Fornecedor","Modelo","Cor","Tamanho","Qtd","Status"), show="headings")
        for col in ("ID","Fornecedor","Modelo","Cor","Tamanho","Qtd","Status"):
            self.tab_afazeres.heading(col, text=col)
        self.tab_afazeres.pack(fill="both", expand=True)

        self.btn_iniciar_corte = tk.Button(tab7, text="Iniciar Corte"); self.btn_iniciar_corte.pack()

        self.tab_ordens_corte = ttk.Treeview(tab7, columns=("ID","Fornecedor","Modelo","Cor","Tamanho","Qtd","Status","Local","Data"), show="headings")
        for col in ("ID","Fornecedor","Modelo","Cor","Tamanho","Qtd","Status","Local","Data"):
            self.tab_ordens_corte.heading(col, text=col)
        self.tab_ordens_corte.pack(fill="both", expand=True)

        self.btn_enviar_costura = tk.Button(tab7, text="Enviar Costura"); self.btn_enviar_costura.pack()
        self.btn_concluir_corte = tk.Button(tab7, text="Concluir Corte"); self.btn_concluir_corte.pack()


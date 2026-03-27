from tkinter import messagebox

class FinanceController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        self.carrinho = []
        self.lote_corte = []

        # 🔗 liga botões
        self.view.btn_add_produto.config(command=self.save_produto)
        self.view.btn_del_produto.config(command=self.excluir_produto)
        self.view.btn_add_tamanho.config(command=self.save_tamanho)
        self.view.btn_add_cliente.config(command=self.save_cliente)
        self.view.btn_add_vendedor.config(command=self.save_vendedor)
        self.view.btn_add_item.config(command=self.add_ao_carrinho)
        self.view.btn_concluir.config(command=self.finalizar)
        self.view.btn_add_fornecedor.config(command=self.save_fornecedor)
        self.view.btn_iniciar_corte.config(command=self.iniciar_corte)
        self.view.btn_enviar_costura.config(command=self.despachar_costura)
        self.view.btn_concluir_corte.config(command=self.concluir_corte)
        self.view.btn_add_ao_lote.config(command=self.adicionar_ao_lote_temp)
        self.view.btn_lancar_corte.config(command=self.lancar_lote_no_banco)

        self.refresh_all()

    # ================= LOTE =================
    def adicionar_ao_lote_temp(self):
        m = self.view.e_corte_modelo.get()
        c = self.view.e_corte_cor.get()
        t = self.view.cb_corte_tamanho.get()
        q = self.view.e_corte_qtd.get()

        if m and c and t and q:
            item = (m, c, t, int(q))
            self.lote_corte.append(item)
            self.view.tab_lote_temp.insert("", "end", values=item)
            self.view.e_corte_modelo.delete(0, 'end')
            self.view.e_corte_qtd.delete(0, 'end')
        else:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")

    def lancar_lote_no_banco(self):
        f = self.view.cb_corte_fornecedor.get()
        if not f or not self.lote_corte:
            return messagebox.showwarning("Erro", "Faltam itens ou oficina!")

        id_f = f.split(" - ")[0]
        for item in self.lote_corte:
            self.model.add_ordem_corte(id_f, item[0], item[1], item[2], item[3])

        self.lote_corte = []
        for i in self.view.tab_lote_temp.get_children():
            self.view.tab_lote_temp.delete(i)

        self.refresh_all()
        messagebox.showinfo("Sucesso", "Lote enviado!")

    # ================= CORTE =================
    def iniciar_corte(self):
        sel = self.view.tab_afazeres.selection()
        if sel:
            id_o = self.view.tab_afazeres.item(sel)['values'][0]
            self.model.atualizar_corte_estagio(id_o, "Cortando", "Na Empresa")
            self.refresh_all()

    def despachar_costura(self):
        sel = self.view.tab_ordens_corte.selection()
        if sel:
            id_o = self.view.tab_ordens_corte.item(sel)['values'][0]
            self.model.atualizar_corte_estagio(id_o, "Em andamento", "Na Costura")
            self.refresh_all()

    def concluir_corte(self):
        sel = self.view.tab_ordens_corte.selection()
        if sel:
            id_o = self.view.tab_ordens_corte.item(sel)['values'][0]
            self.model.atualizar_corte_estagio(id_o, "Concluído", "Pronto p/ Estoque")
            self.refresh_all()

    # ================= VENDAS (ATUALIZADO) =================
    def add_ao_carrinho(self):
        try:
            m = self.view.cb_venda_modelo.get()
            c = self.view.cb_venda_cor.get()
            t = self.view.cb_venda_tamanho.get()
            qtd = self.view.e_qtd_venda.get()

            if m and c and t and qtd:
                # Busca no estoque o ID que bate com Modelo, Cor e Tamanho
                estoque = self.model.get_estoque()
                produto_encontrado = None
                for p in estoque:
                    if str(p[1]) == m and str(p[2]) == c and str(p[3]) == t:
                        produto_encontrado = p
                        break
                
                if produto_encontrado:
                    p_id = produto_encontrado[0]
                    p_desc = f"{m} ({c}) [{t}]"
                    self.carrinho.append({'id': p_id, 'nome': p_desc, 'qtd': int(qtd)})

                    self.update_tab(
                        self.view.tab_carrinho,
                        [(i['id'], i['nome'], i['qtd']) for i in self.carrinho]
                    )
                    self.view.e_qtd_venda.delete(0, 'end')
                else:
                    messagebox.showerror("Erro", "Este produto não existe no estoque!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao adicionar: {e}")

    def finalizar(self):
        cli = self.view.cb_venda_cliente.get()
        ven = self.view.cb_venda_vendedor.get()

        if self.carrinho and cli and ven:
            if self.model.realizar_venda_carrinho(
                cli.split(" - ")[0],
                ven.split(" - ")[0],
                self.carrinho
            ):
                messagebox.showinfo("Sucesso", "Venda realizada!")
                self.carrinho = []
                self.refresh_all()

    # ================= CADASTROS =================
    def save_produto(self):
        m = self.view.e_modelo.get()
        c = self.view.e_cor.get()
        q = self.view.e_quantidade.get()
        nome_t = self.view.cb_tamanhos.get()

        if m and nome_t and q:
            id_t = next((t[0] for t in self.model.get_tamanhos() if t[1] == nome_t), None)
            self.model.add_produto(m, c, id_t, int(q))
            self.refresh_all()

    def excluir_produto(self):
        sel = self.view.tab_estoque.selection()
        if sel:
            self.model.deletar("estoque", self.view.tab_estoque.item(sel)['values'][0])
            self.refresh_all()

    def save_tamanho(self):
        self.model.add_tamanho(self.view.e_nome_tamanho.get())
        self.refresh_all()

    def save_cliente(self):
        self.model.add_cliente(self.view.e_nome_cliente.get(), self.view.e_cpf_cliente.get())
        self.refresh_all()

    def save_vendedor(self):
        self.model.add_vendedor(self.view.e_nome_vendedor.get())
        self.refresh_all()

    def save_fornecedor(self):
        self.model.add_fornecedor(self.view.e_nome_fornecedor.get())
        self.refresh_all()

    # ================= REFRESH (ATUALIZADO) =================
    def refresh_all(self):
        estoque = self.model.get_estoque()
        self.update_tab(self.view.tab_estoque, estoque)
        self.update_tab(self.view.tab_tamanhos, self.model.get_tamanhos())
        self.update_tab(self.view.tab_clientes, self.model.get_clientes())
        self.update_tab(self.view.tab_vendedores, self.model.get_vendedores())
        self.update_tab(self.view.tab_vendas, self.model.get_vendas())
        self.update_tab(self.view.tab_fornecedores, self.model.get_fornecedores())
        self.update_tab(self.view.tab_afazeres, self.model.get_afazeres())
        self.update_tab(self.view.tab_ordens_corte, self.model.get_em_producao())

        # Preenche os Comboboxes da Venda com o que tem no estoque
        modelos = sorted(list(set([str(p[1]) for p in estoque])))
        cores = sorted(list(set([str(p[2]) for p in estoque])))
        tams_estoque = sorted(list(set([str(p[3]) for p in estoque])))

        self.view.cb_venda_modelo['values'] = modelos
        self.view.cb_venda_cor['values'] = cores
        self.view.cb_venda_tamanho['values'] = tams_estoque

        # Restante dos dados
        tams_geral = [t[1] for t in self.model.get_tamanhos()]
        self.view.cb_tamanhos['values'] = tams_geral
        self.view.cb_corte_tamanho['values'] = tams_geral
        self.view.cb_venda_cliente['values'] = [f"{cl[0]} - {cl[1]}" for cl in self.model.get_clientes()]
        self.view.cb_venda_vendedor['values'] = [f"{v[0]} - {v[1]}" for v in self.model.get_vendedores()]
        self.view.cb_corte_fornecedor['values'] = [f"{f[0]} - {f[1]}" for f in self.model.get_fornecedores()]

    def update_tab(self, tabela, dados):
        for i in tabela.get_children():
            tabela.delete(i)
        for linha in dados:
            tabela.insert("", "end", values=linha)
            
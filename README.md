# 🥖 Padaria Bom Grão — Site de pedidos online em Django

Projeto acadêmico da disciplina de Desenvolvimento Web (IESB).

A diretora da padaria, Maria, identificou filas longas no balcão e clientes que precisam se deslocar até a loja para comprar. Este site resolve esses problemas permitindo que o cliente:

- veja o **cardápio** com preços, filtre por categoria e busque produtos;
- monte um **carrinho** e faça o **pedido online**;
- escolha **retirar no balcão de pedidos online** (sem fila) ou receber por **entrega em casa**;
- **acompanhe o pedido** pelo código gerado (Recebido → Em preparo → Pronto/Saiu para entrega → Finalizado).

A equipe da padaria usa o **painel administrativo do Django** para cadastrar produtos, alterar preços e atualizar o status dos pedidos.

## Tecnologias

- Python 3.10+
- Django 5 (padrão MTV: Model–Template–View)
- SQLite (banco padrão do Django)
- HTML + CSS (sem frameworks externos, layout responsivo)

## Como rodar

```bash
# 1. Criar e ativar o ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 2. Instalar as dependências
pip install -r requirements.txt

# 3. Criar o banco de dados
python manage.py makemigrations loja
python manage.py migrate

# 4. Cadastrar produtos de exemplo
python manage.py popular_produtos

# 5. Criar o usuário administrador
python manage.py createsuperuser

# 6. Rodar o servidor
python manage.py runserver
```

Acesse:

- Site: http://127.0.0.1:8000/
- Painel administrativo: http://127.0.0.1:8000/admin/

Para rodar os testes automatizados: `python manage.py test`

## Estrutura

```
padaria-bom-grao/
├── manage.py
├── requirements.txt
├── padaria/              # configurações do projeto (settings, urls)
└── loja/                 # aplicação principal
    ├── models.py         # Categoria, Produto, Pedido, ItemPedido
    ├── views.py          # páginas e lógica do carrinho/pedido
    ├── forms.py          # formulários de pedido e de acompanhamento
    ├── carrinho.py       # carrinho guardado na sessão
    ├── admin.py          # configuração do painel administrativo
    ├── urls.py           # rotas da loja
    ├── tests.py          # testes automatizados
    ├── management/commands/popular_produtos.py
    ├── templates/loja/   # páginas HTML
    └── static/loja/css/  # estilo do site
```

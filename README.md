# Desafio b2bflow

Projeto em Python que busca contatos no Supabase e envia mensagens via Z-API.

---

##  Setup da tabela (Supabase)

Tabela: `contatos`

Campos:

* id (int)
* nome (text)
* telefone (text)
* mensagem_enviada (boolean)
* created_at (timestamp)

---

##  Variáveis de ambiente (.env)

Crie um arquivo `.env` com:

```env id="env1"
SUPABASE_URL=https://sua-url.supabase.co
SUPABASE_KEY=sua-chave

ZAPI_INSTANCE=sua-instancia
ZAPI_TOKEN=seu-token
```

---

## ▶️ Como rodar

Instale as dependências:

```bash id="run1"
pip install -r requirements.txt
```

Execute o projeto:

```bash id="run2"
python main.py
```

---

## Funcionalidade

* Busca até 3 contatos no Supabase
* Personaliza mensagem com o nome
* Envia via Z-API
* Registra logs de execução

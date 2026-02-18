# Dashboard Analítico de Logística e Supply Chain

Dashboard interativo que transforma planilhas Excel em visualizações analíticas para suporte à tomada de decisão nas áreas de logística e supply chain.

---

## Visão Geral

A aplicação lê dados de uma planilha Excel com informações de entregas, realiza pré-processamento via **Pandas** e apresenta os resultados em um painel web interativo construído com **Dash** e **Plotly**. O usuário pode filtrar os dados por região e os gráficos são atualizados em tempo real sem necessidade de recarregar a página.

---

## Stack Tecnológica

| Camada | Tecnologia | Versão |
|---|---|---|
| Framework web | Dash | 2.18.x |
| Visualização | Plotly Express | 6.0.x |
| Manipulação de dados | Pandas | 2.2.x |
| Leitura de Excel | openpyxl | 3.1.x |
| Servidor HTTP | Flask (embutido no Dash) | 3.0.x |
| Linguagem | Python | 3.x |

---

## Por que Dash + Plotly?

### Dash
[Dash](https://dash.plotly.com/) é um framework open-source desenvolvido pela Plotly para criação de aplicações analíticas web em Python puro — sem necessidade de JavaScript, HTML ou CSS avançados.

**Vantagens:**

- **Produtividade**: toda a interface (layout e callbacks) é declarada em Python, eliminando a curva de aprendizado de front-end para times de dados.
- **Reatividade nativa**: o sistema de callbacks (`@app.callback`) conecta entradas e saídas de forma declarativa, garantindo atualização automática dos gráficos ao interagir com filtros.
- **Ecossistema rico**: componentes prontos (`dcc.Dropdown`, `dcc.Graph`, `html.*`) permitem montar dashboards completos com poucas linhas de código.
- **Escalabilidade**: por ser construído sobre Flask, pode ser implantado em qualquer servidor WSGI (Gunicorn, uWSGI) ou nuvem (AWS, Azure, GCP, Heroku, Render).
- **Integração direta com Plotly**: os gráficos são objetos Python devolutos pela Plotly e renderizados automaticamente — sem serialização manual.

### Plotly Express
Camada de alto nível da biblioteca Plotly que gera gráficos interativos com uma única chamada de função.

**Vantagens:**

- **Interatividade automática**: zoom, pan, tooltips customizáveis e exportação para PNG sem configuração adicional.
- **Variedade**: histogramas, box plots, gráficos de pizza, barras horizontais — todos com API unificada.
- **Integração com Pandas**: aceita DataFrames diretamente, mapeando colunas para eixos, cores e agrupamentos.
- **Aparência profissional**: temas embutidos e propriedades de layout granulares para customização completa.

---

## Estrutura do Projeto

```
.
├── app.py                  # Aplicação principal (layout + callbacks)
├── requirements.txt        # Dependências Python
├── .gitignore
├── README.md
└── dados/
    └── dados_logistica.xlsx  # Planilha com dados de entregas
```

---

## Pré-requisitos

- Python 3.9 ou superior
- pip

---

## Instalação

```bash
# 1. Clone o repositório
git clone <url-do-repositorio>
cd <pasta-do-projeto>

# 2. Crie e ative um ambiente virtual (recomendado)
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt
```

---

## Execução

```bash
python app.py
```

Acesse no navegador: [http://localhost:8050](http://localhost:8050)

> Em produção, substitua `debug=True` por `debug=False` e utilize um servidor WSGI como Gunicorn.

---

## Funcionalidades

| Gráfico | Tipo | Descrição |
|---|---|---|
| Distribuição de Tempo de Entrega | Histograma | Frequência dos tempos de entrega (em dias) por região |
| Custo de Transporte por Produto | Box Plot | Dispersão e mediana do custo de transporte por tipo de produto |
| Status dos Pedidos | Pizza | Proporção de pedidos entregues, em trânsito, atrasados etc. |
| Entregas por Tipo de Produto | Barras horizontais | Volume total de entregas por categoria de produto |

Todos os gráficos são filtrados dinamicamente pelo **Dropdown de Região** no topo do dashboard.

---

## Dados Esperados

A planilha `dados/dados_logistica.xlsx`, aba `Entregas`, deve conter ao menos as seguintes colunas:

| Coluna | Tipo | Descrição |
|---|---|---|
| `Data Pedido` | Data | Data em que o pedido foi realizado |
| `Data Entrega` | Data | Data em que a entrega foi concluída |
| `Região` | Texto | Região geográfica do pedido |
| `Tipo Produto` | Texto | Categoria do produto entregue |
| `Custo Transporte (R$)` | Numérico | Custo logístico da entrega |
| `Status` | Texto | Situação atual do pedido |

---

## Implantação (Deploy)

### Render / Railway / Heroku

Adicione um arquivo `Procfile` na raiz:

```
web: gunicorn app:server
```

E certifique-se de expor o objeto `server`:

```python
server = app.server  # adicione esta linha em app.py
```

---

## Licença

Este projeto é distribuído sob a licença MIT. Consulte o arquivo `LICENSE` para mais detalhes.

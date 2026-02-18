# Importar biblioteca pandas para manipulação de dados
import pandas as pd

# Importar biblioteca plotly express para visualizações gráficas
import plotly.express as px

# Importar biblioteca Dash para criação do dashboard interativo
import dash

# Importar componentes específicos do Dash
from dash import dcc, html, Input, Output

# Carregar dados da planilha Excel com informações de entregas
df = pd.read_excel("dados/dados_logistica.xlsx", sheet_name="Entregas")

# Pré-processar dados para calcular o tempo de entrega em dias
df['Tempo Entrega'] = (pd.to_datetime(df['Data Entrega']) - pd.to_datetime(df['Data Pedido'])).dt.days

# Inicializar o aplicativo Dash
app = dash.Dash(__name__)

# Definir o título do aplicativo Dash
app.title = "Dashboard Logística"

# Definir layout visual do dashboard
app.layout = html.Div([

    # Título principal do dashboard
    html.H2("Excel Analytics", style={'textAlign': 'center'}),

    # Subtítulo do dashboard
    html.H3("Dashboard Logística e Supply Chain", style={'textAlign': 'center', 'color': 'blue'}),

    # Componente dropdown para seleção da região
    dcc.Dropdown(id='filtro-regiao',
                 options=[{'label': regiao, 'value': regiao} for regiao in df['Região'].unique()],
                 value='Sudeste',
                 clearable=False),

    # Divisão contendo gráficos interativos
    html.Div([

        # Gráfico do tempo de entrega
        dcc.Graph(id='grafico-tempo-entrega'),

        # Gráfico do custo de transporte
        dcc.Graph(id='grafico-custo-transporte'),

        # Divisão para gráficos lado a lado
        html.Div([
            dcc.Graph(id='grafico-status-pedido', style={'width': '50%'}),
            dcc.Graph(id='grafico-quantidade-produto', style={'width': '50%'})
        ], style={'display': 'flex'})

    ]),

    # Rodapé
    html.Footer([
        html.Div([
            html.Span("Dashboard Logística © 2026",
                      style={'color': 'white'})
        ], style={'backgroundColor': '#004466', 'textAlign': 'center', 'padding': '10px', 'marginTop': '20px'})
    ])
])

# Callback para atualizar gráficos conforme seleção da região
@app.callback(
    [Output('grafico-tempo-entrega', 'figure'),
     Output('grafico-custo-transporte', 'figure'),
     Output('grafico-status-pedido', 'figure'),
     Output('grafico-quantidade-produto', 'figure')],
    [Input('filtro-regiao', 'value')]
)
def update_dashboard(regiao_selecionada):

    # Filtrar dados pela região selecionada
    dff = df[df['Região'] == regiao_selecionada]

    # Remover valores negativos no tempo de entrega para criar o histograma
    dff_tempo_entrega = dff[dff['Tempo Entrega'] >= 0]

    # Criar histograma mostrando distribuição do tempo de entrega
    fig_tempo = px.histogram(dff_tempo_entrega,
                             x='Tempo Entrega',
                             nbins=10,
                             title='Distribuição de Tempo de Entrega (dias)')

    # Criar boxplot para mostrar custos de transporte por tipo de produto
    fig_custo = px.box(dff,
                       x='Tipo Produto',
                       y='Custo Transporte (R$)',
                       title='Custo de Transporte por Tipo de Produto')

    # Criar gráfico de pizza para mostrar a distribuição de status dos pedidos
    fig_status = px.pie(dff,
                        names='Status',
                        title='Status dos Pedidos')

    # Criar gráfico horizontal mostrando quantidade de entregas por tipo de produto
    fig_quantidade_produto = px.bar(dff,
                                    y='Tipo Produto',
                                    orientation='h',
                                    title='Quantidade de Entregas Por Tipo de Produto')

    # Remover linhas internas e background do gráfico de barras horizontal
    fig_quantidade_produto.update_layout(plot_bgcolor='white', bargap=0.1)
    fig_quantidade_produto.update_xaxes(showgrid=False)

    # Personalizando o label do eixo X
    fig_quantidade_produto.update_layout(xaxis_title='Total de Entregas')

    # Exemplo de alteração personalizada do tooltip
    fig_quantidade_produto.update_traces(hovertemplate='<b>Produto:</b> %{y}<br>')

    # Retornar gráficos atualizados
    return fig_tempo, fig_custo, fig_status, fig_quantidade_produto

# Executar o aplicativo Dash em modo debug
if __name__ == '__main__':
    app.run_server(debug=True, host='0.0.0.0')

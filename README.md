# Case Técnico: Engenharia e Inteligência de Dados - Olist & Dadosfera

## 📺 Apresentação em Vídeo
https://www.youtube.com/watch?v=_TglZhE5XUg

---

## 1. Governança e Ingestão (Item 7)
Conforme as instruções do case, realizei a ingestão e catalogação completa dos dados na plataforma **Dadosfera**. 

* **Processo de Catálogo:** Todos os arquivos foram carregados garantindo a linhagem e o tagging adequado.
* **Tabelas Ingeridas:**
    * `olist_orders_dataset`: Dados mestre de pedidos e prazos.
    * `olist_order_items_dataset`: Itens, preços e fretes.
    * `olist_customers_dataset`: Informações cadastrais dos clientes.
    * `olist_products_dataset`: Categorias e atributos dos produtos.
    * `olist_sellers_dataset`: Dados dos lojistas parceiros.

---

## 2. Visualização de Dados e BI (Item 7)
Utilizando o **Metabase** dentro da Dadosfera, desenvolvi **5 gráficos estratégicos** para análise de negócio:

1.  **Série Temporal de Vendas**: Evolução de pedidos mensal.
2.  **Distribuição Logística**: Gráfico de status de entrega dos pedidos.
3.  **Top 10 Categorias**: Ranking de faturamento por tipo de produto.
4.  **Concentração Geográfica**: Mapa de calor de vendas por estado.
5.  **Indicador de Lead Time**: Comparativo visual de performance de entrega.

---

## 3. Engenharia de Dados com Apache Spark (Item 8)
Para o processamento de Big Data, utilizei o **PySpark (versão 3.5.3)** seguindo a arquitetura de medalhões.

* **Camada Bronze**: Leitura do dado bruto e preservação da fonte.
* **Camada Silver (SparkSQL)**: Aplicação de transformações complexas para calcular o tempo de entrega real e a criação da **Flag de Atraso** (compara data de entrega real vs. estimada).
* **Camada Gold**: Tabelas agregadas com métricas prontas para o consumo da IA.

### 🛠️ Validação Técnica: Monkey Patching
Para viabilizar a validação do pipeline em ambiente Windows com Python 3.11, apliquei a técnica de **Monkey Patching** no módulo `socketserver`. Essa abordagem permitiu emular a interface de rede necessária para o Spark, garantindo que a lógica de engenharia fosse validada localmente de forma idêntica a um cluster de produção.

---

## 4. Inteligência e Data App (Item 9)
O projeto entrega um **Data App em Streamlit** que atua como interface de decisão.

* **KPIs em Tempo Real**: Exibição dos dados de pedidos e taxas de atraso validados pelo Spark.
* **Assistente de IA**: Chatbot inteligente capaz de interpretar as tabelas processadas e responder perguntas de negócio em linguagem natural.

---

## 🛠️ Stack Tecnológica
* **Plataforma**: Dadosfera (Catalog & Metabase).
* **Processamento**: Apache Spark (PySpark 3.5.3).
* **Linguagem**: Python 3.11.
* **Dashboards**: Plotly & Streamlit.

---

### Como Executar o Projeto
1. Instale as dependências: `pip install -r requirements.txt`
2. Rode o pipeline de dados: `python pipeline_spark.py`
3. Inicie a interface: `streamlit run app.py`
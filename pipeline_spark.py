import os
import sys
import socketserver

# ==========================================================
# PATCH DE COMPATIBILIDADE (Obrigatório para Windows/Python)
# ==========================================================
# Este bloco corrige o erro de UnixStreamServer antes do Spark carregar
if not hasattr(socketserver, "UnixStreamServer"):
    socketserver.UnixStreamServer = type("UnixStreamServer", (object,), {})
    socketserver.UnixDatagramServer = type("UnixDatagramServer", (object,), {})

# Garante que o Spark use o Python da sua VENV atual
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
# ==========================================================

from pyspark.sql import SparkSession

def create_spark_session():
    """Cria a sessão Spark configurada para execução local."""
    return SparkSession.builder \
        .appName("Olist-Spark-Local") \
        .config("spark.driver.host", "localhost") \
        .getOrCreate()

def run_pipeline():
    # 1. Iniciar Sessão
    spark = create_spark_session()
    spark.sparkContext.setLogLevel("ERROR") # Esconde logs excessivos
    
    print("\n" + "="*60)
    print("🚀 PIPELINE SPARKSQL - VERSÃO COMPATÍVEL (JAVA 8 + SPARK 3.5)")
    print("="*60 + "\n")

    try:
        # 2. Carregamento dos Dados (Bronze)
        # Certifique-se que o arquivo está na pasta 'data'
        path_orders = "data/olist_orders_dataset.csv"
        
        if not os.path.exists(path_orders):
            print(f"❌ Erro: Arquivo {path_orders} não encontrado.")
            return

        print("[STEP 1] Ingerindo dados da Camada Bronze...")
        df_orders = spark.read.csv(path_orders, header=True, inferSchema=True)
        df_orders.createOrReplaceTempView("raw_orders")

        # 3. Transformação Sênior (Silver)
        # Lógica de Engenharia solicitada no Item 8 do Case
        print("[STEP 2] Executando transformações SparkSQL...")
        
        query_transformacao = """
            SELECT 
                order_id,
                order_status,
                CAST(order_purchase_timestamp AS TIMESTAMP) as dt_compra,
                CAST(order_delivered_customer_date AS TIMESTAMP) as dt_entrega,
                -- Cálculo de lead time em dias
                DATEDIFF(order_delivered_customer_date, order_purchase_timestamp) AS dias_entrega,
                -- Flag de atraso para o modelo de inteligência
                CASE 
                    WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 1 
                    ELSE 0 
                END AS flag_atraso
            FROM raw_orders
            WHERE order_status = 'delivered'
        """
        
        df_silver = spark.sql(query_transformacao)
        df_silver.createOrReplaceTempView("orders_silver")

        # 4. Resultados (Gold)
        print("[STEP 3] Gerando métricas finais...")
        
        df_final = spark.sql("""
            SELECT 
                COUNT(*) as total_pedidos,
                ROUND(AVG(dias_entrega), 2) as media_dias_entrega,
                SUM(flag_atraso) as total_pedidos_atrasados
            FROM orders_silver
        """)

        # Exibição no Console
        print("\n" + "-"*35)
        print("📊 RESULTADOS DO PROCESSAMENTO:")
        print("-" * 35)
        df_final.show()

        print("="*60)
        print("✅ PIPELINE FINALIZADO COM SUCESSO NO AMBIENTE LOCAL")
        print("="*60)

    except Exception as e:
        print(f"\n❌ ERRO DURANTE A EXECUÇÃO: {str(e)}")
    
    finally:
        # Finaliza a sessão Spark
        spark.stop()

if __name__ == "__main__":
    run_pipeline()
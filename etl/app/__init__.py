from app.etl import etl_job, extract

def run():
    source_config = {
        "urls": [
            f"https://distansakademin.github.io/api/orders/{i}.json" for i in range(1,6)
            ]
    }
    
    target_config = "orders.csv"
    
    etl_job(source_config, target_config)
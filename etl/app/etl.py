from datetime import datetime
import json
import math
import pandas as pd

def extract(source_config):
    df_arr = []
    urls = source_config["urls"]
    for url in urls:
        df_url = pd.read_json(url)
        df_arr.append(df_url)
    
    df = pd.concat(df_arr)
    df.to_csv("orders.csv")
    
    return df

def transform(df):
    # ta emot df
    # transform ska göra om datan från pandas df med ordrar, till, beräkning av antal ordrar/dag och summa(totalpris)
    # Beräkna:
    # - Antal beställningar per dag
    # - Summa (pris) per dag
    # - (Inkludera inte beställningar som avbrutits)
    order_data = {}
    
    #orders_per_date = {}
    #sum_price_per_date = {}
    
    for _, row in df.iterrows():
        status = row["status"]
        if status not in ["PAID", "SHIPPED"]:
            continue
        
        created_at = row["createdAt"]
        created_date = created_at.split("T")[0]
        
        #if created_date not in orders_per_date:
        #    orders_per_date[created_date] = 1
        #else:
        #    orders_per_date[created_date] += 1
        
        # Min lösning
        #order_total = 0.0
        #for i in row["items"]:
        #    order_total += (int(i["qty"]) * float(i["unitPrice"]))
        
        #if created_date not in sum_price_per_date:
        #    sum_price_per_date[created_date] = order_total
        #else:
        #    sum_price_per_date[created_date] += order_total
        
        # Linus lösning
        
        sum_price = 0
        for item in row["items"]:
            qty = int(item["qty"])
            price = float(item["unitPrice"])
            sum_price += qty * price
        
        if created_date not in order_data:
            order_data[created_date] = {}
            order_data[created_date]["order_count"] = 1
            order_data[created_date]["sum_price"] = math.floor(sum_price)
        else:
            order_data[created_date]["order_count"] += 1
            order_data[created_date]["sum_price"] += math.floor(sum_price)
        
    df_t = pd.DataFrame(order_data).T
    return df_t
    
    
    # Min lösning
    #for key, value in sum_price_per_date.items():
    #    print(f"{key}: {value}")    
        
        
    
    #print(f"\nType: {type(orders_per_date)}")
    #print(orders_per_date)

def load(df_t, target_config):
    df_t.to_csv(target_config)

def etl_job(source_config, target_config):
    start = datetime.now()
    print(f"ETL start {start}")
    
    try:
        raw = extract(source_config)
        df_t = transform(raw)
        result = load(df_t, target_config)
        print(f"Result: {result}")
    except Exception as e:
        print(f"Error: {e}")


import os
import csv
import random as rd

os.makedirs("data",exist_ok=True)
os.makedirs("output",exist_ok=True)

num_datos = 500

CLIENTES_sample = ["Almacenes Pepe",
                   "Almacenes José",
                   "Importadora Fernando",
                   "Importadora Lopez",
                   "Tienda Hernandez",
                   "Ferreteria Fierro"]

CHOFERES_sample = ["Juan Carlos",
                   "Luis Perez",
                   "Jorge Rodriguez",
                   "Andres Garcia"]
                   
ORDENid_sample = [f"ORD-{i:04d}" for i in range(0,num_datos)]

with open("data/erp_dispatches.csv","w",newline="", encoding="utf-8")as f:
    writer = csv.DictWriter(f,fieldnames=["orden_id","cliente","monto_usd","estado_erp"])
    writer.writeheader()
    for i in range(num_datos):
        if rd.random() > 0.03:
            writer.writerow({"orden_id":rd.choice(ORDENid_sample),
                            "cliente":rd.choice(CLIENTES_sample),
                            "monto_usd":round(rd.uniform(80.0,9000.0)),
                            "estado_erp":rd.choices(["FACTURADO","PENDIENTE"],weights=[0.9,0.1])[0]})


with open("data/logistics_deliveries.csv","w",newline="", encoding="utf-8")as f:
    writer = csv.DictWriter(f,fieldnames=["orden_id","transportista","horas_transito","evidencia_foto"])
    writer.writeheader()    
    with open("data/erp_dispatches.csv", encoding="utf-8") as g:
        for row in csv.DictReader(g):
                
                row_orden_id = row["orden_id"] if rd.random()>0.15 else row["orden_id"].lower()
                row_transportista = rd.choice(CHOFERES_sample)
                row_horas_transito = rd.randint(4,36)
                row_evidencia_foto = rd.choices(["SI","NO"],weights=[0.9,0.1])[0]

                for i in range(rd.choices([1,2], weights=[0.95, 0.05])[0]):
                    writer.writerow({"orden_id":row_orden_id,
                            "transportista":row_transportista,
                            "horas_transito":row_horas_transito,
                            "evidencia_foto":row_evidencia_foto})

        for j in range(901, 911):
            writer.writerow({
                "orden_id": f"ORD-{j:04d}",
                "transportista": rd.choice(CHOFERES_sample),
                "horas_transito": rd.randint(10, 30),
                "evidencia_foto": "SI"
            })

                
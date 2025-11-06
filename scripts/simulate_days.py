import pandas as pd
from metrics.sistema_metricas import MetricasTesting
from datetime import timedelta
import os
import matplotlib.pyplot as plt

input_csv = 'data/dataset_defectos.csv'
out_dir = 'outputs'
os.makedirs(out_dir, exist_ok=True)

df_all = pd.read_csv(input_csv, parse_dates=['date'])
start_date = df_all['date'].min().date()
for i in range(5):
    snapshot_date = start_date + timedelta(days=i)
    df_snapshot = df_all[df_all['date'].dt.date <= snapshot_date]
    metric = MetricasTesting(df_snapshot)
    abiertos = metric.defectos_abiertos()
    cerrados = metric.defectos_cerrados()
    prom_sev = metric.promedio_severidad()
    slope = metric.detectar_tendencia(days=7)
    df_snapshot.to_csv(os.path.join(out_dir, f'defects_until_{snapshot_date}.csv'), index=False)
    counts = df_snapshot.groupby(df_snapshot['date'].dt.date).size()
    plt.figure()
    counts.plot(title=f'Defects until {snapshot_date}')
    plt.xlabel('date'); plt.ylabel('count')
    plt.tight_layout()
    imgpath = os.path.join(out_dir, f'dashboard_dia_{i+1}.png')
    plt.savefig(imgpath)
    plt.close()
    print(f'Day {i+1} snapshot saved: abiertos={abiertos}, cerrados={cerrados}, prom_sev={prom_sev:.2f}, slope={slope:.2f}')

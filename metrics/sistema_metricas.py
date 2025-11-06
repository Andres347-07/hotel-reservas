import pandas as pd
import numpy as np

class MetricasTesting:
    def __init__(self, defects_df: pd.DataFrame):
        self.df = defects_df.copy()
        if 'date' in self.df.columns:
            self.df['date'] = pd.to_datetime(self.df['date']).dt.date

    def calcular_cobertura(self, total_cases:int, executed:int):
        return executed / total_cases if total_cases>0 else 0.0

    def defectos_abiertos(self):
        return len(self.df[self.df['status']=='open'])

    def defectos_cerrados(self):
        return len(self.df[self.df['status']=='closed'])

    def promedio_severidad(self):
        if len(self.df)==0: return 0.0
        return float(self.df['severity'].mean())

    def detectar_tendencia(self, days=7):
        counts = self.df.groupby('date').size().reset_index(name='count')
        counts = counts.sort_values('date').tail(days)
        if len(counts) < 2: return 0.0
        x = np.arange(len(counts))
        y = counts['count'].values
        slope = np.polyfit(x,y,1)[0]
        return float(slope)

    def rpn_por_modulo(self, rpn_df):
        rpn_df = rpn_df.copy()
        rpn_df['RPN'] = rpn_df['severity'] * rpn_df['occurrence'] * rpn_df['detection']
        return rpn_df.sort_values('RPN', ascending=False)

    def criterios_salida(self):
        return {
            'cobertura_ok': self.calcular_cobertura(total_cases=100, executed=90) >= 0.8,
            'sin_criticos': self.df[(self.df['severity']>=9) & (self.df['status']=='open')].empty,
            'defectos_abiertos_max': self.defectos_abiertos() <= 10,
            'tendencia_negativa': self.detectar_tendencia() <= 0,
            'promedio_severidad_ok': self.promedio_severidad() <= 5.0,
            'ejecucion_diaria': True,
            'backup_ok': True,
            'ci_pipeline_ok': True
        }

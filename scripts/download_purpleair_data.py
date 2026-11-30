import os
import time
import requests
import pandas as pd
from datetime import datetime, timezone
from dotenv import load_dotenv

# Carrega a chave de API do arquivo .env
load_dotenv()
API_KEY = os.getenv("PURPLEAIR_API_KEY")

if not API_KEY:
    raise ValueError(
        "Chave de API não encontrada. Crie um arquivo '.env' na raiz do projeto "
        "com a linha: PURPLEAIR_API_KEY='sua_chave_aqui'"
    )

# ==============================================================================
# CONFIGURAÇÕES DO ESTUDO (Preencha com os IDs e datas reais de cada residência)
# ==============================================================================
RESIDENCIAS = {
    "R1": {
        "sensor_index": 123456,  # Substituir pelo ID real do sensor
        "start_date": "2024-01-01 00:00:00",
        "end_date": "2024-02-01 00:00:00",
    },
    "R2": {
        "sensor_index": 234567,
        "start_date": "2024-02-05 00:00:00",
        "end_date": "2024-03-05 00:00:00",
    },
    # Adicione R3 até R8 seguindo o mesmo padrão:
    # "R3": {"sensor_index": ..., "start_date": "...", "end_date": "..."},
}

# Variáveis solicitadas à API (PM1, PM2.5, PM10, Temperatura e Umidade)
FIELDS = "pm1.0_atm,pm2.5_atm,pm10.0_atm,temperature,humidity"

# Resolução temporal em minutos (60 = dados horários)
AVERAGE_MINUTES = 60

# Pasta de saída para os arquivos .xlsx
OUTPUT_DIR = os.path.join("data", "raw")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def date_to_unix(date_str: str) -> int:
    """Converte string 'AAAA-MM-DD HH:MM:SS' (UTC) para timestamp Unix."""
    dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    return int(dt.timestamp())


def fetch_historical_data(sensor_index: int, start_ts: int, end_ts: int) -> pd.DataFrame:
    """Consulta o histórico da API da PurpleAir dividindo em blocos para evitar limites."""
    url = f"https://purpleair.com{sensor_index}/history"
    headers = {"X-API-Key": API_KEY}
    
    # Para médias de 60 min, a API permite até ~14 dias por requisição.
    # Usamos blocos de 10 dias (864000 segundos) por segurança.
    step_seconds = 10 * 24 * 3600
    all_rows = []
    columns = None

    current_start = start_ts
    while current_start < end_ts:
        current_end = min(current_start + step_seconds, end_ts)
        
        params = {
            "start_timestamp": current_start,
            "end_timestamp": current_end,
            "average": AVERAGE_MINUTES,
            "fields": FIELDS,
        }

        response = requests.get(url, headers=headers, params=params, timeout=30)
        
        if response.status_code != 200:
            raise RuntimeError(
                f"Erro na API (Status {response.status_code}) para o sensor {sensor_index}: "
                f"{response.text}"
            )

        payload = response.json()
        if columns is None:
            columns = payload.get("fields", [])
        
        data_rows = payload.get("data", [])
        all_rows.extend(data_rows)

        current_start = current_end
        time.sleep(1)  # Pausa breve para respeitar o limite de requisições por segundo

    if not all_rows or not columns:
        return pd.DataFrame()

    df = pd.DataFrame(all_rows, columns=columns)
    
    # Converte time_stamp (Unix) para datetime legível em UTC e ordena
    if "time_stamp" in df.columns:
        df["datetime_utc"] = pd.to_datetime(df["time_stamp"], unit="s", utc=True)
        df["datetime_utc"] = df["datetime_utc"].dt.tz_localize(None)  # Remove fuso para compatibilidade com Excel
        df = df.sort_values("datetime_utc").drop_duplicates(subset=["time_stamp"]).reset_index(drop=True)

    return df


def main():
    print("Iniciando download dos dados históricos da PurpleAir...\n")
    
    for res_id, info in RESIDENCIAS.items():
        sensor_id = info["sensor_index"]
        start_ts = date_to_unix(info["start_date"])
        end_ts = date_to_unix(info["end_date"])

        print(f"[{res_id}] Baixando sensor {sensor_id} ({info['start_date']} até {info['end_date']})...")
        
        try:
            df = fetch_historical_data(sensor_id, start_ts, end_ts)
            
            if df.empty:
                print(f"[{res_id}] Aviso: Nenhum dado retornado para este período.\n")
                continue

            output_file = os.path.join(OUTPUT_DIR, f"{res_id}_purpleair_raw.xlsx")
            df.to_excel(output_file, index=False)
            print(f"[{res_id}] Concluído! {len(df)} registros salvos em: {output_file}\n")
            
        except Exception as e:
            print(f"[{res_id}] Falha ao baixar dados: {e}\n")


if __name__ == "__main__":
    main()

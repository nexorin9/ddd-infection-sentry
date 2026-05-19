import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

def generate_ddd_timeseries(output_path: str, num_depts: int = 5, num_months: int = 24):
    """生成抗菌药物DDD时序模拟数据"""
    depts = [f"内科-{i}科" for i in range(1, num_depts + 1)]
    base_ddd = {dept: random.uniform(50, 150) for dept in depts}

    data = []
    start_date = datetime(2024, 1, 1)

    for month in range(num_months):
        current_date = start_date + timedelta(days=30 * month)
        for dept in depts:
            season_factor = 1.0 + 0.2 * (month % 12) / 12
            noise = random.gauss(0, base_ddd[dept] * 0.05)
            ddd_value = base_ddd[dept] * season_factor + noise

            data.append({
                'date': current_date.strftime('%Y-%m'),
                'department': dept,
                'ddd_value': round(ddd_value, 2),
                'patient_count': random.randint(50, 200),
                'infection_count': random.randint(0, 10)
            })

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['date', 'department', 'ddd_value', 'patient_count', 'infection_count'])
        writer.writeheader()
        writer.writerows(data)

    print(f"Generated {len(data)} records to {output_path}")

if __name__ == "__main__":
    generate_ddd_timeseries("data/ddd_data.csv")
import csv
import json
from pathlib import Path
from typing import List, Dict, Any

def load_ddd_data(file_path: str) -> List[Dict[str, Any]]:
    """统一数据加载接口"""
    path = Path(file_path)

    if path.suffix == '.csv':
        return load_csv(path)
    elif path.suffix == '.json':
        return load_json(path)
    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")

def load_csv(path: Path) -> List[Dict[str, Any]]:
    """加载CSV格式"""
    data = []
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['ddd_value'] = float(row['ddd_value'])
            row['patient_count'] = int(row['patient_count'])
            row['infection_count'] = int(row['infection_count'])
            data.append(row)
    return data

def load_json(path: Path) -> List[Dict[str, Any]]:
    """加载JSON格式"""
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def filter_by_dept(data: List[Dict[str, Any]], dept: str) -> List[Dict[str, Any]]:
    """按科室筛选"""
    return [row for row in data if row['department'] == dept]

def filter_by_timerange(data: List[Dict[str, Any]], start: str, end: str) -> List[Dict[str, Any]]:
    """按时期筛选"""
    return [row for row in data if start <= row['date'] <= end]
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass

@dataclass
class LeadIndicatorAlert:
    department: str
    date: str
    ddd_value: float
    deviation: float
    lead_months: int
    risk_level: str
    message: str

def compute_ddd_change_rate(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """计算DDD变化率"""
    if not data:
        return []

    sorted_data = sorted(data, key=lambda x: (x['department'], x['date']))

    results = []
    for dept in set(row['department'] for row in sorted_data):
        dept_data = [row for row in sorted_data if row['department'] == dept]

        for i in range(len(dept_data)):
            if i == 0:
                change_rate = 0.0
            else:
                prev_value = dept_data[i-1]['ddd_value']
                curr_value = dept_data[i]['ddd_value']
                change_rate = (curr_value - prev_value) / prev_value if prev_value > 0 else 0.0

            results.append({
                **dept_data[i],
                'change_rate': change_rate,
                'change_rate_pct': round(change_rate * 100, 2)
            })

    return results

def detect_lead_indicator(change_data: List[Dict[str, Any]], threshold: float = 0.3) -> List[LeadIndicatorAlert]:
    """检测先行指标（DDD突增）"""
    alerts = []

    for row in change_data:
        if abs(row['change_rate']) >= threshold:
            risk_level = 'high' if row['change_rate'] > threshold else 'low'
            message = f"DDD变化率异常：{row['change_rate_pct']}%（阈值±{threshold*100}%）"

            alert = LeadIndicatorAlert(
                department=row['department'],
                date=row['date'],
                ddd_value=row['ddd_value'],
                deviation=row['change_rate'],
                lead_months=1,
                risk_level=risk_level,
                message=message
            )
            alerts.append(alert)

    return alerts

def analyze_lead_pattern(ddd_data: List[Dict[str, Any]], infection_data: List[Dict[str, Any]], lead_months: int = 1) -> Dict[str, Any]:
    """分析DDD与院感的先行关系"""
    ddd_by_dept = {}
    for row in ddd_data:
        dept = row['department']
        if dept not in ddd_by_dept:
            ddd_by_dept[dept] = []
        ddd_by_dept[dept].append(row)

    patterns = []
    for dept, ddd_records in ddd_by_dept.items():
        ddd_sorted = sorted(ddd_records, key=lambda x: x['date'])

        for i in range(lead_months, len(ddd_sorted)):
            ddd_avg_before = sum(r['ddd_value'] for r in ddd_sorted[i-lead_months:i]) / lead_months
            ddd_current = ddd_sorted[i]['ddd_value']

            if ddd_current > ddd_avg_before * 1.2:
                patterns.append({
                    'department': dept,
                    'alert_date': ddd_sorted[i]['date'],
                    'ddd_avg_before': ddd_avg_before,
                    'ddd_current': ddd_current,
                    'increase_rate': (ddd_current - ddd_avg_before) / ddd_avg_before,
                    'risk_level': 'warning'
                })

    return {'patterns': patterns, 'total_alerts': len(patterns)}
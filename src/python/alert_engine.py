from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum

class RiskLevel(Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
    CRITICAL = 'critical'

@dataclass
class Alert:
    alert_id: str
    department: str
    date: str
    metric_name: str
    metric_value: float
    threshold: float
    risk_level: RiskLevel
    message: str
    recommended_actions: List[str]


class AlertRuleEngine:
    def __init__(self):
        self.rules = [
            {'name': 'ddr_spike', 'threshold': 0.3, 'risk_level': RiskLevel.HIGH, 'actions': ['增加监测频率', '审查抗生素处方']},
            {'name': 'ddd_sustained_high', 'threshold': 0.2, 'risk_level': RiskLevel.MEDIUM, 'actions': ['关注院感趋势']},
            {'name': 'ewma_anomaly', 'threshold': 3.0, 'risk_level': RiskLevel.CRITICAL, 'actions': ['立即上报院感科', '启动应急响应']}
        ]

    def evaluate(self, record: Dict[str, Any]) -> List[Alert]:
        """评估单条记录是否触发告警"""
        alerts = []

        if record.get('is_anomaly') and record.get('deviation', 0) > 3.0:
            alert = Alert(
                alert_id=f"ALERT-{record['department']}-{record['date']}",
                department=record['department'],
                date=record['date'],
                metric_name='DDD_EWMA',
                metric_value=record.get('ewma', 0),
                threshold=3.0,
                risk_level=RiskLevel.CRITICAL,
                message=f"DDD-EWMA控制图异常：部门{record['department']}在{record['date']}的DDD值显著偏离历史基线",
                recommended_actions=['立即上报院感科', '启动应急响应']
            )
            alerts.append(alert)

        if record.get('change_rate_pct', 0) > 30:
            alert = Alert(
                alert_id=f"ALERT-{record['department']}-{record['date']}-spike",
                department=record['department'],
                date=record['date'],
                metric_name='DDD_CHANGE_RATE',
                metric_value=record['change_rate_pct'],
                threshold=30.0,
                risk_level=RiskLevel.HIGH,
                message=f"DDD突增：{record['department']}在{record['date']}的DDD变化率达{record['change_rate_pct']}%",
                recommended_actions=['增加监测频率', '审查抗生素处方']
            )
            alerts.append(alert)

        return alerts

    def batch_evaluate(self, records: List[Dict[str, Any]]) -> List[Alert]:
        """批量评估"""
        all_alerts = []
        for record in records:
            alerts = self.evaluate(record)
            all_alerts.extend(alerts)
        return all_alerts
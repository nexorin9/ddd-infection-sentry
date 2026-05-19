import math
from typing import List, Dict, Any, Tuple

class EWMAControlChart:
    def __init__(self, lambda_: float = 0.2, sigma_multiplier: float = 3.0):
        self.lambda_ = lambda_
        self.sigma_multiplier = sigma_multiplier
        self.history: List[float] = []
        self.ewma_values: List[float] = []
        self.variance: float = 0.0

    def fit(self, values: List[float]) -> None:
        """用历史数据建立EWMA基线"""
        self.history = values.copy()

        if not values:
            return

        mean = sum(values) / len(values)
        self.ewma_values = [values[0]]

        for i in range(1, len(values)):
            ewma = self.lambda_ * values[i] + (1 - self.lambda_) * self.ewma_values[-1]
            self.ewma_values.append(ewma)

        squared_diff_sum = sum((v - mean) ** 2 for v in values)
        self.variance = squared_diff_sum / (len(values) - 1) if len(values) > 1 else 0.0

    def compute_control_limits(self) -> Tuple[float, float]:
        """计算控制限（UCL/LCL）"""
        if not self.history:
            return 0.0, 0.0

        mean = sum(self.history) / len(self.history)
        l = self.sigma_multiplier
        lambda_ = self.lambda_

        sigma_ewma = math.sqrt(self.variance * (lambda_ / (2 - lambda_)))
        ucl = mean + l * sigma_ewma
        lcl = mean - l * sigma_ewma

        return ucl, lcl

    def detect_anomaly(self, new_value: float) -> Dict[str, Any]:
        """检测新值是否异常"""
        if not self.ewma_values:
            return {'is_anomaly': False, 'ewma': new_value}

        mean = sum(self.history) / len(self.history)
        ewma = self.lambda_ * new_value + (1 - self.lambda_) * self.ewma_values[-1]
        self.ewma_values.append(ewma)

        ucl, lcl = self.compute_control_limits()

        is_anomaly = ewma > ucl or ewma < lcl
        deviation = (new_value - mean) / math.sqrt(self.variance) if self.variance > 0 else 0.0

        return {
            'is_anomaly': is_anomaly,
            'ewma': ewma,
            'ucl': ucl,
            'lcl': lcl,
            'deviation': deviation
        }

def batch_detect_anomalies(data: List[Dict[str, Any]], lambda_: float = 0.2) -> List[Dict[str, Any]]:
    """批量检测异常"""
    if not data:
        return []

    sorted_data = sorted(data, key=lambda x: x['date'])
    values = [row['ddd_value'] for row in sorted_data]

    ewma = EWMAControlChart(lambda_=lambda_)
    ewma.fit(values[:-1])

    results = []
    for i, row in enumerate(sorted_data):
        if i == len(sorted_data) - 1:
            detection = ewma.detect_anomaly(row['ddd_value'])
            results.append({**row, **detection})
        else:
            results.append({**row, 'is_anomaly': False, 'ewma': 0.0, 'deviation': 0.0})

    return results
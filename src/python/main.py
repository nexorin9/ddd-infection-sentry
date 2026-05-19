#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from data_loader import load_ddd_data, filter_by_dept
from ewma_engine import batch_detect_anomalies
from lead_indicator_engine import compute_ddd_change_rate, detect_lead_indicator
from alert_engine import AlertRuleEngine
from cli_reporter import print_alert_table, print_summary, print_department_details

def main():
    parser = argparse.ArgumentParser(description='抗菌药物DDD-院感先行预警系统')
    parser.add_argument('--input', '-i', required=True, help='输入CSV/JSON数据文件路径')
    parser.add_argument('--lambda-val', '-l', type=float, default=0.2, help='EWMA lambda参数（默认0.2）')
    parser.add_argument('--threshold', '-t', type=float, default=0.3, help='DDD变化率告警阈值（默认0.3）')
    parser.add_argument('--dept', '-d', help='指定科室（可选）')
    args = parser.parse_args()

    data = load_ddd_data(args.input)

    if args.dept:
        data = filter_by_dept(data, args.dept)

    anomaly_data = batch_detect_anomalies(data, lambda_=args.lambda_val)
    change_data = compute_ddd_change_rate(data)

    for i, row in enumerate(change_data):
        if i < len(anomaly_data):
            anomaly_data[i]['change_rate'] = row['change_rate']
            anomaly_data[i]['change_rate_pct'] = row['change_rate_pct']

    alerts = AlertRuleEngine().batch_evaluate(anomaly_data)

    anomaly_count = sum(1 for a in alerts if a.risk_level.value in ['high', 'critical'])
    print_summary(data, anomaly_count)
    print_department_details(data)
    print_alert_table(alerts)

    return 1 if alerts else 0

if __name__ == "__main__":
    sys.exit(main())
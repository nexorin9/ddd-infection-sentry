import sys
sys.path.insert(0, 'src/python')

from alert_engine import AlertRuleEngine

def test_alerter():
    engine = AlertRuleEngine()

    record = {
        'department': '内科-1科',
        'date': '2025-01',
        'ddd_value': 150,
        'is_anomaly': True,
        'deviation': 3.5,
        'change_rate': 0.4,
        'change_rate_pct': 40.0
    }

    alerts = engine.evaluate(record)
    print(f"Generated {len(alerts)} alerts")
    assert len(alerts) >= 1
    print("✓ Alert engine test passed")

test_alerter()
import sys
sys.path.insert(0, 'src/python')

from ewma_engine import EWMAControlChart

def test_ewma():
    values = [10, 12, 11, 13, 12, 14, 13, 15, 14, 16]
    ewma = EWMAControlChart(lambda_=0.2)
    ewma.fit(values[:-1])

    result = ewma.detect_anomaly(values[-1])
    print(f"EWMA result: {result}")
    assert 'is_anomaly' in result
    assert 'ewma' in result
    print("✓ EWMA test passed")

test_ewma()
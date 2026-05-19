import { DDDRecord, Alert, RiskLevel } from './types';

export class AlertGenerator {
  private dddSpikeThreshold: number;
  private ewmaAnomalyThreshold: number;

  constructor(dddSpikeThreshold: number = 0.3, ewmaAnomalyThreshold: number = 3.0) {
    this.dddSpikeThreshold = dddSpikeThreshold;
    this.ewmaAnomalyThreshold = ewmaAnomalyThreshold;
  }

  evaluate(record: DDDRecord): Alert[] {
    const alerts: Alert[] = [];

    if (record.is_anomaly && Math.abs(record.deviation || 0) >= this.ewmaAnomalyThreshold) {
      alerts.push({
        alert_id: `ALERT-${record.department}-${record.date}`,
        department: record.department,
        date: record.date,
        metric_name: 'DDD_EWMA',
        metric_value: record.ewma || 0,
        threshold: this.ewmaAnomalyThreshold,
        risk_level: RiskLevel.CRITICAL,
        message: `DDD-EWMA控制图异常：部门${record.department}在${record.date}的DDD值显著偏离历史基线`,
        recommended_actions: ['立即上报院感科', '启动应急响应']
      });
    }

    if (Math.abs(record.change_rate || 0) >= this.dddSpikeThreshold) {
      const riskLevel = (record.change_rate || 0) > this.dddSpikeThreshold ? RiskLevel.HIGH : RiskLevel.MEDIUM;
      alerts.push({
        alert_id: `ALERT-${record.department}-${record.date}-spike`,
        department: record.department,
        date: record.date,
        metric_name: 'DDD_CHANGE_RATE',
        metric_value: (record.change_rate || 0) * 100,
        threshold: this.dddSpikeThreshold * 100,
        risk_level: riskLevel,
        message: `DDD突增：${record.department}在${record.date}的DDD变化率达${((record.change_rate || 0) * 100).toFixed(2)}%`,
        recommended_actions: ['增加监测频率', '审查抗生素处方']
      });
    }

    return alerts;
  }

  batchEvaluate(records: DDDRecord[]): Alert[] {
    const allAlerts: Alert[] = [];
    for (const record of records) {
      allAlerts.push(...this.evaluate(record));
    }
    return allAlerts;
  }
}
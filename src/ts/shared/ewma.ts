import { DDDRecord } from './types';

export interface EWMAResult {
  is_anomaly: boolean;
  ewma: number;
  ucl: number;
  lcl: number;
  deviation: number;
}

export class EWMACalculator {
  private lambda: number;
  private sigmaMultiplier: number;
  private history: number[] = [];
  private ewmaValues: number[] = [];
  private mean: number = 0;
  private variance: number = 0;

  constructor(lambda: number = 0.2, sigmaMultiplier: number = 3.0) {
    this.lambda = lambda;
    this.sigmaMultiplier = sigmaMultiplier;
  }

  fit(values: number[]): void {
    this.history = values;
    if (values.length === 0) return;

    this.mean = values.reduce((a, b) => a + b, 0) / values.length;
    this.ewmaValues = [values[0]];

    for (let i = 1; i < values.length; i++) {
      const ewma = this.lambda * values[i] + (1 - this.lambda) * this.ewmaValues[this.ewmaValues.length - 1];
      this.ewmaValues.push(ewma);
    }

    const squaredDiffs = values.map(v => Math.pow(v - this.mean, 2));
    this.variance = squaredDiffs.reduce((a, b) => a + b, 0) / (values.length - 1);
  }

  computeControlLimits(): { ucl: number; lcl: number } {
    if (this.history.length === 0) {
      return { ucl: 0, lcl: 0 };
    }

    const l = this.sigmaMultiplier;
    const sigmaEWMA = Math.sqrt(this.variance * (this.lambda / (2 - this.lambda)));
    const ucl = this.mean + l * sigmaEWMA;
    const lcl = this.mean - l * sigmaEWMA;

    return { ucl, lcl };
  }

  detectAnomaly(newValue: number): EWMAResult {
    if (this.ewmaValues.length === 0) {
      return { is_anomaly: false, ewma: newValue, ucl: 0, lcl: 0, deviation: 0 };
    }

    const ewma = this.lambda * newValue + (1 - this.lambda) * this.ewmaValues[this.ewmaValues.length - 1];
    this.ewmaValues.push(ewma);

    const { ucl, lcl } = this.computeControlLimits();
    const isAnomaly = ewma > ucl || ewma < lcl;
    const deviation = this.variance > 0 ? (newValue - this.mean) / Math.sqrt(this.variance) : 0;


    return { is_anomaly: isAnomaly, ewma, ucl, lcl, deviation };
  }
}

export function processDDDRecords(records: DDDRecord[], lambda: number = 0.2): DDDRecord[] {
  const groupedRecords: { [key: string]: DDDRecord[] } = {};

  for (const record of records) {
    const key = record.department;
    if (!groupedRecords[key]) {
      groupedRecords[key] = [];
    }
    groupedRecords[key].push(record);
  }

  const results: DDDRecord[] = [];

  for (const dept of Object.keys(groupedRecords)) {
    const deptRecords = groupedRecords[dept].sort((a, b) => a.date.localeCompare(b.date));
    const calculator = new EWMACalculator(lambda);

    const values = deptRecords.slice(0, -1).map(r => r.ddd_value);
    calculator.fit(values);

    for (let i = 0; i < deptRecords.length; i++) {
      const record = { ...deptRecords[i] };

      if (i < deptRecords.length - 1) {
        record.is_anomaly = false;
        record.ewma = 0;
        record.deviation = 0;
      } else {
        const result = calculator.detectAnomaly(record.ddd_value);
        record.is_anomaly = result.is_anomaly;
        record.ewma = result.ewma;
        record.deviation = result.deviation;
      }

      results.push(record);
    }
  }

  return results;
}
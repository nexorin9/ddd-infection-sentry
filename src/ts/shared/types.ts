export interface DDDRecord {
  date: string;
  department: string;
  ddd_value: number;
  patient_count: number;
  infection_count: number;
  is_anomaly?: boolean;
  ewma?: number;
  deviation?: number;
  change_rate?: number;
  change_rate_pct?: number;
}

export enum RiskLevel {
  LOW = 'low',
  MEDIUM = 'medium',
  HIGH = 'high',
  CRITICAL = 'critical'
}

export interface Alert {
  alert_id: string;
  department: string;
  date: string;
  metric_name: string;
  metric_value: number;
  threshold: number;
  risk_level: RiskLevel;
  message: string;
  recommended_actions: string[];
}

export interface EWMAConfig {
  lambda: number;
  sigma_multiplier: number;
}

export interface AlertConfig {
  ddd_spike_threshold: number;
  ewma_anomaly_threshold: number;
}
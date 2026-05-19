import express, { Request, Response } from 'express';
import cors from 'cors';
import * as fs from 'fs';
import * as path from 'path';
import { DDDRecord } from '../shared/types';
import { processDDDRecords } from '../shared/ewma';
import { AlertGenerator } from '../shared/alerter';
import { setupUploadRoutes } from './server_upload';

const app = express();
const PORT = process.env.PORT || 3000;

app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, '../../public')));

// Setup upload routes
setupUploadRoutes(app);

app.get('/api/health', (req: Request, res: Response) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

app.post('/api/analyze', (req: Request, res: Response) => {
  try {
    const { records, lambda = 0.2, dddSpikeThreshold = 0.3 } = req.body as {
      records: DDDRecord[];
      lambda?: number;
      dddSpikeThreshold?: number;
    };

    if (!records || !Array.isArray(records)) {
      res.status(400).json({ error: 'Invalid records format' });
      return;
    }

    const processedRecords = processDDDRecords(records, lambda);

    for (let i = 0; i < records.length; i++) {
      if (i > 0) {
        const prev = records[i - 1];
        const curr = records[i];
        if (prev.department === curr.department) {
          const changeRate = (curr.ddd_value - prev.ddd_value) / prev.ddd_value;
          processedRecords[i].change_rate = changeRate;
          processedRecords[i].change_rate_pct = changeRate * 100;
        }
      }
    }

    const alertGenerator = new AlertGenerator(dddSpikeThreshold);
    const alerts = alertGenerator.batchEvaluate(processedRecords);


    const summary = {
      total_records: records.length,
      departments: [...new Set(records.map(r => r.department))].length,
      alert_count: alerts.length,
      critical_count: alerts.filter(a => a.risk_level === 'critical').length,
      high_count: alerts.filter(a => a.risk_level === 'high').length
    };

    res.json({
      records: processedRecords,
      alerts,
      summary
    });
  } catch (error: any) {
    console.error('Analysis error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/departments/:name/drilldown', (req: Request, res: Response) => {
  try {
    const { name } = req.params;
    const dataPath = path.join(__dirname, '../../../data/ddd_data.csv');

    if (!fs.existsSync(dataPath)) {
      res.status(404).json({ error: 'Data file not found' });
      return;
    }

    const csvContent = fs.readFileSync(dataPath, 'utf-8');
    const lines = csvContent.split('\n').slice(1);
    const deptRecords: DDDRecord[] = [];

    for (const line of lines) {
      if (!line.trim()) continue;
      const [date, department, ddd_value, patient_count, infection_count] = line.split(',');
      if (department === name) {
        deptRecords.push({
          date, department, ddd_value: parseFloat(ddd_value),
          patient_count: parseInt(patient_count),
          infection_count: parseInt(infection_count)
        });
      }
    }

    res.json({ department: name, records: deptRecords.sort((a, b) => a.date.localeCompare(b.date)) });
  } catch (error: any) {
    res.status(500).json({ error: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`DDD-Infection-Sentry Web服务运行在 http://localhost:${PORT}`);
});
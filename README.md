# 抗菌药物DDD-院感先行预警系统

## 项目说明
对接入院患者抗菌药物DDD时序数据，用EWMA控制图建立历史基线，在院感确诊数据产生之前发出早期预警信号，帮助院感科和临床药学提前干预。

## 核心功能
- 抗菌药物DDD时序数据模拟
- EWMA控制图基线引擎
- 先行指标检测（DDD突增→院感风险）
- CLI彩色告警报告
- Web可视化看板

## 技术栈
- Python（核心引擎）
- TypeScript/Node.js（CLI + Web可视化）

## 使用方法
```bash
# 安装依赖
pip install -r requirements.txt
npm install

# 运行CLI
node dist/cli/index.js analyze --input data/ddd_data.csv

# 启动Web服务
npm run web
```

## 运行说明

### 依赖安装

```bash
# Python依赖
pip install -r requirements.txt

# Node.js依赖
npm install
```

### 数据模拟

```bash
python src/python/data_simulator.py
```


### CLI分析

```bash
# 构建TypeScript
npm run build

# 运行分析
node dist/cli/index.js analyze --input data/ddd_data.csv
```

### Web服务

```bash
npm run web
# 访问 http://localhost:3000
```

### 测试

```bash
# EWMA算法测试
python tests/test_ewma.py

# 告警引擎测试
python tests/test_alerter.py
```

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
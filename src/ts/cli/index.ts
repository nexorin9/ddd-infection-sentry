import { Command } from 'commander';
import { execSync } from 'child_process';
import * as path from 'path';
import * as fs from 'fs';

const program = new Command();

program
  .name('ddd-infection-sentry')
  .description('抗菌药物DDD-院感先行预警系统')
  .version('1.0.0');


program
  .command('analyze')
  .description('分析DDD数据并生成预警报告')
  .requiredOption('-i, --input <path>', '输入CSV/JSON数据文件路径')
  .option('-l, --lambda <number>', 'EWMA lambda参数', '0.2')
  .option('-t, --threshold <number>', 'DDD变化率告警阈值', '0.3')
  .option('-d, --dept <name>', '指定科室')
  .action((options) => {
    const pythonPath = path.join(__dirname, '../../', 'src/python/main.py');
    const args = [
      pythonPath,
      '--input', options.input,
      '--lambda-val', options.lambda,
      '--threshold', options.threshold
    ];
    if (options.dept) {
      args.push('--dept', options.dept);
    }

    try {
      // Use 'python' on Windows, 'python3' on Unix
      const pythonCmd = process.platform === 'win32' ? 'python' : 'python3';
      const result = execSync(`${pythonCmd} "${pythonPath}" --input "${options.input}" --lambda-val ${options.lambda} --threshold ${options.threshold}${options.dept ? ` --dept "${options.dept}"` : ''}`, {
        encoding: 'utf-8',
        maxBuffer: 10 * 1024 * 1024
      });
      console.log(result);
    } catch (error: any) {
      console.error('Error executing analysis:', error.message);
      process.exit(1);
    }
  });

program.parse();
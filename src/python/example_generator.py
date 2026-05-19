#!/usr/bin/env python3
import argparse
from data_simulator import generate_ddd_timeseries

def main():
    parser = argparse.ArgumentParser(description='DDD数据生成器')
    parser.add_argument('--depts', '-d', type=int, default=8, help='科室数量（默认8）')
    parser.add_argument('--months', '-m', type=int, default=36, help='月数（默认36）')
    parser.add_argument('--output', '-o', default='data/ddd_data.csv', help='输出路径')
    args = parser.parse_args()

    generate_ddd_timeseries(args.output, args.depts, args.months)
    print(f"生成了 {args.depts} 个科室，{args.months} 个月的数据到 {args.output}")


if __name__ == "__main__":
    main()
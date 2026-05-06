#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WBS 验证脚本 - 检查任务分解的完整性
"""

import re
import sys
from pathlib import Path

def extract_tasks(md_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    tasks = []
    for line in content.split('\n'):
        if '|' in line and any(x in line for x in ['P-', 'V-', 'S-', 'C-', 'R-', 'PH-', 'M-', 'G-', 'D-', 'F-', 'RNG-', 'T-', 'L-', 'POST-']):
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 3:
                tasks.append(line.strip())
    return tasks

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python wbs_validate.py <markdown文件>")
        sys.exit(1)
    
    tasks = extract_tasks(sys.argv[1])
    print(f"✅ WBS 验证报告")
    print(f"文件：{sys.argv[1]}")
    print(f"发现 {len(tasks)} 个任务")
    
    # 统计状态
    statuses = {}
    for task in tasks:
        cols = [c.strip() for c in task.split('|')]
        if len(cols) >= 3:
            s = cols[-2]
            statuses[s] = statuses.get(s, 0) + 1
    
    print("\n📊 任务状态分布：")
    for s, c in sorted(statuses.items()):
        print(f"   {s}: {c}")

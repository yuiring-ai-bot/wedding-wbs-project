#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WBS 进度报告生成器
"""

import re
import sys
from datetime import datetime
from pathlib import Path

def parse_tasks(md_file):
    tasks = []
    with open(md_file, 'r', encoding='utf-8') as f:
        for line in f:
            if '|' in line and any(x in line for x in ['P-', 'V-', 'S-', 'C-', 'R-', 'PH-', 'M-', 'G-', 'D-', 'F-', 'RNG-', 'T-', 'L-', 'POST-']):
                parts = [p.strip() for p in line.split('|')]
                if len(parts) >= 5:
                    tasks.append({
                        'id': parts[1],
                        'name': parts[2],
                        'estimated': parts[3],
                        'deps': parts[4],
                        'status': parts[-2],
                    })
    return tasks

def generate_html(tasks, output):
    colors = {
        '⏳': '#f5f5f5',
        '🟡': '#fff3cd',
        '✅': '#d4edda',
        '⚠️': '#f8d7da',
        '❌': '#e2e3e5',
    }
    
    # 使用字符串拼接避免 f-string 花括号问题
    status_counts = {}
    for t in tasks:
        s = t['status']
        status_counts[s] = status_counts.get(s, 0) + 1
    
    html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>WBS 进度报告</title>
    <style>
        body { font-family: sans-serif; margin: 40px; }
        .card { padding: 20px; border-radius: 8px; min-width: 120px; display: inline-block; margin: 5px; text-align: center; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #f5f5f5; }
    </style>
</head>
<body>
    <h1>📋 WBS 进度报告</h1>
    <p>生成时间：''' + datetime.now().strftime('%Y-%m-%d %H:%M') + '''</p>
'''
    
    for s, c in status_counts.items():
        color = colors.get(s, '#eee')
        html += f'''    <div class="card" style="background:{color}">
        <strong>{s}</strong><br>{c} 个任务
    </div>
'''
    
    total = len(tasks)
    done = status_counts.get('✅', 0)
    progress = round(done / total * 100) if total else 0
    
    html += f'''
    <h2>整体进度：{progress}% ({done}/{total})</h2>
    <div style="background:#eee;height:20px;border-radius:10px;overflow:hidden;width:100%">
        <div style="width:{progress}%;background:#4CAF50;height:100%"></div>
    </div>
    
    <h2>任务列表</h2>
    <table>
        <tr><th>ID</th><th>任务</th><th>预计</th><th>依赖</th><th>状态</th></tr>
'''
    
    for t in tasks:
        html += f'''        <tr>
            <td><code>{t['id']}</code></td>
            <td>{t['name']}</td>
            <td>{t['estimated']}</td>
            <td>{t['deps']}</td>
            <td>{t['status']}</td>
        </tr>
'''
    
    html += '''    </table>
</body>
</html>'''
    
    with open(output, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"✅ HTML 报告已生成：{output}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python wbs_report.py <md文件> [--html]")
        sys.exit(1)
    
    tasks = parse_tasks(sys.argv[1])
    print(f"📊 解析到 {len(tasks)} 个任务")
    
    if '--html' in sys.argv:
        output = Path(sys.argv[1]).stem + '-report.html'
        generate_html(tasks, output)
    else:
        statuses = {}
        for t in tasks:
            s = t['status']
            statuses[s] = statuses.get(s, 0) + 1
        print("📈 当前状态：", statuses)

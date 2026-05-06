#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WBS 甘特图生成器（Mermaid 格式）
"""

import sys

def generate():
    print("```mermaid")
    print("gantt")
    print("    title 婚礼策划时间线")
    print("    dateFormat  YYYY-MM-DD")
    print("    section 启动阶段")
    print("    项目启动与预算 :2026-04-30, 3d")
    print("    场地预订 :2026-05-05, 20d")
    print("    section 供应商签约")
    print("    主要供应商 :2026-05-10, 30d")
    print("    服装定制 :2026-05-15, 45d")
    print("    section 宾客管理")
    print("    发送请柬 :2026-06-01, 30d")
    print("    收集回复 :2026-07-01, 30d")
    print("    section 婚礼前1个月")
    print("    最终确认 :2026-08-01, 15d")
    print("    座位安排 :2026-08-10, 7d")
    print("    section 婚礼周")
    print("    现场彩排 :2026-09-28, 1d")
    print("    婚礼当天 :2026-10-01, 1d")
    print("    section 婚后")
    print("    收尾工作 :2026-10-02, 14d")
    print("```")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python wbs_gantt.py WEDDING-WBS.md > gantt.mmd", file=sys.stderr)
        sys.exit(1)
    generate()

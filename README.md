# Security-Automation-Tools
# 安全自动化工具集 (Security Automation Tools)

> 作者: XIONG JIAYI
> 
> 描述: 本仓库收集了我日常安全工作中编写的 Python 自动化脚本，用于提升日常安全运维与渗透测试的效率。

## 1. Web 日志扫描器 (log_scanner.py)

**功能**: 批量读取 Web 访问日志，自动提取并告警包含 SQL 注入 (如 `1' OR`, `UNION SELECT`) 特征的攻击行为。

## 2. 端口存活探测工具 (port_scanner.py)

**功能**: 基于 Python 多线程对目标主机的常见端口 (21, 22, 80, 443, 3389 等) 进行存活探测。配合防火墙过滤状态的排查，可用于内网资产梳理。

## 使用方法

```bash
# 运行日志扫描器
python log_scanner.py

# 运行端口扫描器
python port_scanner.py

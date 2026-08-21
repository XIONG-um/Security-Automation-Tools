# Web 安全日志扫描器：自动检测 SQL 注入攻击特征
import os

def scan_log(file_path):
    print(f"[*] 开始扫描日志文件: {file_path} ...")
    # 定义恶意 Payload 特征
    malicious_patterns = ["1' OR", "UNION SELECT", "sleep", "or 1=1"]
    
    # 打开并逐行读取日志
    with open(file_path, 'r') as f:
        for line_num, line in enumerate(f, 1):
            for pattern in malicious_patterns:
                if pattern in line:
                    print(f"[!] 发现可疑 SQL 注入特征 '{pattern}'! (行号: {line_num})")
                    print(f"    攻击日志: {line.strip()}")
                    
if __name__ == "__main__":
    # 确保同一目录下存在 access.log 文件
    if os.path.exists("access.log"):
        scan_log("access.log")
    else:
        print("[-] 未找到 access.log 文件，请先创建该测试日志。")
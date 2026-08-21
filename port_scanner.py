# 内网资产存活探测工具：批量探测常见开放端口
import socket
import concurrent.futures

def check_port(ip, port):
    """测试单个端口是否开放"""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)  # 超时时间 2 秒
    try:
        s.connect((ip, port))
        return port, True
    except (socket.timeout, ConnectionRefusedError):
        return port, False
    finally:
        s.close()

def scan_host(target_ip):
    print(f"[*] 开始扫描目标主机: {target_ip} ...")
    common_ports = [21, 22, 80, 443, 445, 3389, 8080]
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(check_port, target_ip, port): port for port in common_ports}
        for future in concurrent.futures.as_completed(futures):
            port, is_open = future.result()
            status = "[+] 开放" if is_open else "[-] 关闭/过滤"
            print(f"{status} 端口 {port}")

if __name__ == "__main__":
    # 替换为你的目标 IP
    target_ip = "192.168.68.53" 
    scan_host(target_ip)
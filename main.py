import socket
import datetime

def write_log(log_content):
    """
    独立日志函数：将检测记录附带精确时间戳，以utf-8编码追加写入run_log.txt
    :param log_content: 需要记录的日志内容字符串
    """
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    log_line = f"[{current_time}] {log_content}\n"
    print(log_line.strip())
    
    try:
        with open("run_log.txt", "a", encoding="utf-8") as log_file:
            log_file.write(log_line)
    except PermissionError:
        print(f"[系统错误] 日志文件被占用或无写入权限：{log_line.strip()}")
    except OSError as e:
        print(f"[系统错误] 写入日志文件OS异常：{e}")
    except Exception as e:
        print(f"[系统错误] 日志写入未知异常：{e}")


def check_port(ip, port):
    """
    端口检测函数：对指定IP的TCP端口连通性检测，1秒超时防阻塞
    :param ip: 目标主机IP
    :param port: 目标端口号
    :return: True端口开放 / False端口关闭
    """
    if not isinstance(port, int) or port < 1 or port > 65535:
        write_log(f"检测目标 {ip}:{port} - [失败] 非法端口号(范围1-65535整数)")
        return False

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1.0)
    
    try:
        result = sock.connect_ex((ip, port))
        if result == 0:
            write_log(f"检测目标 {ip}:{port} - [成功] 端口开放")
            return True
        else:
            write_log(f"检测目标 {ip}:{port} - [失败] 端口关闭 (错误码:{result})")
            return False
    except socket.timeout:
        write_log(f"检测目标 {ip}:{port} - [失败] 连接超时")
        return False
    except ConnectionRefusedError:
        write_log(f"检测目标 {ip}:{port} - [失败] 连接被拒绝")
        return False
    except socket.gaierror:
        write_log(f"检测目标 {ip}:{port} - [失败] IP地址无效")
        return False
    except socket.error as e:
        write_log(f"检测目标 {ip}:{port} - [失败] 套接字异常: {e}")
        return False
    except Exception as e:
        write_log(f"检测目标 {ip}:{port} - [失败] 未知异常: {e}")
        return False
    finally:
        sock.close()


def main():
    """
    程序主入口函数：配置本机检测IP、批量端口列表，循环调用端口检测与日志记录功能
    """
    target_ip = "127.0.0.1"
    # 手动调换端口顺序，满足作业微调要求
    target_ports = [-1, 99999, 21, 22, 80, 443, 3389, 3306, 6379]
    
    write_log("=" * 10 + " 运维检测任务启动 " + "=" * 10)
    write_log(f"当前检测目标主机: {target_ip}")
    
    for port in target_ports:
        check_port(target_ip, port)
        
    write_log("=" * 10 + " 运维检测任务结束 " + "=" * 10)


if __name__ == "__main__":
    try:
        print("===== 程序开始运行 =====")
        main()
    except Exception as err:
        print(f"程序运行出现致命错误：{err}")
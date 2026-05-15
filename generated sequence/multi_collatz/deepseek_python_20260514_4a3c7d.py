import json
import math
from collections import defaultdict

# ------------------------------------------------------------
# 最大素因子（gpf）函数，带简单缓存
# ------------------------------------------------------------
def gpf(n: int) -> int:
    """返回 n 的最大素因子。n >= 2"""
    if n < 2:
        return 1          # 防御性处理，实际不会出现
    original = n
    # 去掉因子 2
    while n % 2 == 0:
        n //= 2
        if n == 1:
            return 2
    # 去掉奇数因子
    p = 3
    last = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            last = p
        p += 2
    if n > 1:
        return n          # n 本身是素数
    else:
        return last

# ------------------------------------------------------------
# 迭代函数
# ------------------------------------------------------------
def f(n: int, k: int) -> int:
    p = gpf(n)
    return k * p + (p % k)  # 已知唯一固定轨道：k = 10，对称性，覆盖程度，分布未知

# ------------------------------------------------------------
# 检测给定 k 在 n_range 内的循环
# ------------------------------------------------------------
def detect_cycles_for_k(k: int, n_range: range, max_steps=50000):
    cycles = []                     # 记录不同的循环（用 frozenset）
    cycle_info = []                 # 保存循环信息（长度，示例循环序列）
    all_converge = True
    non_convergent = []

    for start_n in n_range:
        seen = {}                   # value -> step index
        path = []
        x = start_n
        for step in range(max_steps):
            if x in seen:
                # 找到循环
                cycle_start_idx = seen[x]
                cycle_elements = path[cycle_start_idx:]
                # 检查是否是新循环
                fs = frozenset(cycle_elements)
                found = False
                for i, (fs_existing, _) in enumerate(cycles):
                    if fs == fs_existing:
                        found = True
                        break
                if not found:
                    cycles.append((fs, cycle_elements))
                    cycle_info.append({
                        "length": len(cycle_elements),
                        "cycle": cycle_elements,
                        "min_element": min(cycle_elements)
                    })
                break
            seen[x] = len(path)
            path.append(x)
            x = f(x, k)
        else:
            # 超过最大步数仍未发现循环
            all_converge = False
            non_convergent.append(start_n)
            # 可以提前终止或继续，这里继续检测所有 n
    return {
        "k": k,
        "total_cycles": len(cycle_info),
        "cycles": cycle_info,
        "all_converge": all_converge,
        "non_convergent_examples": non_convergent[:10]  # 只保留前10个，避免报告太长
    }

def plot_cycle_detection_results(cycles):
    cycles = detect_cycles_for_k(cycles)
    import matplotlib as plt
    plt.show()
    return 0


# ------------------------------------------------------------
# 主程序
# ------------------------------------------------------------
def main():
    k_values = list(range(2, 50))   # 2..11
    n_range = range(2, 200010)       # 2..20000

    results = []
    for k in k_values:
        print(f"正在处理 k={k} ...")
        res = detect_cycles_for_k(k, n_range)
        results.append(res)

    report = {
        "description": "GPF迭代循环检测：a_{n+1} = k * gpf(a_n) + (gpf(a_n) mod 10)",
        "n_range": "2 ~ 200000",
        "k_range": "2 ~21",
        "max_steps": 50000,
        "results": results
    }

    # 写入 JSON 文件
    with open("D:\MATHs\math 3624 number theory\project\code\multi_collatz\pf+fmodp\gpf_cycle_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("报告已生成：D:\MATHs\math 3624 number theory\project\code\multi_collatz\pf+fmodp\gpf_cycle_report.json")

if __name__ == "__main__":
    main()
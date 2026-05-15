from datetime import timedelta
import json
import pickle
import os
from math import isqrt
from functools import partial
from concurrent.futures import ProcessPoolExecutor, as_completed
from sympy.ntheory import factorint
import time


# ------------------------------------------------------------
# 路径配置
# ------------------------------------------------------------
CHECKPOINT_DIR = r"D:\math_proofs_lean\code\multi_collatz\pf+fmodp\checkpoints"
REPORT_PATH   = r"D:\math_proofs_lean\code\multi_collatz\pf+fmodp\gpf_cycle_report.json"
os.makedirs(CHECKPOINT_DIR, exist_ok=True)
start_time = time.monotonic()

# ------------------------------------------------------------
# 全局最小素因子筛（每个子进程启动时都会计算一次）
# ------------------------------------------------------------
MAX_PRE = 2_000_000
spf = list(range(MAX_PRE + 1))
for i in range(2, isqrt(MAX_PRE) + 1):
    if spf[i] == i:
        step = i
        start = i * i
        for j in range(start, MAX_PRE + 1, step):
            if spf[j] == j:
                spf[j] = i

# ------------------------------------------------------------
# 最大素因子函数（带缓存）
# ------------------------------------------------------------
gpf_cache = {}  # 每个子进程拥有自己的缓存，进程间不共享

def gpf(n):
    if n in gpf_cache:
        return gpf_cache[n]
    if n <= MAX_PRE:
        orig = n
        last = 1
        while n > 1:
            p = spf[n]
            last = p
            while n % p == 0:
                n //= p
        gpf_cache[orig] = last
        return last
    else:
        factors = factorint(n)
        res = max(factors.keys()) if factors else 1
        gpf_cache[n] = res
        return res

# ------------------------------------------------------------
# 迭代映射
# ------------------------------------------------------------
def iterate(n: int, k: int) -> int:
    p = gpf(n)
    return k * p + (p % k)

# ------------------------------------------------------------
# 单个 k 的完整分析（每个子进程独立运行）
# ------------------------------------------------------------
def analyze_k(k: int, n_range, checkpoint_dir: str, max_iter=500000):
    memo = {}           # x -> cycle_id
    cycles = []         # 列表元素: (frozenset, list)
    non_convergent = []

    ckpt_file = os.path.join(checkpoint_dir, f"k{k}.pkl")

    # 断点续算
    if os.path.exists(ckpt_file):
        try:
            with open(ckpt_file, "rb") as fh:
                data = pickle.load(fh)
            memo = data.get("memo", {})
            cycles = data.get("cycles", [])
            # 可以打印日志，但多进程时尽量简单
        except:
            pass   # 检查点损坏，从头开始

    # 仅处理尚未在 memo 中的起点
    to_process = [n for n in n_range if n not in memo]

    for i, n in enumerate(to_process):
        # 每 5000 个起点保存一次进度
        if i % 5000 == 0:
            with open(ckpt_file, "wb") as fh:
                pickle.dump({"memo": memo, "cycles": cycles}, fh)

        path = []
        x = n
        for _ in range(max_iter):
            if x in memo:
                cyc_id = memo[x]
                for val in path:
                    memo[val] = cyc_id
                break

            path.append(x)
            x = iterate(x, k)

            if x in path:               # 发现新循环
                idx = path.index(x)
                cycle_elements = path[idx:]
                cs = frozenset(cycle_elements)

                # 检查是否与已知循环相同
                known = False
                for cid, (cfs, _) in enumerate(cycles):
                    if cfs == cs:
                        known = True
                        cyc_id = cid
                        break
                if not known:
                    cyc_id = len(cycles)
                    cycles.append((cs, cycle_elements))

                for val in path:
                    memo[val] = cyc_id
                break
        else:
            non_convergent.append(n)

    # 最终保存检查点
    with open(ckpt_file, "wb") as fh:
        pickle.dump({"memo": memo, "cycles": cycles}, fh)

    # 整理输出信息
    cycle_info = []
    for cfs, lst in cycles:
        cycle_info.append({
            "length": len(lst),
            "min_element": min(lst),
            # "cycle": lst   # 如需详细列表可取消注释
        })

    return {
        "k": k,
        "total_cycles": len(cycles),
        "cycles": cycle_info,
        "all_converge": len(non_convergent) == 0,
        "non_convergent_examples": non_convergent[:10]
    }

# ------------------------------------------------------------
# 主进程：并行调度
# ------------------------------------------------------------
def main():
    k_values = range(2, 20001)      # k = 2..2000
    n_values = range(2, 2000001)    # n = 2..200000
    max_workers = os.cpu_count() or 8   # 可根据需要手动调整

    # 包装函数，固定 n_range、checkpoint_dir、max_iter
    worker = partial(analyze_k,
                     n_range=n_values,
                     checkpoint_dir=CHECKPOINT_DIR,
                     max_iter=500000)

    results = []
    # 使用进程池
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        # 提交所有任务
        future_to_k = {executor.submit(worker, k): k for k in k_values}

        # 按完成顺序收集结果
        for future in as_completed(future_to_k):
            k = future_to_k[future]
            try:
                res = future.result()
                results.append(res)
                print(f"k={k} 完成，发现 {res['total_cycles']} 个循环，"
                      f"{'全部收敛' if res['all_converge'] else '存在未收敛起点'}")
            except Exception as e:
                print(f"k={k} 处理失败: {e}")

    # 按 k 排序后生成最终报告
    results.sort(key=lambda x: x["k"])
    report = {
        "description": f"GPF迭代多进程分析-cpu_cores = {os.cpu_count()}",
        "n_range": "2..200000",
        "k_range": "2..2000",
        "max_iter": 500000,
        "results": results
    }
    with open(REPORT_PATH, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print(f"最终报告已保存至 {REPORT_PATH}")

if __name__ == "__main__":
    main()
    end_time = time.monotonic()
    print(timedelta(seconds=end_time - start_time))  # TIMER
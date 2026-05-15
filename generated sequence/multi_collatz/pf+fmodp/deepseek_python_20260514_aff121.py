import json, pickle, os
from math import isqrt
from collections import defaultdict

# ------------------- 全局 gpf 缓存 + spf 预计算 -------------------
MAX_PRE = 2_000_000   # 预计算 spf 的范围
spf = list(range(MAX_PRE + 1))
for i in range(2, isqrt(MAX_PRE) + 1):
    if spf[i] == i:
        step = i
        start = i * i
        for j in range(start, MAX_PRE + 1, step):
            if spf[j] == j:
                spf[j] = i

gpf_cache = {}

def gpf(n):
    if n in gpf_cache:
        return gpf_cache[n]
    orig = n
    last = 1
    while n > 1:
        if n <= MAX_PRE:
            p = spf[n]
        else:
            # 简单试除，可替换为 Pollard's rho
            p = trial_division_min(n)   # 返回最小素因子
        last = p
        while n % p == 0:
            n //= p
    gpf_cache[orig] = last
    return last

def trial_division_min(n):
    # 返回 n 的最小素因子（n 为奇数合数时调用）
    if n % 2 == 0:
        return 2
    for p in range(3, isqrt(n) + 1, 2):
        if n % p == 0:
            return p
    return n  # n 是素数

# ------------------- 映射函数 -------------------
def f(x, k):
    p = gpf(x)
    return k * p + (p % 10)

# ------------------- 针对一个 k 的完整循环检测（带缓存） -------------------
def analyze_k(k, n_range, checkpoint_dir, max_iter=500000):
    memo = {}          # x -> cycle_id
    cycles = []        # 每个元素: (cycle_set, representative_list)
    cycle_lengths = []
    non_convergent = []

    # 尝试加载已保存的进度
    checkpoint_file = os.path.join(checkpoint_dir, f"k{k}.pkl")
    if os.path.exists(checkpoint_file):
        with open(checkpoint_file, "rb") as f:
            data = pickle.load(f)
        memo = data.get("memo", {})
        cycles = data.get("cycles", [])
        cycle_lengths = data.get("cycle_lengths", [])
        # n_range 可能已处理过一部分，可以重新过滤未处理的
        # 这里为简单，假设从文件恢复后我们只处理尚未在 memo 中的 n
        print(f"  从检查点恢复 k={k}，已有 {len(memo)} 个备忘条目，{len(cycles)} 个循环")

    start_points = [n for n in n_range if n not in memo]

    for i, n in enumerate(start_points):
        # 每 5000 个起点保存一次检查点
        if i % 5000 == 0:
            with open(checkpoint_file, "wb") as f:
                pickle.dump({"memo": memo, "cycles": cycles, "cycle_lengths": cycle_lengths}, f)
        
        path = []
        x = n
        for step in range(max_iter):
            if x in memo:
                # 遇到已知归宿
                cyc_id = memo[x]
                for val in path:
                    memo[val] = cyc_id
                break
            
            path.append(x)
            x = f(x, k)
            
            if x in path:  # 发现新循环
                idx = path.index(x)
                cycle_elements = path[idx:]
                # 检查是否与已知循环相同
                cyc_set = frozenset(cycle_elements)
                known = False
                for cyc_id, (cyc_s, _) in enumerate(cycles):
                    if cyc_set == cyc_s:
                        known = True
                        cyc_id = cyc_id
                        break
                if not known:
                    cyc_id = len(cycles)
                    cycles.append((cyc_set, cycle_elements))
                    cycle_lengths.append(len(cycle_elements))
                # 将路径上所有点（包括循环内的点）都写入 memo
                for val in path:
                    memo[val] = cyc_id
                break
        else:
            # 超过 max_iter 仍未发现循环
            non_convergent.append(n)
            # 不写入 memo，因为它没有稳定的归宿
            # （可在 memo 中用特殊值标记）
    
    # 最终保存
    with open(checkpoint_file, "wb") as f:
        pickle.dump({"memo": memo, "cycles": cycles, "cycle_lengths": cycle_lengths}, f)
    
    return {
        "k": k,
        "total_cycles": len(cycles),
        "cycles": [{"length": l, "min": min(cyc[1])} for l, cyc in zip(cycle_lengths, cycles)],
        "all_converge": len(non_convergent) == 0,
        "non_convergent_examples": non_convergent[:10]
    }

# ------------------- 主程序 -------------------
def main():
    k_range = range(2, 2001)
    n_range = range(2, 200001)
    checkpoint_dir = "gpf_checkpoints"
    os.makedirs(checkpoint_dir, exist_ok=True)

    report = []
    for k in k_range:
        print(f"开始处理 k={k}")
        result = analyze_k(k, n_range, checkpoint_dir)
        report.append(result)
        # 也保存 JSON 汇总
        with open("gpf_cycle_report_partial.json", "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
    
    with open("gpf_cycle_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("全部完成。")

if __name__ == "__main__":
    main()
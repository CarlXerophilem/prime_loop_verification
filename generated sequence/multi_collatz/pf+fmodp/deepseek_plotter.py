import json
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
import os

# ------------------------------------------------------------
# 加载报告（带校验）
# ------------------------------------------------------------
REPORT_PATH = r"D:\\MATHs\\math 3624 number theory\\project\\code\\multi_collatz\pf+fmodp\\gpf_cycle_report_new.json"

if not os.path.exists(REPORT_PATH):
    raise FileNotFoundError(
        f"报告文件不存在：{REPORT_PATH}\n"
        "请确认多进程脚本已运行完成并生成了报告，或检查路径是否正确。"
    )

with open(REPORT_PATH, "r", encoding="utf-8") as fh:
    raw_content = fh.read().strip()

if not raw_content:
    raise ValueError(
        f"报告文件为空：{REPORT_PATH}\n"
        "可能多进程脚本正在写入，请等待其完全结束后再运行可视化。"
    )

try:
    results = json.loads(raw_content)
except json.JSONDecodeError as e:
    raise ValueError(
        f"报告文件 JSON 格式错误：{e}\n"
        "文件可能已损坏，请尝试重新生成报告。"
    )

# ------------------------------------------------------------
# 提取数据（如果 results 是列表则直接使用，否则尝试取 'results' 键）
# ------------------------------------------------------------
if isinstance(results, list):
    # 直接是列表
    pass
elif isinstance(results, dict) and "results" in results:
    results = results["results"]
else:
    raise TypeError("JSON 内容格式未知，期望一个列表或包含 'results' 键的字典。")

# ------------------------------------------------------------
# 后续代码保持不变...
# ------------------------------------------------------------
k_vals = []
cycle_counts = []
cycle_lengths = []
cycle_lengths_by_k = defaultdict(list)
k_length_pairs = []
all_converge_flags = []

for entry in results:
    k = entry["k"]
    k_vals.append(k)
    total = entry["total_cycles"]
    cycle_counts.append(total)
    all_converge_flags.append(entry["all_converge"])
    for cyc in entry["cycles"]:
        length = cyc["length"]
        cycle_lengths.append(length)
        cycle_lengths_by_k[k].append(length)
        k_length_pairs.append((k, length))

# ... 画图代码（与之前相同，此处省略，直接接之前的画图部分）

# ------------------------------------------------------------
# 创建图表
# ------------------------------------------------------------
fig = plt.figure(figsize=(22, 14))
fig.suptitle("GPF Iteration Cycle Distribution (k ∈ [2, 2000], n ∈ [2, 200000])",
             fontsize=16, fontweight='bold', y=0.98)

# -------------------- 图1: (k, 循环总数) 散点图 --------------------
ax1 = fig.add_subplot(2, 3, 1)
sc1 = ax1.scatter(k_vals, cycle_counts, c=cycle_counts, cmap='viridis', alpha=0.7, s=15)
ax1.set_xlabel('k')
ax1.set_ylabel('Number of Cycles')
ax1.set_title('Total Cycles per k')
ax1.grid(True, alpha=0.3)
cbar1 = plt.colorbar(sc1, ax=ax1, shrink=0.8)
cbar1.set_label('Cycle Count')

# -------------------- 图2: (k, 循环长度) 散点图 --------------------
ax2 = fig.add_subplot(2, 3, 2)
k_arr = np.array([p[0] for p in k_length_pairs])
len_arr = np.array([p[1] for p in k_length_pairs])
sc2 = ax2.scatter(k_arr, len_arr, c=len_arr, cmap='plasma', alpha=0.6, s=12)
ax2.set_xlabel('k')
ax2.set_ylabel('Cycle Length')
ax2.set_title('Cycle Length vs k')
ax2.grid(True, alpha=0.3)
cbar2 = plt.colorbar(sc2, ax=ax2, shrink=0.8)
cbar2.set_label('Length')

# -------------------- 图3: 循环长度分布直方图 --------------------
ax3 = fig.add_subplot(2, 3, 3)
ax3.hist(cycle_lengths, bins=60, edgecolor='black', alpha=0.7, color='steelblue')
ax3.set_xlabel('Cycle Length')
ax3.set_ylabel('Frequency')
ax3.set_title('Distribution of Cycle Lengths')
ax3.grid(True, alpha=0.3)

# -------------------- 图4: 循环长度频率热力图 --------------------
ax4 = fig.add_subplot(2, 3, 4)
k_unique = sorted(set(k_arr))
len_unique = sorted(set(len_arr))
if len(k_unique) > 1 and len(len_unique) > 1:
    heatmap_data, x_edges, y_edges = np.histogram2d(
        k_arr, len_arr, 
        bins=[min(100, len(k_unique)), min(50, len(len_unique))]
    )
    im4 = ax4.imshow(heatmap_data.T, origin='lower', aspect='auto', cmap='YlOrRd',
                     extent=[x_edges[0], x_edges[-1], y_edges[0], y_edges[-1]])
    ax4.set_xlabel('k')
    ax4.set_ylabel('Cycle Length')
    ax4.set_title('')
    cbar4 = plt.colorbar(im4, ax=ax4, shrink=0.8)
    cbar4.set_label('Count')
else:
    ax4.text(0.5, 0.5, 'Insufficient data for heatmap', ha='center', va='center')
    ax4.set_title('Heatmap (Not available)')

# -------------------- 图5: 平均循环长度 vs k --------------------
ax5 = fig.add_subplot(2, 3, 5)
avg_lengths = [np.mean(cycle_lengths_by_k[k]) if cycle_lengths_by_k[k] else 0 for k in k_vals]
sc5 = ax5.scatter(k_vals, avg_lengths, c=avg_lengths, cmap='coolwarm', alpha=0.7, s=15)
ax5.set_xlabel('k')
ax5.set_ylabel('Average Cycle Length')
ax5.set_title('Average Cycle Length per k')
ax5.grid(True, alpha=0.3)
cbar5 = plt.colorbar(sc5, ax=ax5, shrink=0.8)
cbar5.set_label('Avg Length')

# -------------------- 图6: 是否全部收敛 --------------------
ax6 = fig.add_subplot(2, 3, 6)
converged = [1 if flag else 0 for flag in all_converge_flags]
colors_conv = ['green' if flag else 'red' for flag in all_converge_flags]
ax6.scatter(k_vals, converged, c=colors_conv, alpha=0.6, s=20, edgecolors='black', linewidth=0.3)
ax6.set_xlabel('k')
ax6.set_ylabel('All Converge (1=Yes, 0=No)')
ax6.set_title('Convergence Status per k')
ax6.set_yticks([0, 1])
ax6.set_yticklabels(['No', 'Yes'])
ax6.grid(True, alpha=0.3, axis='x')

plt.tight_layout(rect=[0, 0, 1, 0.96])

# 保存图片
output_path = r"D:\MATHs\math 3624 number theory\project\code\multi_collatz\pf+fmodp\cycle_distribution.png"
plt.savefig(output_path, dpi=150, bbox_inches='tight')
print(f"图表已保存至: {output_path}")

# ------------------------------------------------------------
# 额外输出：统计摘要
# ------------------------------------------------------------
print("\n" + "="*60)
print("统计摘要")
print("="*60)
print(f"总 k 值数量: {len(results)}")
print(f"循环总数: {len(cycle_lengths)}")
print(f"总循环长度平均值: {np.mean(cycle_lengths):.2f}")
print(f"总循环长度中位数: {np.median(cycle_lengths):.2f}")
print(f"总循环长度最小值: {np.min(cycle_lengths)}")
print(f"总循环长度最大值: {np.max(cycle_lengths)}")

# 哪些 k 有异常多的循环
if cycle_counts:
    threshold = np.percentile(cycle_counts, 90)  # 前 10%
    anomalous_k = [(k, cnt) for k, cnt in zip(k_vals, cycle_counts) if cnt > threshold]
    print(f"\n循环数 > {threshold:.0f} (90th percentile) 的 k 值:")
    for k, cnt in sorted(anomalous_k, key=lambda x: x[1], reverse=True)[:15]:
        print(f"  k={k:5d}  ->  {cnt:4d} 个循环")

# 未收敛的 k
non_convergent_k = [k for k, flag in zip(k_vals, all_converge_flags) if not flag]
if non_convergent_k:
    print(f"\n未收敛的 k 值 ({len(non_convergent_k)} 个): {non_convergent_k[:20]}{'...' if len(non_convergent_k)>20 else ''}")
else:
    print("\n所有 k 值均全部收敛 ✓")

plt.show()
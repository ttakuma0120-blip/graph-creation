"""
課題3: グラフ作成と画像保存
CSVデータを読み込み、3種類のグラフを作成して画像として保存する
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = ['MS Gothic', 'Yu Gothic', 'sans-serif']

# スクリプトのディレクトリを基準にパスを設定
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# CSVデータの読み込み
df = pd.read_csv(os.path.join(BASE_DIR, '課題3.csv'), encoding='utf-8')

# 所属ごとの固定色（円・棒で統一）
COLOR_MAP = {'営業': '#2563eb', '開発': '#b91c1c', '管理': '#65a30d', '人事': '#7c3aed'}
COLORS = ['#2563eb', '#b91c1c', '#65a30d', '#7c3aed']  # ヒストグラム用

# ============================================================
# 1. 円グラフ：所属ごとの参加人数
# ============================================================
dept_counts = df['所属'].value_counts().sort_values(ascending=False)  # 大きい順
colors_pie = [COLOR_MAP[d] for d in dept_counts.index]

def make_autopct(labels, counts):
    i = [0]
    def fn(pct):
        idx = i[0]
        i[0] += 1
        return f'{labels[idx]}\n{int(counts[idx])}人({pct:.0f}%)'
    return fn

fig1, ax1 = plt.subplots(figsize=(10, 8))
wedges, texts, autotexts = ax1.pie(
    dept_counts.values,
    labels=None,
    autopct=make_autopct(dept_counts.index.tolist(), dept_counts.values),
    colors=colors_pie,
    startangle=90,
    pctdistance=0.55,
    wedgeprops=dict(edgecolor='white', linewidth=1.5),
    textprops={'fontsize': 24, 'color': 'white', 'fontweight': 'bold'}
)
for t in autotexts:
    t.set_color('white')
    t.set_fontsize(24)
    t.set_fontweight('bold')
ax1.set_title('所属ごとの参加人数', fontsize=20, fontweight='bold')
ax1.axis('equal')
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, '01_pie_chart.png'), dpi=150, bbox_inches='tight')
plt.close()
print('1. 円グラフを 01_pie_chart.png に保存しました。')

# ============================================================
# 2. 棒グラフ：所属ごとの平均スコア
# ============================================================
dept_scores = df.groupby('所属')['スコア'].mean().sort_values(ascending=False)
colors_bar = [COLOR_MAP[d] for d in dept_scores.index]

fig2, ax2 = plt.subplots(figsize=(10, 6))
bars = ax2.bar(dept_scores.index, dept_scores.values, color=colors_bar, width=0.5, edgecolor='white', linewidth=1)
ax2.set_xlabel('所属', fontsize=14)
ax2.set_ylabel('平均スコア', fontsize=14)
ax2.set_title('所属ごとの平均スコア', fontsize=16, fontweight='bold')
ax2.set_ylim(0, 100)
ax2.axhline(y=df['スコア'].mean(), color='red', linestyle='--', linewidth=1.5, label=f'全体平均 ({df["スコア"].mean():.1f}点)')
ax2.legend(loc='upper right', fontsize=12)
ax2.tick_params(axis='both', labelsize=13)
for bar, val in zip(bars, dept_scores.values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'{val:.1f}', ha='center', va='bottom', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, '02_bar_chart.png'), dpi=150, bbox_inches='tight')
plt.close()
print('2. 棒グラフを 02_bar_chart.png に保存しました。')

# ============================================================
# 3. ヒストグラム：全参加者のスコア分布
# ============================================================
# スコア範囲が70-95程度なので、ビン数を5刻みで設定（適切な分布把握のため）
bins = [70, 75, 80, 85, 90, 95, 100]

fig3, ax3 = plt.subplots(figsize=(10, 6))
n, bins_edges, patches = ax3.hist(df['スコア'], bins=bins, color=COLORS[0], edgecolor='white', linewidth=1, alpha=0.9, rwidth=1.0)
ax3.set_xlabel('スコア', fontsize=14)
ax3.set_ylabel('人数', fontsize=14)
ax3.set_title('全参加者のスコア分布', fontsize=16, fontweight='bold')
ax3.set_xlim(60, 110)
ax3.set_ylim(0, 12)
ax3.tick_params(axis='both', labelsize=13)
for patch, count in zip(patches, n):
    if count > 0:
        ax3.text(patch.get_x() + patch.get_width()/2, patch.get_height() + 0.2, int(count), ha='center', va='bottom', fontsize=14, fontweight='bold')
ax3.axvline(x=df['スコア'].mean(), color='red', linestyle='--', linewidth=2, label=f'平均: {df["スコア"].mean():.1f}点')
ax3.legend(loc='upper right', fontsize=12)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, '03_histogram.png'), dpi=150, bbox_inches='tight')
plt.close()
print('3. ヒストグラムを 03_histogram.png に保存しました。')

print('\nすべてのグラフの保存が完了しました。')

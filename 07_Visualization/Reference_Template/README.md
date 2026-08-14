# Data Analysis Visualization Reference Template

可复用的 **pandas + matplotlib + seaborn** 数据分析可视化参考模版。  
适合放到 GitHub 仓库里当「标准起点」：复制本目录，换成自己的 CSV，按同样步骤出图。

A reusable EDA visualization template. Copy this folder, swap the CSV, keep the chart blocks.

## 文件说明

| File | Purpose |
| --- | --- |
| [Exercises.ipynb](Exercises.ipynb) | 练习题（空白代码格，自己写） |
| [Solutions.ipynb](Solutions.ipynb) | 带注释的完整解答，可直接当模版抄 |
| [sample_sales.csv](sample_sales.csv) | 480 条 2024 年零售订单示例数据 |
| [generate_sample_data.py](generate_sample_data.py) | 重新生成示例数据 |
| [build_notebooks.py](build_notebooks.py) | 重新生成两个 notebook |

## 怎么用到自己的项目

1. 复制整个 `Reference_Template` 目录。
2. 把 `sample_sales.csv` 换成你的数据文件。
3. 在 **Step 3** 改路径和列名，或用 `rename()` 对齐下面这套字段：
   - 数值：`quantity` / `unit_price` / `revenue`
   - 分类：`region` / `category` / `channel` / `customer_type`
   - 时间：`date`
4. 每个 Step 都是独立图块：改 `x=`、`y=`、`hue=` 和标题即可。
5. 最后用 Step 18–19 拼 dashboard，并导出 PNG。

## 图表索引

| Step | Chart | When to use it |
| --- | --- | --- |
| 6 | Histogram + KDE | 看单个数值的分布、偏态、异常值 |
| 7 | Box plot | 比较各组分布和离群点 |
| 8 | Count plot | 分类变量出现次数 |
| 9 | Pie chart | 占比（类别很少时再用，一般优先条形图） |
| 10 | Scatter | 两个数值的关系，可用颜色区分组别 |
| 11 | Bar chart | 汇总后的对比（求和、均值） |
| 12 | Heatmap | 数值列相关矩阵 |
| 13 | Violin plot | 分布形状 + 分组，比箱线图信息更多 |
| 14 | Line chart | 时间趋势 |
| 15 | Multi-line | 多组时间趋势对比 |
| 16 | Pair plot | 一次扫多数值列两两关系 |
| 17 | Facet / catplot | 按第三个维度拆成小 multiples |
| 18–19 | Dashboard + export | 汇报用的一页总览，并保存图片 |

## 运行

```bash
pip install pandas matplotlib seaborn jupyter
jupyter notebook Exercises.ipynb
```

建议先做 `Exercises.ipynb`，卡住再看 `Solutions.ipynb`。

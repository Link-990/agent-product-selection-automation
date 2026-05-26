# 电商选品 Agent 自动化小项目

这是一个面试题项目，目标是模拟一个 Agent 自动化流程：

1. 先从网页里拿到候选商品数据。
2. 再按照给定的选品规则，把符合条件的商品筛出来。

我把整个流程拆成了两个独立 Skill：

- `get_candidates`：只负责抓取和整理网页数据。
- `filter_candidates`：只负责按照规则筛选数据。

任务说明页面：

https://mock-agent-data.pages.dev/task

实际数据页面：

https://mock-agent-data.pages.dev

## 项目结构

```text
.
+-- README.md
+-- run_pipeline.py
+-- data/
+-- skills/
    +-- get_candidates/
    |   +-- SKILL.md
    |   +-- get_candidates.py
    +-- filter_candidates/
        +-- SKILL.md
        +-- filter_candidates.py
```

## 环境要求

只需要 Python 3.9 以上。

这个项目没有用第三方库，不需要安装依赖。

## 怎么运行

```bash
python run_pipeline.py
```

运行后会自动完成：

1. 访问目标网页。
2. 提取候选商品数据。
3. 计算页面里的供需比字段。
4. 保存原始数据。
5. 按选品规则筛选。
6. 保存筛选结果。

输出文件在 `data` 目录下：

- `data/candidates_raw.json`
- `data/candidates_raw.csv`
- `data/candidates_filtered.json`
- `data/candidates_filtered.csv`

## 两个 Skill 分别做什么

### Skill 1：get_candidates

这个 Skill 只负责“拿数据”。

它会请求 `https://mock-agent-data.pages.dev`，拿到网页源码，然后从源码里找到页面使用的 `rawData` 数组。

页面里展示的数据并不是接口返回的 JSON，而是写在前端 JavaScript 里的，所以这里的做法是：

1. 下载 HTML。
2. 用正则找到 `const rawData = [...]`。
3. 把这段 JavaScript 数据转换成 Python 字典。
4. 统一整理字段。
5. 输出 JSON 和 CSV。

还有一个需要注意的点：页面上显示的 `supply_demand_ratio` 不是直接存好的字段，而是页面临时算出来的。

计算方式是：

```text
search_heat / online_products * 0.53
```

所以脚本里也按同样的公式计算，并保留 2 位小数，这样结果和网页显示保持一致。

### Skill 2：filter_candidates

这个 Skill 只负责“筛选数据”。

它不访问网页，只读取 Skill 1 生成的 `data/candidates_raw.json`，然后按照题目里的规则筛选。

筛选条件是：

```text
growth_rate >= 35
search_heat >= 12000
online_products <= 8000
supply_demand_ratio >= 1.2
```

筛选完以后，结果会按照 `growth_rate` 从高到低排序。

如果两个商品的 `growth_rate` 一样，再按 `search_heat` 从高到低排。

## 运行结果

我本地已经跑通过，结果是：

```text
Original count: 41
Filtered count: 24
```

也就是说：

- 原始候选商品一共 41 条。
- 满足选品规则的商品一共 24 条。

运行时终端会打印：

- 原始数据多少条。
- 筛选后多少条。
- 哪些商品满足条件。
- 结果保存到了哪里。

## 为什么这样拆

这样拆是为了让两个能力边界更清楚：

- 网页结构变了，只需要改 `get_candidates`。
- 选品策略变了，只需要改 `filter_candidates`。

这也更符合 Agent 自动化系统里的常见拆法：一个能力负责获取数据，另一个能力负责基于规则做决策。

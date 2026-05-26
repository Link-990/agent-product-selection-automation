# Skill：筛选候选商品

## 这个 Skill 是干什么的

这个 Skill 只做一件事：读取已经抓好的候选商品数据，然后按照选品规则筛选出符合条件的商品。

它不负责访问网页，也不负责解析网页。

## 输入

默认读取：

```text
data/candidates_raw.json
```

这个文件由 `get_candidates` Skill 生成。

## 筛选规则

题目要求的筛选条件是：

```text
growth_rate >= 35
search_heat >= 12000
online_products <= 8000
supply_demand_ratio >= 1.2
```

也就是：

- 成交增速不能低于 35。
- 搜索热度不能低于 12000。
- 在线商品数不能超过 8000。
- 蓝海供需比不能低于 1.2。

## 排序规则

筛选出来以后，按 `growth_rate` 从高到低排序。

如果 `growth_rate` 一样，再按 `search_heat` 从高到低排序。

## 输出文件

- `data/candidates_filtered.json`
- `data/candidates_filtered.csv`

## 单独运行

```bash
python -m skills.filter_candidates.filter_candidates
```

## 运行时会打印什么

脚本会在终端打印：

- 原始数据条数。
- 筛选后数据条数。
- 满足条件的商品 ID 和商品名。
- 结果文件保存位置。

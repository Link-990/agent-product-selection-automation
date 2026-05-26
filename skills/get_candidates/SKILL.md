# Skill：获取候选商品数据

## 这个 Skill 是干什么的

这个 Skill 只做一件事：从目标网页里把候选商品数据抓下来，并整理成结构化文件。

它不负责判断商品好不好，也不负责筛选，只负责把网页里的数据拿出来。

## 输入

默认抓取这个网页：

```text
https://mock-agent-data.pages.dev
```

## 输出字段

- `id`
- `track`
- `category`
- `product_name`
- `growth_rate`
- `search_heat`
- `online_products`
- `supply_demand_ratio`
- `keywords`
- `risk`
- `detail_path`

## 实现逻辑

网页没有直接提供一个单独的数据接口，商品数据是写在页面 JavaScript 里的。

所以这个 Skill 的做法是：

1. 请求网页 HTML。
2. 在源码里找到 `const rawData = [...]`。
3. 把这段 JavaScript 数组转成 Python 可以处理的字典列表。
4. 整理字段格式。
5. 计算页面里的供需比字段。

供需比 `supply_demand_ratio` 是页面算出来的，不是原始字段。

公式是：

```text
search_heat / online_products * 0.53
```

脚本会按这个公式计算，并保留 2 位小数。

## 输出文件

运行后会生成：

- `data/candidates_raw.json`
- `data/candidates_raw.csv`

## 单独运行

```bash
python -m skills.get_candidates.get_candidates
```

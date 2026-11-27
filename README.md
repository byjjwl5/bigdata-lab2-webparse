# 大数据采集与处理 - 实验2 网页解析

使用 `requests` + `BeautifulSoup(lxml)` 完成的两个网页解析案例，对应教材第4章：
- 案例1：中国大学排名爬取存储（4.2节 P73）
- 案例2：百度新闻爬取（4.3节 P77）

## 环境依赖

```bash
pip install -r requirements.txt
```

## 文件说明

| 文件 | 说明 |
|------|------|
| `university_ranking.py` | 案例1：爬取中国大学排名，保存到 `data/school.csv` |
| `baidu_news.py` | 案例2：爬取百度新闻热点要闻，保存到 `data/baidu_news.csv` |
| `data/school.csv` | 案例1输出结果（820条大学排名数据） |
| `data/baidu_news.csv` | 案例2输出结果（128条新闻数据） |

## 运行方式

在项目根目录下执行：

```bash
python university_ranking.py
python baidu_news.py
```

## 核心实现思路

1. **网页请求**：`requests.get(url, timeout)` 发送 GET 请求，用 `r.apparent_encoding` 自动识别编码，`r.raise_for_status()` 捕获 HTTP 异常。
2. **网页解析**：`BeautifulSoup(html, "lxml")` 构建 soup 对象，用 CSS 选择器定位数据。
   - 案例1：`table>tbody>tr` 定位表格行，`td` 提取单元格文字。
   - 案例2：`div.hotnews` 提取热点新闻，`ul.focuslistnews li>a` 提取焦点新闻标题与链接。
3. **数据存储**：`csv.writer` 将结构化列表数据写入 UTF-8（带 BOM）编码的 CSV 文件，Windows Excel 可直接打开。

## 运行结果

- 案例1：成功爬取 820 条中国大学排名数据（学校名称、总分、全国排名、星级排名、办学层次）。
- 案例2：成功爬取 128 条百度新闻数据（新闻类别、新闻标题、详情页链接）。

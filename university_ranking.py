"""
案例1：中国大学排名爬取存储
教材：4.2节 P73
目标网址：http://www.bspider.top/gaosan/

爬取"高三网"中国大学排名一览表，字段包括：
学校名称、总分、全国排名、星级排名、办学层次
爬取后的数据保存在 CSV 文件中。

技术路线：
1) requests 发送 GET 请求获取网页源码，设置编码、捕获网络访问异常
2) BeautifulSoup(lxml 解析器) 解析网页，CSS 选择器 table>tbody>tr 定位表格行/单元格
3) csv 模块将结构化数据写入 CSV 文件
"""

import requests
from bs4 import BeautifulSoup
import csv


def get_html(url, time=3):
    """GET 请求通用函数，设置编码并捕获网络访问异常"""
    try:
        r = requests.get(url, timeout=time)      # 发送请求
        r.encoding = r.apparent_encoding         # 设置返回内容的字符集编码
        r.raise_for_status()                     # 状态码不等于 200 抛出异常
        return r.text                            # 返回网页的文本内容
    except Exception as error:
        print(error)
        return None


def parser(html):
    """解析函数：用 BeautifulSoup(lxml) + CSS 选择器提取表格数据"""
    soup = BeautifulSoup(html, "lxml")          # HTML 转换为 soup 对象
    out_list = []                               # 解析函数输出数据的列表
    for row in soup.select("table>tbody>tr"):   # 循环遍历 tr
        td_html = row.select("td")              # 获取 td
        if len(td_html) < 6 or td_html[0].text.strip() == "名次":  # 跳过表头等非数据行
            continue
        row_data = [
            td_html[1].text.strip(),             # 学校名称
            td_html[2].text.strip(),             # 总分
            td_html[3].text.strip(),             # 全国排名
            td_html[4].text.strip(),             # 星级排名
            td_html[5].text.strip(),             # 办学层次
        ]
        out_list.append(row_data)               # 将解析的每行数据插入到输出列表中
    return out_list


def save_csv(item, path):
    """数据存储函数：将 list 数据一次性写入 UTF-8 编码的 CSV 文件"""
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        csv_write = csv.writer(f)               # 创建写入对象
        csv_write.writerow(["学校名称", "总分", "全国排名", "星级排名", "办学层次"])
        csv_write.writerows(item)               # 一次性写入多行


if __name__ == "__main__":
    url = "http://www.bspider.top/gaosan/"
    html = get_html(url)                        # 获取网页数据
    if html:
        out_list = parser(html)                 # 解析网页，输出列表数据
        save_csv(out_list, "data/school.csv")   # 数据存储
        print("爬取完成，共 %d 条大学排名数据，已保存至 data/school.csv" % len(out_list))
        print("前 3 条数据示例：")
        for row in out_list[:3]:
            print(row)

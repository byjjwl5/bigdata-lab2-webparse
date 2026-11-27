"""
案例2：百度新闻爬取
教材：4.3节 P77
目标网址：http://www.bspider.top/baidunews/

爬取百度新闻首页"热点要闻"中的新闻标题及新闻详情页链接，
爬取后的数据保存在 CSV 文件中。

页面结构分析（教材 4.3.2）：
"热点要闻"分为热点新闻和焦点新闻两部分：
  - 热点新闻：由 class 为 "hotnews" 的 div 包裹（焦点访谈等重点新闻）
  - 焦点新闻：由 class 为 "focuslistnews" 的 ul 包裹（列表新闻）
通过 CSS 选择器定位这两部分，提取 <a> 标签的文字（标题）与 href（详情页链接）。

技术路线：复用案例1的 get_html / save_csv 通用函数，只重写解析函数 parser。
"""

import re
import requests
from bs4 import BeautifulSoup
import csv


def clean_text(text):
    """将标题中的换行与多余空白合并为单个空格"""
    return re.sub(r"\s+", " ", text).strip()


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
    """解析函数：提取热点新闻 + 焦点新闻的标题和链接"""
    soup = BeautifulSoup(html, "lxml")          # HTML 转换为 soup 对象
    out_list = []                               # 输出数据列表

    # 第一部分：热点新闻 —— div.hotnews 下的有效链接
    hot = soup.select_one("div.hotnews")
    if hot:
        for a in hot.select("a"):
            title = clean_text(a.get_text(" ", strip=True))
            href = a.get("href", "")
            if title and href and href != "#":
                out_list.append(["热点新闻", title, href])

    # 第二部分：焦点新闻 —— ul.focuslistnews 下的 li > a
    for a in soup.select("ul.focuslistnews li > a"):
        title = clean_text(a.get_text(" ", strip=True))
        href = a.get("href", "")
        if title and href and href != "#":
            out_list.append(["焦点新闻", title, href])

    return out_list


def save_csv(item, path):
    """数据存储函数：将 list 数据一次性写入 UTF-8 编码的 CSV 文件"""
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        csv_write = csv.writer(f)               # 创建写入对象
        csv_write.writerow(["新闻类别", "新闻标题", "详情页链接"])
        csv_write.writerows(item)               # 一次性写入多行


if __name__ == "__main__":
    url = "http://www.bspider.top/baidunews/"
    html = get_html(url)                        # 获取网页数据
    if html:
        out_list = parser(html)                 # 解析网页，输出列表数据
        save_csv(out_list, "data/baidu_news.csv")  # 数据存储
        print("爬取完成，共 %d 条新闻数据，已保存至 data/baidu_news.csv" % len(out_list))
        print("前 3 条数据示例：")
        for row in out_list[:3]:
            print(row)

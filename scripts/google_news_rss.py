#!/usr/bin/env python3
"""
Google News RSS Fetcher
使用Google News原生RSS获取信息，替代不稳定的Twitter/Nitter
"""

import urllib.parse
import feedparser
import json
from datetime import datetime

# 预定义的RSS搜索查询
RSS_QUERIES = {
    "ai": {
        "query": "AI OR LLM OR GPT OR Claude OR 人工智能",
        "lang": "en",
        "hl": "en"
    },
    "frontend": {
        "query": "JavaScript OR TypeScript OR React OR Vue OR WebDev",
        "lang": "en", 
        "hl": "en"
    },
    "tech": {
        "query": "tech news",
        "lang": "en",
        "hl": "en"
    },
    "remote_sensing": {
        "query": "remote sensing site:sciencedirect.com",
        "lang": "zh-CN",
        "hl": "zh-CN"
    }
}

def build_rss_url(query, lang="en", hl="en", when="7d"):
    """构建Google News RSS URL"""
    encoded_query = urllib.parse.quote(query)
    return f"https://news.google.com/rss/search?hl={hl}&gl=US&ceid=US:{lang}&oc=3&q={encoded_query}&when={when}&filter=0"

def fetch_rss(url, max_items=10):
    """获取RSS feed并解析"""
    try:
        feed = feedparser.parse(url)
        items = []
        
        for entry in feed.entries[:max_items]:
            items.append({
                "title": entry.get("title", ""),
                "link": entry.get("link", ""),
                "published": entry.get("published", ""),
                "source": entry.get("source", {}).get("title", ""),
                "summary": entry.get("summary", "")[:200] if entry.get("summary") else ""
            })
        
        return {
            "feed_title": feed.feed.get("title", ""),
            "items": items,
            "count": len(items)
        }
    except Exception as e:
        return {"error": str(e)}

def fetch_topic(topic_key, max_items=10):
    """获取指定主题的新闻"""
    if topic_key not in RSS_QUERIES:
        return {"error": f"Unknown topic: {topic_key}"}
    
    config = RSS_QUERIES[topic_key]
    url = build_rss_url(config["query"], config["lang"], config["hl"])
    
    return fetch_rss(url, max_items)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        topic = sys.argv[1]
        result = fetch_topic(topic)
    else:
        # 默认获取AI新闻
        result = fetch_topic("ai")
    
    print(json.dumps(result, indent=2, ensure_ascii=False))

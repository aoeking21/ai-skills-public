#!/usr/bin/env python3
"""抖音热榜抓取+题材筛选（免费公开接口，无需登录/token）"""
import json, urllib.request, sys
KEYS=['雪','花','冬','春','海','山','湖','风景','情绪','治愈','旅行','日落','星空','雨','秋','樱','梅','草原','云','剧情','转场','电影','氛围','破碎','治愈','名场面','封神']
def main():
    req=urllib.request.Request('https://www.iesdouyin.com/web/api/v2/hotsearch/billboard/word/',headers={'User-Agent':'Mozilla/5.0'})
    d=json.load(urllib.request.urlopen(req,timeout=30))
    words=d.get('word_list',[])
    print(f"热榜 {len(words)} 条 {d.get('active_time','')}")
    picks=[w for w in words if any(k in w['word'] for k in KEYS)]
    print(f"\n适合复刻题材 {len(picks)} 条:")
    for w in picks: print(f"- {w['word']} 热度{w['hot_value']}")
    print("\n热榜前10:")
    for w in words[:10]: print(f"- {w['word']} {w['hot_value']}")
    json.dump(words,open('/tmp/douyin_hot.json','w'),ensure_ascii=False)
if __name__=='__main__': main()

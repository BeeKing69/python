from technews import TechNews
news = TechNews("ithome").get_news_by_page(3)
from datetime import datetime
now = datetime.now()
strTime = now.strftime("%Y-%m-%d %H:%M:%S")
date1 = strTime[:10]  #目前日期
content = news['news_contents']
for key in content:
    mononews = content[key]
    print('新聞標題：', mononews['title'])
    print('新聞連結：', mononews['link'])
    if 'ago' in mononews['date']: mononews['date'] = date1
    print('發布日期：', mononews['date'])
    print('======================================================')

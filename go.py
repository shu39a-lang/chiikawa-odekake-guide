import json,urllib.request,urllib.parse,time
UA={'User-Agent':'JapanDayPlannerData/1.0 (https://github.com/shu39a-lang/chiikawa-odekake-guide)'}
P=dict(hokkaido='北海道',aomori='青森県',iwate='岩手県',miyagi='宮城県',akita='秋田県',yamagata='山形県',fukushima='福島県',ibaraki='茨城県',tochigi='栃木県',gunma='群馬県',saitama='埼玉県',chiba='千葉県',tokyo='東京都',kanagawa='神奈川県',niigata='新潟県',toyama='富山県',ishikawa='石川県',fukui='福井県',yamanashi='山梨県',nagano='長野県',gifu='岐阜県',shizuoka='静岡県',aichi='愛知県',mie='三重県',shiga='滋賀県',kyoto='京都府',osaka='大阪府',hyogo='兵庫県',nara='奈良県',wakayama='和歌山県',tottori='鳥取県',shimane='島根県',okayama='岡山県',hiroshima='広島県',yamaguchi='山口県',tokushima='徳島県',kagawa='香川県',ehime='愛媛県',kochi='高知県',fukuoka='福岡県',saga='佐賀県',nagasaki='長崎県',kumamoto='熊本県',oita='大分県',miyazaki='宮崎県',kagoshima='鹿児島県',okinawa='沖縄県')
def get(host,**q):
    q.update(format='json',formatversion=2,maxlag=5)
    for t in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(f'https://{host}/w/api.php?'+urllib.parse.urlencode(q),headers=UA),timeout=30))
        except Exception as e: time.sleep(5*(t+1)); err=e
    print('ERR',err); return {}
V=json.load(open('venues.json')); res={}
def pages(d): return [dict(title=p['title'],qid=p.get('pageprops',{}).get('wikibase_item'),c=[(c['lat'],c['lon']) for c in p.get('coordinates',[])][:1],i=p.get('index',0)) for p in d.get('query',{}).get('pages',[]) if not p.get('missing')]
for pid,en,ja in V:
    r=pages(get('ja.wikipedia.org',action='query',titles=ja,redirects=1,prop='coordinates|pageprops'))
    r+=sorted(pages(get('ja.wikipedia.org',action='query',generator='search',gsrsearch=ja+' '+P[pid],gsrlimit=4,prop='coordinates|pageprops',colimit='max')),key=lambda x:x['i'])
    r+=sorted(pages(get('en.wikipedia.org',action='query',generator='search',gsrsearch=en,gsrlimit=2,prop='coordinates|pageprops',colimit='max')),key=lambda x:x['i'])
    res[pid+'|'+en]=r; time.sleep(.2)
q=sorted({x['qid'] for r in res.values() for x in r if x['qid']}); W={}
for i in range(0,len(q),50):
    for k,e in get('www.wikidata.org',action='wbgetentities',ids='|'.join(q[i:i+50]),props='claims|labels',languages='ja|en').get('entities',{}).items():
        for c in e.get('claims',{}).get('P625',[])[:1]:
            v=c['mainsnak'].get('datavalue',{}).get('value'); 
            if v: W[k]=(round(v['latitude'],6),round(v['longitude'],6))
for (pid,en,ja) in V:
    print('ROW '+json.dumps([pid,en,ja,[[x['title'],x['qid'],W.get(x['qid']),x['c'][:1]] for x in res[pid+'|'+en]]],ensure_ascii=False))

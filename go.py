import json,urllib.request,urllib.parse,time
def get(u):
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'JapanDayPlannerData/1.0 (https://github.com/shu39a-lang/chiikawa-odekake-guide)'}),timeout=30))
        except Exception as e: err=e; time.sleep(3)
    return None
I=json.load(open('in.json')); D=I['D']
for k,a in I['G'].items():
    r=get('https://msearch.gsi.go.jp/address-search/AddressSearch?q='+urllib.parse.quote(a)) or []
    print('GEO',json.dumps([k,a,D.get(k),[(x['properties']['title'],x['geometry']['coordinates'][::-1]) for x in r[:2]]],ensure_ascii=False))
    if r: D[k]=r[0]['geometry']['coordinates'][::-1]
for k,t in I['T'].items():
    r=get('https://ja.wikipedia.org/w/api.php?action=query&format=json&formatversion=2&prop=coordinates&redirects=1&titles='+urllib.parse.quote(t)); c=r['query']['pages'][0].get('coordinates'); print('WIKI',k,t,c)
    if c: D[k]=[c[0]['lat'],c[0]['lon']]
for k,p in D.items():
    r=get(f'https://mreversegeocoder.gsi.go.jp/reverse-geocoder/LonLatToAddress?lat={p[0]}&lon={p[1]}') or {}
    x=r.get('results') or {}
    print('PT',json.dumps([k,p,x.get('muniCd'),x.get('lv01Nm')],ensure_ascii=False)); time.sleep(.1)

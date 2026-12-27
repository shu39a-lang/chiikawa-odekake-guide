import json,urllib.request,urllib.parse,re,html
def get(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Macintosh) JapanDayPlannerData/1.0'}),timeout=30); return r.read().decode('utf-8','replace')
ADDR={"Ramen Yoroiya":"東京都台東区浅草1-36-7","Inshotei":"東京都台東区上野公園4-59","IPPUDO Ueno-hirokoji":"東京都台東区上野3-17-5","Gion Tempura Endo":"京都府京都市東山区小松町566","Chibo Dotonbori":"大阪府大阪市中央区道頓堀1-5-5","Nagata-ya":"広島県広島市中区大手町1-7-19","Kakinohazushi Tanaka":"奈良県奈良市東向中町5-2"}
def geo(a):
    try: return [(x['properties']['title'],x['geometry']['coordinates'][::-1]) for x in json.loads(get('https://msearch.gsi.go.jp/address-search/AddressSearch?q='+urllib.parse.quote(a)))[:2]]
    except Exception as e: return str(e)
for pid,en,ja,u in json.load(open('shops.json')):
    try:
        t=html.unescape(get(u)); ll=re.findall(r'(3[0-9]\.\d{4,}|2[4-9]\.\d{4,})\D{1,12}(1[2-4]\d\.\d{4,})',t)[:3]
        x=re.sub(r'\s+',' ',re.sub(r'<script.*?</script>|<[^>]+>',' ',t,flags=re.S)); ad=re.findall(r'.{0,25}(?:〒? ?\d{3}-\d{4}|-ku,|-cho,|[区市][^ ]{1,12}\d+[-−丁]).{0,60}',x)[:4]
    except Exception as e: ll=[];ad=['ERR '+str(e)]
    print('ROW',json.dumps([en,ja,ll,ad,geo(ADDR[en]) if en in ADDR else ''],ensure_ascii=False))

import sqlite3, urllib.request, urllib.error, json, time, sys
db=sqlite3.connect('file:profile/.n8n/database.sqlite?mode=ro',uri=True)
def state():
    s=db.execute("select staticData from workflow_entity where id='LocalWeeklyTest1'").fetchone()[0]
    return json.loads(s or '{}').get('global',{}).get('redirectBaselines',{}).get('sample-migration',{})
def test(day,status,ok,outcome,baseline,partial=False):
    old=state()
    req=urllib.request.Request('http://127.0.0.1:27684/webhook/mock-weekly-test',json.dumps(dict(day=day,status=status,ok=ok,partial=partial)).encode(),{'Content-Type':'application/json'})
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req,timeout=45) as r:
            body=r.read().decode()
    except urllib.error.HTTPError as e:
        body=e.read().decode()
    time.sleep(.5)
    eid,mode,st=db.execute('select id,mode,status from execution_entity order by id desc limit 1').fetchone()
    s=state()
    print(eid,mode,st,day,body[:220],s.get('runId'),s.get('states'),flush=True)
    assert mode=='webhook' and s['runId']=='week'+str(baseline)
    if outcome=='error':
        assert st=='error' and old==s
        assert 'Slack rejected delivery' in db.execute('select data from execution_data where executionId=?',(eid,)).fetchone()[0]
    else:
        assert st=='success' and outcome in body
        if outcome=='HOLD': assert old==s
if sys.argv[1]=='seed':
    test(5,200,True,'SEEDED',5)
    test(12,404,False,'error',5)
else:
    assert state()['runId']=='week5'
    test(12,404,True,'NEW_ISSUES',12)
    test(12,404,True,'HOLD',12)
    test(19,404,False,'QUIET',19)
    test(26,200,True,'HOLD',19,True)
    test(26,200,True,'RECOVERED',26)

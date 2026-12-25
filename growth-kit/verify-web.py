import subprocess as sp, pathlib,json,copy
for name in ('register-watch', 'storefront-queue', 'mobile-release'):
    path = pathlib.Path('growth-kit', name)
    cmd=(path/'README.md').read_text().split('```sh\n')[1].splitlines()[0].split()
    run=lambda c:sp.run(c,cwd=path,capture_output=True)
    r=run(cmd)
    assert r.returncode==0,r.stderr
    if cmd[0]=='node': continue
    assert r.stdout==next(path.glob('expected.*')).read_bytes()
    d=json.loads((path/'input.json').read_text())
    def check(obj,token=None):
        import tempfile
        with tempfile.NamedTemporaryFile('w') as f:
            json.dump(obj,f)
            f.flush()
            res=run(cmd[:-1]+[f.name])
            if token is None: assert res.returncode and b'HOLD' in res.stderr
            else: assert not res.returncode and token in res.stdout
    for bad in [{},[],None,{k:[] for k in d}]: check(bad)
    if 'watch' in d:
        d['editions'][1]['rows']=d['editions'][0]['rows']
        check(d,b'[]')
        d['editions'][1]['complete']=False
        check(d)
    elif 'captures' in d:
        del d['captures'][0]['finalUrl']
        check(d,b'destination')
        d['captures'].pop()
        check(d)
    else:
        d['observations']=d['observations'][:2]
        check(d,b'source_row')
        del d['observations'][1]['values']['currency']
        check(d,b'unresolved')
        d['observations'][0]['key']['plan']='=unsafe'
        check(d)
    print(path,'passed')

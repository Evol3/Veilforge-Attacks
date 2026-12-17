# commit only my paths; NOTES/README/ROSTER additions are applied on top of HEAD via the index so another worker's uncommitted edits are never committed
import sys, subprocess, json, os
R='/workspace/Veilforge-Attacks'
def g(*a,check=True,inp=None):
    p=subprocess.run(['git','-C',R]+list(a),capture_output=True,text=True,input=inp)
    if check and p.returncode: raise SystemExit('git %s failed: %s %s'%(a,p.stdout,p.stderr))
    return p.stdout
def stage_text_append(path, addition, anchor=None):
    # build new content = HEAD content + addition (inserted after anchor line block if given, else appended)
    head=g('show','HEAD:'+path,check=False) if g('cat-file','-e','HEAD:'+path,check=False)=='' else ''
    try: head=g('show','HEAD:'+path)
    except SystemExit: head=''
    new=dedupe(insert(head,addition,anchor))
    sha=g('hash-object','-w','--stdin',inp=new).strip()
    g('update-index','--add','--cacheinfo','100644,%s,%s'%(sha,path))
    # also apply to working tree
    wt=open(R+'/'+path).read() if os.path.exists(R+'/'+path) else ''
    if addition.strip() not in wt: wt=insert(wt,addition,anchor)
    open(R+'/'+path,'w').write(dedupe(wt))
def dedupe(t):
    seen=set(); out=[]
    for l in t.split('\n'):
        if l.startswith('- **') and l in seen: continue
        seen.add(l); out.append(l)
    return '\n'.join(out)
def insert(text,addition,anchor):
    if anchor and anchor in text:
        i=text.index(anchor)+len(anchor); return text[:i]+addition+text[i:]
    return text.rstrip('\n')+'\n'+addition
def stage_full(path, content):
    sha=g('hash-object','-w','--stdin',inp=content).strip()
    g('update-index','--add','--cacheinfo','100644,%s,%s'%(sha,path)); open(R+'/'+path,'w').write(content)
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1]))
    # 1 rebase onto origin (autostash keeps the other worker's uncommitted edits)
    print(g('pull','--rebase','--autostash','origin','main'))
    for p in cfg.get('paths',[]): g('add','-A','--',p)
    for a in cfg.get('appends',[]): stage_text_append(a['path'],a['text'],a.get('anchor'))
    for f in cfg.get('full',[]): stage_full(f['path'],open(f['src']).read())
    staged=g('diff','--cached','--name-only').split()
    bad=[s for s in staged if not any(s.startswith(p.rstrip('/')) for p in cfg.get('paths',[])+[a['path'] for a in cfg.get('appends',[])]+[f['path'] for f in cfg.get('full',[])])]
    if bad: raise SystemExit('foreign staged paths: %s'%bad)
    g('commit','-F',cfg['msgfile'])
    for k in range(3):
        p=subprocess.run(['git','-C',R,'push','origin','HEAD:main'],capture_output=True,text=True)
        if p.returncode==0: break
        print(g('pull','--rebase','--autostash','origin','main'))
    else: raise SystemExit('push failed '+p.stderr)
    print('COMMITTED '+g('log','-1','--format=%h').strip())

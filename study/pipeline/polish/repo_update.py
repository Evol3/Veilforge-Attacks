
# usage: repo_update.py <notes_file or -> dir1 dir2 ...   (updates README cell column, appends NOTES entry, copies scripts)
import sys, json, re, shutil, glob, os
R='/workspace/Veilforge-Attacks/'
nf=sys.argv[1]; dirs=sys.argv[2:]
rd=open(R+'README.md').read()
bq=chr(96); line='- '+bq+'signature/'+bq+' character-specific signature skills and ultimates for SSR, UR and LR characters\n'
rd=rd.replace(line+line,line,1)
for d in dirs:
    m=json.load(open(R+d+'/meta.json'))
    pat=re.compile(r'(\| \['+re.escape(d)+r'\]\('+re.escape(d)+r'/\) \|[^\n]*)')
    mm=pat.search(rd)
    if not mm: print('no README row for',d); continue
    row=mm.group(1)
    new=re.sub(r'\| \d+x\d+ \|', '| %dx%d |'%(m['cell']['w'],m['cell']['h']), row, count=1)
    rd=rd.replace(row,new)
open(R+'README.md','w').write(rd)
if nf!='-':
    entry=open(nf).read()
    n=open(R+'NOTES.md').read().rstrip('\n')+'\n'+entry.strip()+'\n'
    open(R+'NOTES.md','w').write(n)
os.makedirs(R+'study/pipeline/polish',exist_ok=True)
for f in glob.glob('/workspace/fx-work/polish/*.py'): shutil.copy(f,R+'study/pipeline/polish/')
print('ok')

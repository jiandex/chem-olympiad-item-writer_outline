import zipfile,json,collections,re
z=zipfile.ZipFile(r"C:\Users\Jiandenya\Documents\deepseek-harness\chatroom\chem-olympiad-item-writer_outline\refsession\dsh-session-session-bbd3186e-68f1-481e-8a9a-9c7547100c0c.zip")
path='session.v4.jsonl'
counts=collections.Counter(); msgs=[]
for line in z.open(path):
 try:o=json.loads(line)
 except:continue
 typ=o.get('type',''); counts[typ]+=1
 if typ in ('message','message/update','turn/message','agent/message') or 'message' in typ:
  d=o.get('data',o)
  role=d.get('role') or d.get('message',{}).get('role')
  txt=d.get('content') or d.get('message',{}).get('content')
  if isinstance(txt,list): txt=' '.join(str(x.get('text','')) for x in txt if isinstance(x,dict))
  if isinstance(txt,str) and txt: msgs.append((o.get('seq'),o.get('time'),role,txt[:300]))
print('COUNTS',counts.most_common(30)); print('candidate msgs',len(msgs));
for r in msgs[:15]:print('MSG',r)

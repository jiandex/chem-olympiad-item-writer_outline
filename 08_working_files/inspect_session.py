import zipfile,json
z=zipfile.ZipFile(r"C:\Users\Jiandenya\Documents\deepseek-harness\chatroom\chem-olympiad-item-writer_outline\refsession\dsh-session-session-bbd3186e-68f1-481e-8a9a-9c7547100c0c.zip")
for i,line in enumerate(z.open('session.v4.jsonl')):
    if i>=3: break
    try:
        o=json.loads(line)
        print(json.dumps({k:o.get(k) for k in list(o)[:12]},ensure_ascii=False)[:5000])
    except Exception as e: print('ERR',e,repr(line[:300]))

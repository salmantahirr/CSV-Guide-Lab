import subprocess,sys
for file,status in [('bad.csv',1),('good.csv',0),('missing.csv',2)]:
    r=subprocess.run([sys.executable,'check.py',file],capture_output=True,text=True)
    assert r.returncode==status
    print(file,status,r.stdout)

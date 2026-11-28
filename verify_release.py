from pathlib import Path
import json, csv, hashlib
r=Path(__file__).resolve().parent
manifest=json.loads((r/'protocol/manifest-sha256.json').read_text())
for name,digest in manifest.items():
 assert hashlib.sha256((r/'protocol'/name).read_bytes()).hexdigest()==digest,name
rows=list(csv.DictReader((r/'results/run-results.csv').open()))
assert len(rows)==48
for row in rows:
 p=r/'runs'/row['run_id'];assert (p/'response.spl').is_file()
 score=json.loads((p/'score.json').read_text())
 assert score['answer_pass']==(row['answer_pass']=='True')
 assert score['execution_pass']==(row['execution_pass']=='True')
assert sum(x['answer_pass']=='True' for x in rows if x['condition']=='A')==10
assert sum(x['answer_pass']=='True' for x in rows if x['condition']=='B')==23
print('PASS: frozen file hashes, 48 query/score pairs, A 10/24 and B 23/24. Raw-data reference derivation is not part of this public check.')

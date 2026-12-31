s=$1; job=$(python3 -c "import json;print(json.load(open('submit-$s.json'))['jobId'])")
curl -s -m 30 <AGORA_ENDPOINT>/api/affiliate/job/$job -o job-$s.json
python3 -c "
import json;j=json.load(open('job-$s.json'));st=j.get('status');print('$s',st,j.get('error'))
if st not in ('running','queued'):
  d=j.get('result') or {};c=d.get('answerCard',{});print(d.get('ok'),d.get('error'),c.get('apiMeta'));open('FOCUS-BRAIN-$s.md','w').write(c.get('content',''));print(len(c.get('content','')))"

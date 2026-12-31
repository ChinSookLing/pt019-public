s=$1; cd /workspace/work/sweep/grey2/glm
r=$(curl -s -m 60 -X POST <AGORA_ENDPOINT>/api/affiliate/send_async -H 'Content-Type: application/json' --data-binary @rv-$s.json); echo "$r"
job=$(echo "$r" | python3 -c "import sys,json;print(json.load(sys.stdin)['jobId'])")
for i in $(seq 1 115); do sleep 10; curl -s -m 30 <AGORA_ENDPOINT>/api/affiliate/job/$job -o job-$s.json; st=$(python3 -c "import json;print(json.load(open('job-$s.json')).get('status'))" 2>/dev/null); [ "$st" = running ] || [ "$st" = queued ] || break; done
python3 -c "
import json;j=json.load(open('job-$s.json'));print(j.get('status'),j.get('error'));d=j.get('result') or {};c=d.get('answerCard',{});print(d.get('ok'),d.get('error'),c.get('apiMeta'));open('RV-GREY2-$s.md','w').write(c.get('content',''));print(len(c.get('content','')))"

"""أخطاء إملائية صُححت: لا تعود إلى نصوص الموقع."""
from pathlib import Path
import re
R=Path(__file__).resolve().parents[1]
BAD=['لجنة التحفيزية والمتابعة','جاري ال','فخورين','دافية','هالأسبوع','حضرتوا','ياخذ','تمتلي ','فاضية','الجاية','اكتب شي ','السما ','انشاء الله','إنشاء الله','لاكن','هاذا','هذة','الذى']
bad=[]
for f in ('term.html','index.html') :
 s=re.sub(r'base64,[A-Za-z0-9+/=]+','',(R/f).read_text());s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
 for w in (BAD if f=='term.html' else BAD[:1]):
  if w in s:bad.append((f,w))
 if f=='term.html' and re.search(r"(?<![\u0600-\u06FF])باقي(?= ?(\$|'\+))",s):bad.append((f,'باقي'))
assert not bad,bad
print('spelling ok')

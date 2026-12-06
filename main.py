import math
import os
import json
i, rows = json.load(open('/input/'+os.listdir('/input/')[0])).values(); i = d = ()
for row in rows:
    a,*s,row,n,w,s,rows=row.values(); i +=(50*rows[-1]/(rows[0] + 1),)*(s>90)
    if row < 25e3:d+=(50*max(-3,min(50*math.log((sum(rows[-3:])+45)/(sum(rows[-10:][:3])+45))/7,14))/(1+3/min(s,7))-196*max(-3,min(50*math.log((sum(rows[-3:])+45)/(sum(rows[-s:][:3])+45))/max(1,min(s,14)-3),14))/(1+4/min(s,14))+(255*(s<5)-705)*math.log(((rows[-1],min(sorted(rows[-3:])[1],row*(s<6)+3*sorted(rows[-10:-3])[3]+100))[s>=3]+20)/(100000-row))+(365*(s<5)+35*max(0,min(50*math.log((sum(rows[-3:])+45)/(sum(rows[-s:][:3])+45))/max(1,min(s,14)-3),14))/(1+4/min(s,14))+100)*math.log((row+100)/(n+3)/w)+635*math.log((sum(rows[-7:])+70)/(rows[-1]+10))+320*(s<15)+620*(s==2)+1245*(s<5)+35*max(0,4<len(rows:=[100*math.log(s/(s:=row+15))** 2-10 for row in rows if row][1:]) and sum(rows)/len(rows)), a),
s=sorted(i or(50,))[len(i)//2]; json.dump([value for key, value in sorted(d)][:2*(s>=41)+4*(s>=47)+4*(s>=57)], open('/output/'+os.listdir('/input/')[0][:-2]+'out',"w"))
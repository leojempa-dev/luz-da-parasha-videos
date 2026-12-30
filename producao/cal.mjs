import {HDate,HebrewCalendar,flags,months} from '@hebcal/core';
import * as L from '@hebcal/leyning';
import fs from 'fs';
const out=[];const D=['domingo','segunda-feira','terça-feira','quarta-feira','quinta-feira','sexta-feira','Shabat'];
for(let t=new Date(2026,11,27),i=0;i<300;i++,t=new Date(t.getFullYear(),t.getMonth(),t.getDate()+1)){
 const h=new HDate(t),sat=new HDate(new Date(t.getFullYear(),t.getMonth(),t.getDate()+6-t.getDay()));
 let s=sat,sd=HebrewCalendar.getSedra(sat.getFullYear(),false),p=sd.lookup(s);let g=0;
 while(p.chag&&g++<4){s=s.add(7,'d');p=HebrewCalendar.getSedra(s.getFullYear(),false).lookup(s)}
 const r=L.getLeyningForParsha(p.parsha),n=t.getDay()+1,a=r.fullkriyah[String(n)];
 out.push({data:`${t.getFullYear()}-${String(t.getMonth()+1).padStart(2,'0')}-${String(t.getDate()).padStart(2,'0')}`,dia:D[t.getDay()],hebraica:h.render('en'),parasha:p.parsha.join('-'),alia:n,livro:a.k,de:a.b,ate:a.e,...(g?{obs:'Shabat festivo: leitura da próxima parashá'}:{})})}
fs.writeFileSync('calendario.json',JSON.stringify(out,null,0).replace(/\},/g,'},\n'));for(const o of out.slice(0,22))console.log(Object.values(o).join(' | '));console.log(out.filter(o=>o.obs).map(o=>o.data+' '+o.parasha).join(', '));

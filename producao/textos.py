# textos do YouTube por dia, com as conexões; grava o arquivo e um json para os posts
import json
P='Parashá Vaerá'
V=[
("SÁBADO, 2 de janeiro","Os códigos por trás dos tijolos sem palha 🧱 | Parashá Shemot","Parashá Shemot · 7ª aliá · Êxodo 5:1 – 6:1","2 de janeiro de 2027 · 23 de Tevet 5787","Moisés fez tudo certo. E a vida do povo ficou ainda pior. Você já passou por isso?","Isaías 27:13 · o grande shofar chama quem estava perdido no Egito","Mateus 22:32 · “Eu sou o Deus de Abraão, de Isaque e de Jacó”","às vezes, piora antes de melhorar.","Moisés levou a dor dele para Deus. Fale com Deus, do seu jeito, sobre o que está pesado.","Do que você não vai desistir?","Êxodo 5:1 – 6:1, 3:6 e 7:5 · Isaías 27:13 · Mateus 22:32.","#parasha #shemot"),
]
o=open('/home/user/parasha-shorts/textos-semana-vaera.md').read()
import re
bl=re.findall(r"## (.+?)\n\n\*\*Título\*\*\n\n```\n(.+?)\n```\n\n\*\*Descrição\*\*\n\n```\n(.+?)\n```",o,re.S);assert len(bl)==7
H=["Ezequiel 28:25–26 · Deus junta o povo espalhado","Ezequiel 29:21 · a família de Israel renasce","Ezequiel 29:21 · “Vou abrir a sua boca”","Ezequiel 29:3 · o Faraó dizia: “O rio é meu”","Ezequiel 29:6 · “Todos no Egito vão saber”","Ezequiel 29:6–7 · o Egito, um apoio que quebra","Isaías 66:2 · Deus olha para o humilde"]
B=["Lucas 22:20 · Yeshua e a taça da nova aliança","Mateus 1:1–17 · a família de Yeshua","Lucas 21:15 · “Boca e sabedoria”","João 2:1–11 · a água que virou vinho","Lucas 11:20 · Yeshua e o “dedo de Deus”","Romanos 9:17 · Paulo repete o final desta leitura","João 12:24 · o grão de trigo"]
out=[]
for d,t,l,dt,i,h,b,e,p,q,f,tg in V:
    out.append((d,t,f"📖 {l}\n📅 {dt}\n\n{i}\n\n📜 Conexão com a Haftará: {h}\n🕊️ Conexão com a Brit Hadashá: {b}\n\n✨ Ensinamento do dia: {e}\n🕯️ Prática relacionada à leitura do dia: {p}\n❓ {q} Responda nos comentários.\n\n🔔 Inscreva-se em @LuzDaParasha3D\n\nFontes: {f}\nImagens e narração criadas com inteligência artificial.\n\n{tg} #moises #tora #yeshua #shorts"))
for k,(d,t,x) in enumerate(bl):
    x=x.replace("\n✨ Ensinamento",f"\n📜 Conexão com a Haftará: {H[k]}\n🕊️ Conexão com a Brit Hadashá: {B[k]}\n\n✨ Ensinamento",1)
    ref=' · '.join(z.split(' · ')[0] for z in (H[k],B[k]))
    x=re.sub(r"(Fontes: .+?)\.\n",lambda m:m[1]+' · '+ref+'.\n',x,count=1).replace('#judaismo','#yeshua')
    out.append((d.split(',')[0].upper()+','+d.split(',')[1],t,x))
s="# Títulos e descrições para o YouTube\n\nTodos às 10:00. Em cada um: miniatura no começo (a capa) · Visibilidade: Programar · Não é para crianças · Uso de IA: Sim\n"
for d,t,x in out:
    assert len(t)<=100; s+=f"\n---\n\n## {d}\n\n**Título**\n\n```\n{t}\n```\n\n**Descrição**\n\n```\n{x}\n```\n"
open('/home/user/parasha-shorts/textos-para-copiar.md','w').write(s);json.dump(out,open('../out/textos.json','w'),ensure_ascii=False)

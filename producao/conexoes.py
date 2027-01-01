# junta Haftará e Brit Hadashá aos roteiros de Vaerá: v1..v7 -> w1..w7
import json,re
H="Conexão com a {Haftará|x}, os Profetas."
B="Conexão com a {Brit|x} {Hadashá|x}, o Novo Testamento."
C={
1:((["Ezequiel diz: Deus vai juntar o povo espalhado, e eles vão morar seguros na terra."],["65","68"],"וישבו עליה לבטח","“Vão morar nela, seguros.”","Ezequiel 28:25–26"),
   (["No jantar da Páscoa, {Yeshua|x} levanta a taça, e diz: esta é a nova aliança."],["67","67"],"הברית החדשה","“A nova aliança.”","Lucas 22:20")),
2:((["Ezequiel diz: vou fazer brotar força para a casa de Israel. A família renasce."],["70","75"],"אצמיח קרן לבית ישראל","“Vou fazer brotar força para a casa de Israel.”","Ezequiel 29:21"),
   (["Mateus também começa com uma lista de nomes: a família de {Yeshua|x}. Deus age dentro de famílias."],["71","71"],"תולדת ישוע","“A família de Yeshua.”","Mateus 1:1–17")),
3:((["Deus diz a Ezequiel: eu vou abrir a sua boca."],["77","77"],"פתחון פה","“Vou abrir a sua boca.”","Ezequiel 29:21"),
   (["{Yeshua|x} promete aos discípulos: eu vou dar a vocês palavras, e sabedoria. Ou seja: você não precisa falar sozinho."],["78","78"],"פה וחכמה","“Boca e sabedoria.”","Lucas 21:15")),
4:((["Ezequiel conta que o Faraó dizia: o rio é meu, fui eu que fiz. Por isso, Deus tocou justo no rio."],["61","81"],"לי יארי","“O rio é meu.”","Ezequiel 29:3"),
   (["No Egito, a água virou sangue. O primeiro sinal de {Yeshua|x} foi transformar água em vinho, numa festa."],["18","18"],"מים · יין","Água · Vinho","João 2:1–11")),
5:((["Ezequiel diz: todos os que moram no Egito vão saber que eu sou Deus."],["87","87"],"וידעו כל ישבי מצרים","“Todos no Egito vão saber.”","Ezequiel 29:6"),
   (["{Yeshua|x} usa a mesma expressão: se eu faço isso pelo dedo de Deus, então o Reino de Deus chegou até vocês."],["88","88"],"אצבע אלהים","“O dedo de Deus.”","Lucas 11:20 · Êxodo 8:15")),
6:((["Ezequiel compara o Egito a um galho de cana: quem se apoia nele, cai."],["92","92"],"משענת קנה","“Um apoio de cana.”","Ezequiel 29:6–7"),
   (["Paulo repete o final desta leitura: para que o meu nome seja contado em toda a terra."],["94","94"],"למען ספר שמי","“Para que contem o meu nome.”","Romanos 9:17 · Êxodo 9:16")),
7:((["Isaías diz: Deus olha para o humilde, que leva a palavra dele a sério."],["95","95"],"וחרד על דברי","“E leva a minha palavra a sério.”","Isaías 66:2"),
   (["{Yeshua|x} também fala do trigo: o grão que cai na terra, e morre, dá muito fruto. Ou seja: quem se entrega não se perde."],["97","96"],"חטה","“O grão de trigo.”","João 12:24")),
}
T={}
for n,(h,b) in C.items():
    t=open(f'v{n}.json').read()
    for x,y in T.get(n,[]):
        assert t.count(x)==1,(n,x,t.count(x));t=t.replace(x,y)
    d=json.loads(t);s=d['scenes'];i=next(k for k,x in enumerate(s) if x.get('label')=='Ensinamento do dia')
    mk=lambda c,ab,l:{"type":"verse","say":[ab]+c[0],"shots":c[1],"label":l,"he":c[2],"pt":c[3],"ref":c[4]}
    s[i:i]=[mk(h,H,"Haftará · Profetas"),mk(b,B,"Brit Hadashá")]
    d['fontes'].append(h[4]+' · '+b[4].split(' · ')[0])
    json.dump(d,open(f'w{n}.json','w'),ensure_ascii=False)

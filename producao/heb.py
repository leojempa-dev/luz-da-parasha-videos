# sons próprios do hebraico (IPA), por palavra
H={'shofar':'ʃofˈaɾ','Yeshua':'jeʃˈua','Hadashá':'xadaʃˈa','Brit':'bɾˈit','Haftará':'haftaɾˈa','Vav':'vˈav','Kuf':'kˈuf','Dalet':'dˈalet','Pê':'pˈej','kabalá':'kabalˈa','Yochéved':'joxˈeved','kavod':'kavˈod','naví':'navˈi','ben':'bˈen','dam':'dˈam','adam':'adˈam','revachá':'ɾevaxˈa','Hagadá':'hagadˈa','pedut':'pedˈut','kaved':'kavˈed','barad':'baɾˈad','davar':'davˈaɾ','Bo':'bˈo','Nachshon':'naxʃˈon','levenim':'levenˈim','banim':'banˈim','lamá':'lˈama','le-má':'lemˈa','Vaerá':'vaeɾˈa','Kaf':'kˈaf','bechor':'bexˈoɾ','amen':'amˈen','vayaamen':'vajaamˈen','chéssed':'xˈesed','Ehyê asher Ehyê':'ehjˈe aʃˈeɾ ehjˈe','Ehyê':'ehjˈe','Emet':'emˈet','leolam':'leolˈam','ha-sné':'hasnˈe','sné':'snˈe','Chorev':'xoɾˈev','Hinêni':'hinˈeni','tevá':'tevˈa','Tevá':'tevˈa','amatá':'amatˈa','HaShem':'haʃˈem','beér':'beˈɛɾ','bará':'baɾˈa','vayar':'vajˈaɾ','nachash':'naxˈaʃ','Mashiach':'maʃˈiax','Pakod pakadti':'pakˈod pakˈad.ti','Moshé':'moʃˈe','ɾashi':'ɾˈaʃi','Shemot':'ʃemˈot','Tsiporá':'tsipoɾˈa','Midian':'midjˈan','Midrash':'midɾˈaʃ','Talmud':'talmˈud','Torá':'toɾˈa','Tehilim':'tehilˈim','Shifrá':'ʃifɾˈa','Puá':'puˈa','parech':'pˈaɾex','Tevet':'tevˈet',
'Yaakov':'jaakˈov','Yosef':'josˈef','pê rach':'pˈe ɾˈax','pê':'pˈe','rach':'ɾˈax','Bet':'bˈet','Resh':'ɾˈeʃ',
'Alef':'ˈalef','Hê':'hˈej','Yud':'jˈud','Mem':'mˈem','Shin':'ʃˈin','Chet':'xˈet','Nun':'nˈun','vav':'vˈav','Tav':'tˈav','Lamed':'lˈamed'}

import re
_L=sorted(H,key=len,reverse=True);_R=re.compile(r'(?<![\wÀ-ÿ])('+'|'.join(map(re.escape,_L))+r')(?![\wÀ-ÿ])')
def marca(line):
    """{mostrado|falado} e palavras soltas -> som hebraico próprio"""
    line=re.sub(r'\{([^|]*)\|([^}]*)\}',lambda m:m[1] if m[1] in H else m[2],line)
    return _R.sub(lambda m:'\u27e6'+H[m[1]]+'\u27e7',line)

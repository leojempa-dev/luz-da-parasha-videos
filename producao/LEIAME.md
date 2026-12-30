# Produção do LuzDaParasha3D
- `calendario.json`: leitura de cada dia (gerado por `cal.mjs` com @hebcal/leyning). Sempre seguir esta tabela; em semanas de festa, conferir à mão.
- `aN.json`: roteiros aprovados. Modelo para os novos.
- Voz: `PAUSA=.75 python3 voz5.py aN.json sN trailer3:x 1.04` (kokoro-onnx, voz pm_alex, tratada em `trailer.py`). Limite: 179 s.
- Cenas: `fila6.py` (Z-Image-Turbo em stable-diffusion.cpp, 576x1024); profundidade: `fundo.py` (Depth-Anything-V2 small).
- Quadros de conferência: `folhat.sh`; vídeo final: `rend.sh`.
- Estilo: sem amarelão, branco/ciano/ferrugem, texturas antigas, nada moderno nas cenas antigas, destaque para "Ensinamento do dia" e "Prática do dia".
- Conferir texto hebraico, contas e fontes antes de gravar.
- Capa: `capa.cjs` + `comcapa.sh` ("DESVENDE OS N CÓDIGOS ESPIRITUAIS / E MUDE SUA VIDA"); entra no 1º segundo do vídeo e vai em `videoThumbnailUrl`.
- Nomes de pessoas e lugares sempre em português, na voz, na tela e no texto do post: Moisés, Jacó, Arão, Zípora, Jetro, Josué, Miriã, Horebe. O hebraico fica só para as palavras que são o código, sempre com a tradução ao lado.

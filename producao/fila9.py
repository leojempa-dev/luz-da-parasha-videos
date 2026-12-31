import subprocess,os,sys,time
ST=" Photorealistic cinematic still from an epic historical film, vertical composition, natural light, dust in the air, shallow depth of field, 35mm film, highly detailed."
M="a weathered Hebrew shepherd in his fifties with a thick dark beard streaked with grey, wearing a worn brown wool robe and a beige cloth head covering"
C=[("01","A thorny desert bush engulfed in bright orange flames at night, its green branches and leaves intact and unburnt inside the fire, sparks rising into a deep starry sky, rocky desert ground."),
("02",f"Wide shot of {M}, holding a long wooden staff, walking with a flock of sheep across a desert valley at golden sunset, mountains behind."),
("03","Exhausted laborers in simple linen clothes carrying mud bricks and pulling ropes at a huge construction site in ancient Egypt, scaffolding, dust, harsh sun, pyramids far away."),
("04",f"Seen from behind, {M}, holding a wooden staff, looks up at a massive rocky mountain at dusk, a small bright fire glowing far away on its slope."),
("05",f"Close-up portrait of {M}, turning his head in wonder, warm firelight on his face, dark blue desert night behind him."),
("06","A majestic giant cedar of Lebanon on a green hill at dawn, golden mist, sun rays through its wide horizontal branches."),
("07","A small humble thorn bush alone on dry cracked desert ground, touched by a single golden ray of light at sunrise, vast empty desert behind."),
("08",f"{M}, barefoot, kneeling on rocky ground before a burning desert bush at night, shielding his face with his robe, a pair of leather sandals on the ground beside him."),
("09","A lone bearded Middle Eastern man in a worn wool cloak walking through a dark windy desert at dusk, cupping in his palm a tiny ancient open clay oil lamp with a small flame, simple terracotta saucer lamp, no metal, no glass, biblical era."),
("10","A young woman in a modern coat standing still on a quiet city street at sunset, looking up at a tree glowing in golden light, blurred people hurrying past."),
("11","An old blank parchment scroll with wooden rollers open on a dark wooden table, lit by a small clay oil lamp, a reed pen beside it, empty parchment without writing, view from above."),
("12","Interior of a grand ancient Egyptian palace hall, tall painted columns, sunbeams falling through high windows, golden throne at the far end, no people."),
("13","A crowd of people in ancient robes standing together at night in the desert, each holding a small clay oil lamp, warm light on their faces, starry sky above.")]
PH="a powerful ancient Egyptian pharaoh with a gold and blue striped headdress and a broad gold collar"
C+=[("14","A large Hebrew family caravan of men, women and children with donkeys and bundles walking across the desert toward the distant green Nile valley at golden hour, seen from behind."),
("15",f"{PH}, sitting on a golden throne in a dark columned hall lit by torches, cold suspicious look, seen from slightly below."),
("16","Two brave ancient Hebrew midwives in simple linen robes and head scarves, one older and one young, Middle Eastern, standing side by side in a dim mud-brick room, empty hands folded in front of them, soft daylight from a small window, a tiny open terracotta clay oil lamp on a mud shelf behind, determined kind faces, no metal, no glass, no lantern, biblical era."),
("17","A busy ancient Hebrew village of mud-brick houses beside the Nile at sunrise, many families and children in the lanes, palm trees, smoke from clay ovens, high view."),
("18","A woven papyrus basket sealed with pitch floating among tall green reeds on the calm Nile river at sunrise, soft golden mist, no people."),
("19","A young Hebrew girl about ten years old in a simple long linen dress hiding behind tall river reeds, watching the river with hope, morning light."),
("20","An elegant ancient Egyptian princess in a white linen dress and gold collar kneeling at the muddy edge of the Nile among tall reeds, leaning forward and stretching her bare arm toward a papyrus basket floating on the water surface in the foreground, the basket rests in the water, sunrise mist."),
("21","A Hebrew mother in a simple robe holding her newborn baby wrapped in cloth inside a dark mud-brick room, the room filled with warm golden light, tender."),
("22","A young bearded prince in fine Egyptian linen clothes standing on a ridge, looking down with sorrow at laborers working in a dusty brick field in ancient Egypt."),
("23","A stone water well in the desert of Midian at golden hour, sheep drinking from a trough, a few shepherd women with jars, a tired traveler sitting beside the well."),
("24","A lone fugitive in a dusty cloak walking away across endless desert dunes at sunrise, long shadow, footprints in the sand, seen from behind."),
("26","A small green thorn bush far away in the middle of a vast quiet desert valley at blue twilight, wrapped in a soft gentle pale flame, calm steady glow, green leaves intact, a tiny lone shepherd silhouette standing at a distance, serene, peaceful, muted colors, wide shot."),
("40","A long dark brown snake raising its head on desert sand in the foreground, behind it an old bearded shepherd in a worn brown wool robe and cream head wrap stepping back in fear with empty hands, rocky mountain, blue dusk, biblical era."),
("41","Ancient Israelite elders with grey beards, Middle Eastern, wearing simple linen robes and head cloths, sitting close together in a dim mud-brick room listening intently with hope, a small clay oil lamp on the ground, no glass, no metal, biblical era."),
("45","A dying old man with a white beard lying on a low simple wooden bed with linen sheets inside a windowless mud-brick chamber in ancient Egypt, holding the hand of a younger bearded man who leans in to listen, family standing in shadow behind, warm light of a small clay oil lamp, solemn and tender, no window, no glass, biblical era."),
("42","Close view of an old shepherd's weathered hand firmly gripping a long plain wooden staff planted in desert sand, brown wool sleeve, mountain blurred behind, blue dusk light, no snake."),
("44","An old bearded shepherd in a brown wool robe and cream head wrap kneeling on a rocky mountainside at night, looking up at a starry sky, one hand on his chest, humble and uncertain expression, soft light on his face, no fire, biblical era."),
("28","Wide shot of a green thorn bush burning in a rocky desert valley at blue dusk, the whole bush wrapped in many soft translucent golden flames, tall flames rising through all of its branches, green leaves still visible inside the fire and not burnt, warm light on the surrounding stones and sand, mountain silhouette behind, wide empty space around the bush, calm, reverent, no people, no logs, no smoke."),
("27","A green thorn bush in a rocky desert at blue twilight, seen from a respectful distance, calm slender golden flames rising gently among its branches and above it, the leaves stay fresh and green and unburnt, a faint soft glow on the sand, quiet serene holy atmosphere, muted colors, no smoke, no sparks, no people."),
("25","A crowd of exhausted ancient Israelite slaves, Semitic Middle Eastern men and women with olive skin, curly dark hair and beards, wearing torn dusty linen tunics and head cloths, looking up to the night sky, some hands raised, soft moonlight breaking through dark clouds above, mud brick walls behind them, ancient Egypt.")]
A="an elderly Middle Eastern man with a long white beard, wearing a cream linen robe and a white cloth head wrap"
C+=[("50",f"Two elderly brothers embracing with deep emotion in a rocky desert valley at the foot of a mountain, one is {M}, the other is {A}, eyes closed, both faces visible in the upper half, soft blue dawn light, biblical era."),
("51",f"{M}, holding a long wooden staff, leading a grey donkey that carries his wife in a dusty blue robe and two small boys, crossing a vast rocky desert at early morning, wide shot, biblical era."),
("52",f"{A}, walking alone across a vast rocky desert toward a distant mountain, hopeful smile, wind in his robe, footprints behind him, pale morning light, biblical era."),
("53","A large crowd of ancient Israelite men, women and children, Middle Eastern, in simple dusty linen tunics and head cloths, in the lane of a mud-brick village, faces full of tears and joy and hope, some bowing their heads, soft dawn light, biblical era, no glass, no metal."),
("54","An ancient Middle Eastern Hebrew father with a dark beard in a simple linen robe standing with his hand on the shoulder of his young firstborn son about ten years old, both looking at the horizon at dawn, mud-brick houses behind, tender and proud, biblical era."),
("55","Two middle-aged brothers in modern casual jackets hugging warmly at the open front door of a simple house in the evening, soft light from inside, emotional reunion, present day.")]
C+=[("60","Exhausted ancient Israelite slaves, Semitic Middle Eastern men with olive skin and dark beards in torn dusty linen tunics, kneeling in mud and pressing wet clay into wooden brick molds, long rows of mud bricks drying on the ground, one tired man in front looking up, harsh dusty light, ancient Egypt, biblical era, no glass."),
("61",f"{M} and {A} standing side by side with a plain wooden staff in a vast dark Egyptian throne hall, seen from behind, facing {PH} seated far away on a high throne between tall columns, dramatic light beam, biblical era."),
("62",f"A group of angry exhausted Israelite workmen in dusty torn linen tunics confronting {M}, who lowers his eyes in sorrow, dusty street outside a huge Egyptian stone gate, late afternoon, biblical era."),
("63","An exhausted ancient Israelite father in a dusty linen tunic sitting on the ground at the end of the day beside stacks of mud bricks, hugging his two small children, tender, soft blue dusk light, ancient Egypt, biblical era."),
("64","A middle-aged man in a simple modern sweater sitting alone on the edge of his bed at dawn, eyes closed, hands together in quiet prayer, soft first light through the window, present day."),
("65","Close view of the strong weathered hands of an ancient Israelite slave opening as broken ropes fall from his wrists, dust in the air, soft sunrise light behind, biblical era, no metal."),
("66",f"{M}, standing with an open hand and speaking with hope to a crowd of exhausted Israelite slaves in dusty tunics who look down at the ground without listening, brick field in ancient Egypt, grey morning light, biblical era."),
("67","Four simple ancient handmade clay cups in a row on a rough dark wooden table, dark red wine inside, soft side light, dark background, biblical era, no glass, no metal."),
("68","A great multitude of ancient Israelite families walking free out of a huge Egyptian stone gate toward the open desert at sunrise, seen from high above, dust and long shadows, biblical era.")]
MO="a middle-aged person in simple modern clothes"
C+=[("70","A large ancient Israelite family of four generations sitting close together in a mud-brick courtyard at dusk, a very old white-bearded grandfather in the center, parents, young children around him, warm soft light, biblical era, no glass, no metal."),
("71","Close view of a very old weathered hand resting in blessing on the head of a young Israelite child with curly dark hair, simple linen clothes, soft side light, dark mud-brick room, biblical era."),
("72","A young ancient Israelite bride in a simple cream linen dress and veil walking beside her strong bearded brother in a brown tunic, both smiling, mud-brick village lane at golden dawn, biblical era, no glass."),
("73","A modern grandmother and her adult grandchild sitting on a sofa looking together at an old photo album, tender smile, soft window light, present day."),
("75",f"{M} and {A} walking side by side toward the viewer on a dusty road, one holding a plain wooden staff, a huge ancient Egyptian city behind them, determined calm faces, early morning light, biblical era."),
("76",f"Close-up portrait of {M}, eyes looking up with quiet courage, first morning light on his wrinkled face, dark blurred Egyptian columns behind, biblical era."),
("77",f"{A}, speaking with one raised open hand in an Egyptian throne hall, while {M} stands silently just behind him holding a wooden staff, light beam from above, biblical era."),
("78","An elderly woman in simple modern clothes learning to paint at a small easel by a bright window, concentrated and joyful, present day."),
("80","A plain long wooden staff lying alone on the polished stone floor of a dark Egyptian throne hall, astonished Egyptian priests in white linen standing back in the shadows, one beam of light on the staff, biblical era, no snakes."),
("81",f"{A}, stretching a long wooden staff over the wide Nile river at dusk, the water has turned dark brownish rust, reeds and Egyptian temples in the distance, heavy sky, solemn, biblical era."),
("82","A single green frog sitting on a wet stone at the edge of the Nile river, huge Egyptian palace steps blurred behind, blue dusk light, close view, biblical era."),
("84","An adult son in simple modern clothes embracing his elderly mother in a small kitchen, gratitude, soft evening light, present day."),
("85","Two ancient Egyptian court magicians with shaved heads in white linen robes kneeling on dry ground, staring in fear and wonder at a cloud of fine dust rising from the earth, palace behind, biblical era."),
("86",f"Close view of {A} striking dry cracked ground with the end of a wooden staff, a cloud of fine dust rising, low angle, soft cold light, biblical era."),
("87","A peaceful green valley with mud-brick houses, palm trees and grazing sheep in calm soft sunlight, while far behind on the horizon a dark brown storm cloud covers an Egyptian city, wide shot, biblical era."),
("88","Close view of the open hands of a person in a modern sweater gently holding one tiny wild flower, soft morning light, present day."),
("91",f"{M}, throwing a handful of dark ash up into the sky with one hand, the ash spreading in the wind, an ancient brick kiln beside him and Egyptian guards watching, cold evening light, biblical era."),
("92","An ancient Egyptian officer in white linen standing in surprise among healthy brown cows and sheep in a green Israelite village, an Israelite shepherd boy beside the animals, soft light, biblical era."),
("93",f"{MO} looking thoughtfully at their own reflection in a simple bathroom mirror at dawn, serious and honest expression, soft cold light, present day."),
("94","A tremendous hailstorm over ancient Egyptian fields at dusk, large white hailstones falling with streaks of soft fire inside the storm, dark blue clouds, palm trees bending, distant temple, epic wide shot, no people, biblical era."),
("95",f"{M}, seen from behind on a hill outside an ancient Egyptian city, both arms open toward the sky, storm clouds parting and calm light breaking through, biblical era."),
("96","Young green wheat plants bending softly in strong wind, drops of water on the leaves, close view, storm clouds clearing behind, soft light."),
("97","A flattened field of broken dry barley and flax stalks covered with melting white hailstones, ancient Egypt, grey light after a storm, no people."),
("98","A father and his teenage son in simple modern clothes making peace after an argument, the father placing a hand on the son's shoulder at the kitchen table, soft evening light, present day.")]
ORD="70 71 72 73 75 76 77 78 80 81 82 84 85 86 87 88 91 92 93 94 95 96 97 98".split()
D=dict(C);C=[(n,D[n]) for n in ORD]
only=sys.argv[1:]
for n,p in C:
    o=f'img/{n}.png'
    if (only and n not in only) or os.path.exists(o): continue
    t=time.time()
    cmd=['sd/build/bin/sd-cli','--diffusion-model','z-image-turbo-Q4_K_M.gguf','--vae','diffusion_pytorch_model.safetensors','--llm','Qwen3-4B-Q8_0.gguf','-p',p+ST,'--cfg-scale','1.0','--steps','8','-W','576','-H','1024','-s','33','--diffusion-fa','-t','4','-o',o]
    for extra in ([],['--vae-tiling']): # sem mosaico é mais rápido; se faltar memória, repete com mosaico
        r=subprocess.run(cmd+extra,stdout=open(f'img/{n}.log','w'),stderr=subprocess.STDOUT)
        if r.returncode==0 and os.path.exists(o): break
    print(n,r.returncode,round(time.time()-t),'s',flush=True)

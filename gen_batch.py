#!/usr/bin/env python3
import subprocess, os, sys, time

TOOL = [sys.executable, "/app/.agents/plugins/image_generation/scripts/image_generation_tool.py", "generate"]
OUT = "/mnt/agents/output/assets/characters"
SUFFIX = ", full-body character illustration of a relic-personification figure, warm off-white plain background, elegant Chinese fantasy style, muted warm color palette, fine details, standing pose, anime style"

PROMPTS = {
# part5
"shangyangfangsheng": "A stern handsome young man personifying Shang Yang's bronze rectangular sheng measuring vessel of the Qin state, dark bronze and black official robe with gold trim, patterns of Qin seal-script inscriptions and ruler gradations on his sleeves, holding a small rectangular bronze measuring vessel with handle, aura of strict law and unifying weights and measures" + SUFFIX,
"chedanbei": "A carefree humorous middle-aged man personifying the Ming dynasty 'Chedan' joke stone stele, weathered stone-grey Taoist robe with carved stone tablet patterns and faded engraved characters, holding a small stone stele fragment, playful rogue smile, cracked stone texture details" + SUFFIX,
"shanshuirenwjing": "An elegant young woman personifying an ancient bronze mirror engraved with landscape and figures, silvery-bronze and teal dress painted with ink-wash mountain-and-water scenery, holding a round bronze mirror reflecting mountains, serene scholarly grace" + SUFFIX,
"lujiaolihe": "A graceful androgynous young man personifying the Zeng Hou Yi bronze crane with deer antlers, white crane-feather robe with bronze-green accents, tall branching deer antler crown, wing-like flowing sleeves, long slender silhouette, ethereal bird-deer hybrid aura" + SUFFIX,
"liulitagongmen": "A radiant young woman personifying the glazed archway of the Porcelain Tower of Nanjing, translucent glazed-ceramic dress in amber, emerald green, cobalt blue and gold, arched doorway motifs and glazed tile patterns on her headdress, gentle Buddhist ornament details" + SUFFIX,
"yinshanyanhua": "A rugged muscular prime-aged man personifying the Yinshan prehistoric rock paintings, primitive hunter with ochre-red petroglyph motifs of deer, sun and hunting scenes painted on skin and fur-leather clothing, carrying a wooden bow, wild and ancient atmosphere" + SUFFIX,
"futaoping": "A cute young girl personifying a famille-rose porcelain vase painted with bats and peaches, soft pink and porcelain-white dress with peach fruit and peach-blossom patterns, red bat motifs on ribbons, sweet rosy cheeks, delicate Qing dynasty pastel palette" + SUFFIX,
"tianqibugu": "A wise elderly man personifying Shang dynasty oracle bones used for weather divination, bone-white and earth-brown shaman robes covered with ancient oracle-bone script characters, holding an inscribed ox scapula bone with crack patterns, mysterious diviner aura" + SUFFIX,
"bingwushengou": "A sharp elegant young man personifying a Han dynasty gold-and-silver inlaid bronze belt hook, sleek dark robe with intricate gold and silver inlay cloud patterns, wielding an ornate curved hook weapon inlaid with gold and silver, refined noble air" + SUFFIX,
"wudaotaopen": "A lively young girl dancer personifying the Majiayao painted pottery basin with dancing figures, terracotta-orange dress painted with black silhouettes of hand-in-hand dancing figures, twin tails, joyful dance pose, primitive painted-pottery art style details" + SUFFIX,
# part6
"shuijingbei": "An ethereal young woman personifying the Warring States crystal cup, translucent ice-crystal clear dress in pale blue-white, holding a simple pure crystal cup, crystalline light refraction effects, pure and flawless aura" + SUFFIX,
"tongchema": "A dignified prime-aged man personifying the Qin Shi Huang bronze chariot and horses, bronze-armored imperial charioteer general, dark green patina bronze armor with chariot-wheel and horse-harness motifs, holding reins, mighty Qin dynasty aura" + SUFFIX,
"santuzaojing": "A dreamlike young woman personifying the Dunhuang caisson ceiling of three hares sharing ears, Dunhuang mural style dress in ochre, teal, vermilion and gold, lotus caisson headdress, three running hares motif forming a circle, flowing celestial ribbons" + SUFFIX,
"dashenkan": "A solemn opulent middle-aged man personifying a Chaozhou gilt-lacquer woodcarving spirit shrine, magnificent red and gold robe with intricate carved wooden shrine pavilion motifs, gilded lacquer ornaments, layered temple carving details" + SUFFIX,
"weisuojiaju": "A delicate young girl personifying Ming dynasty miniature funerary furniture, warm wood-tone dress with tiny carved table and chair patterns, holding a palm-sized miniature wooden armchair and table, refined craftsmanship details, gentle curious expression" + SUFFIX,
"zhengzhubaozhuang": "A serene handsome young man personifying the Northern Song pearl and jewel reliquary stupa, sandalwood-brown monk-like robe adorned with pearls, gemstones and gold filigree, holding a miniature jeweled pagoda, sacred Buddhist relic aura" + SUFFIX,
"qingongbo": "A stately prime-aged man personifying the Qin Gong bo bronze bell, heavy dark bronze-green robe with coiled dragon patterns and long inscriptions, bell-shaped silhouette elements, holding a small bronze mallet, resonant ancient musical authority" + SUFFIX,
"baihuatujuan": "A graceful young woman personifying the Southern Song 'Hundred Flowers' handscroll painting, flowing white and pastel dress painted with a hundred delicate flowers in fine gongbi brushwork, petals drifting around her, gentle painterly elegance" + SUFFIX,
"xiangrikui": "A warm radiant young woman personifying Van Gogh's Sunflowers, golden-yellow dress with swirling impasto brushstroke patterns, sunflower petals in her hair, holding a vase of sunflowers, vivid yet warm post-impressionist palette" + SUFFIX,
"huntianyi": "A scholarly middle-aged man personifying the ancient Chinese armillary sphere, deep indigo robe embroidered with star maps and constellations, bronze celestial rings orbiting around him, holding a miniature armillary sphere, cosmic astronomer aura" + SUFFIX,
# part7
"yishituzhuan": "A swift energetic young man personifying the Wei-Jin brick painting of a mounted courier, brick-red and black mural-style riding outfit, messenger satchel and document scroll in hand, galloping horse motifs on clothing, ancient postal rider aura" + SUFFIX,
"luwangbenshengtu": "A gentle mystical young woman personifying the Dunhuang Jataka painting of the nine-colored deer king, Dunhuang mural style dress in nine soft colors, delicate deer antlers and deer-ear ornaments, compassionate expression, flowing ribbons" + SUFFIX,
"wanguoquantu": "A learned middle-aged man personifying Matteo Ricci's Complete Map of the World, Ming scholar robe fused with subtle European elements, world map continents and grid lines patterned on his robe, holding a compass and scroll map" + SUFFIX,
"jinchanyuye": "A dainty young girl personifying the Ming dynasty gold cicada on jade leaf hairpin, pale jade-green and gold dress, a small golden cicada resting on a jade leaf ornament in her hair, translucent jade texture details, exquisite and charming" + SUFFIX,
"dayuding": "A powerful solemn middle-aged man personifying the Western Zhou Da Yu Ding bronze tripod cauldron, massive dark bronze robe with taotie patterns and long bronze inscriptions, three-legged cauldron silhouette motifs, heavy majestic ritual aura" + SUFFIX,
"rentouping": "An innocent young girl personifying the Yangshao painted pottery bottle with a human-head mouth, terracotta-red pottery-textured dress with black painted geometric and face patterns, primitive braided hair, ancient Neolithic simplicity" + SUFFIX,
"wuxianpipa": "An elegant young woman musician personifying the Tang dynasty five-string pipa of the Shosoin treasury, luxurious Tang-style dress with mother-of-pearl inlay and huqin decorative motifs, holding a five-string pipa, refined court musician grace" + SUFFIX,
"yucongwang": "A mysterious majestic middle-aged man personifying the Liangzhu jade Cong King, jade-green and ivory robes patterned with the sacred god-face emblem and stacked cong tube motifs, holding a square jade cong, priest-king aura" + SUFFIX,
"yinqueshanhjan": "A calm strategic middle-aged man personifying the Yinqueshan Han bamboo slips of Sun Tzu's Art of War, ink-grey and bamboo-green robe patterned with vertical bamboo slip strips and ancient script, holding a bundle of bamboo slips, military strategist wisdom" + SUFFIX,
"jinhouniaozun": "A noble elegant young man personifying the Western Zhou Jin Hou bird-shaped zun vessel, bronze-green phoenix feather robe, crown shaped like a phoenix head looking back over its shoulder, coiled bird and elephant motifs, poised ceremonial grace" + SUFFIX,
}

os.makedirs(OUT, exist_ok=True)
failed = []
for cid, desc in PROMPTS.items():
    out = os.path.join(OUT, cid + ".png")
    if os.path.exists(out) and os.path.getsize(out) > 10000:
        print(f"SKIP {cid}", flush=True)
        continue
    ok = False
    for attempt in range(2):
        print(f"GEN {cid} attempt {attempt+1}", flush=True)
        r = subprocess.run(TOOL + ["--description", desc, "--ratio", "2:3", "--output", out],
                           capture_output=True, text=True, timeout=600)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 10000:
            ok = True
            print(f"OK {cid}", flush=True)
            break
        else:
            print(f"FAIL {cid}: {r.stdout[-300:]} {r.stderr[-300:]}", flush=True)
            time.sleep(3)
    if not ok:
        failed.append(cid)

print("DONE. FAILED:", failed, flush=True)

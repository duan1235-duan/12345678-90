#!/bin/bash
# Batch character portrait generation
cd /app/.agents/plugins/image_generation
OUT=/mnt/agents/output/assets/characters
LOG=/mnt/agents/output/genlog
mkdir -p "$OUT" "$LOG"
SUFFIX=", original anime-style character design, anthropomorphized ancient Chinese cultural relic, Chinese fantasy art, full body portrait, clean simple warm background, consistent art style, high detail masterpiece"

declare -a IDS=(
"shangyangtai_tie"
"limao_pan"
"qingtong_xianhe"
"mao_gong_ding"
"zenghouyi_bianzhong"
"qianli_jiangshan"
"yin_xiangnang"
"li_gui"
"liantang_ruya"
"shangzhou_shigong"
"shiwen_zhihu"
"jiahu_gudi"
"changxin_gongdeng"
"yingwu_yinguan"
"xinxing_qiang"
"wa_luo"
"silong_sifeng"
)

declare -a PROMPTS=(
"A wild and unrestrained young male poet-swordsman in flowing white robes, inspired by Li Bai's cursive calligraphy scroll Shangyangtai Tie, swirling black ink brush strokes and floating cursive calligraphy characters orbiting around him, holding a long sword and a wine gourd, carefree expression, wind-blown hair"
"A lively young cat-eared archer girl inspired by a Han dynasty lacquer plate with cat patterns, red and black lacquerware color scheme outfit, playful feline ears and tail, holding a painted bow, lacquer plate pattern details on costume, agile pose"
"A cold and aloof sniper with a crane-feather cloak, inspired by an ancient bronze crane sculpture, bronze green and white feather color scheme, long elegant rifle with verdigris bronze ornament, crane wing shoulder armor, sharp calm eyes, androgynous youth"
"A calm stalwart veteran heavy-armor general inspired by the Mao Gong Ding bronze cauldron, using a giant bronze cauldron-shaped shield, armor engraved with ancient bronze inscription characters, dark bronze and patina green heavy plate armor, grey-bearded middle-aged warrior"
"A solemn music priest inspired by the Zenghouyi bianzhong bronze chime bells, small floating chime bells orbiting around him, bronze and gold ceremonial robes, holding a bell striker mallet, ritualistic headdress, dignified adult male"
"An elegant scholarly painter-mage inspired by the panoramic painting A Thousand Li of Rivers and Mountains, flowing blue-green gradient robes like landscape mountains, holding a giant calligraphy brush that paints glowing cyan-green ink mountains in the air, refined young man"
"A gentle young healer girl inspired by a Tang dynasty silver incense sachet sphere, holding an ornate openwork silver incense ball, soft herbal fragrance mist swirling around her, white and silver robes with Tang dynasty patterns, warm smile"
"A mighty heavy-artillery general inspired by the Li Gui bronze vessel of King Wu's conquest, wielding a massive bronze cannon-weapon, thunder pattern (leiwen) decorations on armor and cannon, dark bronze color scheme, imposing muscular middle-aged commander"
"A refreshing gentle healer girl inspired by the painting Ducklings in a Lotus Pond, Jiangnan water-town style dress in soft pastel tones, white duckling companion and lotus flowers around her, sheer gauze sleeves, water ripple motifs, serene smile"
"A solemn sacrificial-rite strategist inspired by a set of ten Shang-Zhou dynasty ritual bronze vessels, multiple miniature ritual bronzes floating and orbiting around him, ornate ceremonial robes with taotie patterns, holding a jade tablet, wise elder advisor"
"A carefree poet-support character inspired by a Changsha kiln ewer with underglaze painted poem, wine ewer in hand, robes decorated with underglaze brown-green painted calligraphy and floral motifs, drunkard poet smile, loose Tang-style clothing, young man"
"A mysterious primitive bone flute musician inspired by the 8000-year-old Jiahu bone flute, tribal shaman style with animal bone accessories and fur garments, playing a pale bone flute, primitive tattoos, misty ancient atmosphere, young tribal girl"
"A Han dynasty palace maid holding a lamp, inspired by the Changxin Palace Lamp, warm golden lamp glow in her hands, one wide sleeve designed as a lamp smoke channel pipe, elegant Han dynasty court dress, gentle graceful young woman"
"A petite playful support girl inspired by a Tang dynasty silver jar with parrot patterns, a colorful parrot feather companion perched on her shoulder, silver engraved pattern ornaments on her outfit, small nimble stature, mischievous smile"
"A dashing modern-era female musketeer inspired by a heart-shaped decorated antique gun, holding an ornate flintlock-style long gun with heart-shaped emblem engravings, red and silver uniform coat, confident smirk, ponytail, late Qing early modern style"
"An energetic young drummer boy inspired by a frog-shaped bronze gong, wielding a frog-shaped bronze gong and drumsticks as weapons, southern Chinese ethnic minority style costume with bronze ornaments, bronze green and earth tones, cheerful grin"
"A magnificent warrior with dragon and phoenix entwined armor, inspired by the Warring States bronze stand with four dragons and four phoenixes, ornate armor decorated with four coiling dragons and four phoenix motifs, gold and bronze colors, regal dynamic pose, young female warrior"
)

for i in "${!IDS[@]}"; do
  id="${IDS[$i]}"
  out="$OUT/$id.jpg"
  if [ -s "$OUT/$id.png" ]; then
    echo "[SKIP] $id already exists"
    continue
  fi
  echo "[GEN] $id start $(date +%T)"
  python3 scripts/image_generation_tool.py generate --description "${PROMPTS[$i]}${SUFFIX}" --ratio 2:3 --output "$out" > "$LOG/$id.log" 2>&1
  if [ ! -s "$OUT/$id.png" ]; then
    echo "[RETRY] $id first attempt failed, retrying $(date +%T)"
    sleep 3
    python3 scripts/image_generation_tool.py generate --description "${PROMPTS[$i]}${SUFFIX}" --ratio 2:3 --output "$out" > "$LOG/$id.retry.log" 2>&1
  fi
  if [ -s "$OUT/$id.png" ]; then
    echo "[OK] $id done $(date +%T)"
  else
    echo "[FAIL] $id $(date +%T)"
  fi
done
echo "ALL DONE"

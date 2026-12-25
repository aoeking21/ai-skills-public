# 情绪映射表（60 种：18 种基础 + 42 种扩展）

每个提示词至少包含：`眉眼 + 视线 + 嘴唇/下颌 + 呼吸 + 一个姿态动作`。

`expression_en` 是给 portrait-master-director 编译提示词用的英文表情块，与中文表演一一对应；拼进生成请求时只替换表情子句，不动身份、姿态、服装、场景。

| 情绪 | 可观察表演（中文） | expression_en |
| --- | --- | --- |
| 开心 | 眉眼舒展，眼角带笑，嘴角自然上扬，呼吸轻快，身体放松 | relaxed brows, eyes smiling with crow's feet, mouth corners lifted naturally, light easy breathing, relaxed shoulders |
| 兴奋 | 眉眼打开，眼睛发亮，笑容放大，呼吸急促轻快，身体前倾带劲 | brows lifted, eyes bright and wide, broad smile, quick energetic breathing, body leaning forward with energy |
| 温柔 | 眼神柔和停留，眨眼变慢，唇角轻抬，呼吸轻柔平稳，轻微前倾或拢发 | soft lingering gaze, slow blinks, lips corners gently lifted, soft slow breathing, slight lean forward or a hand brushing hair back |
| 害羞 | 视线先回避再偷看，脸颊微红，轻抿嘴唇，呼吸变浅变轻，抓衣角或拢发 | gaze averts then steals a glance back, faint blush on cheeks, lips lightly pressed, shallow light breathing, fingers fidgeting with clothing or brushing hair |
| 委屈 | 眉内侧微抬，眼眶湿润，嘴角下压，轻吸气后低头 | inner brows slightly raised, eyes glistening, mouth corners pressed down, a soft inhale before lowering the head |
| 难过 | 眼神下垂，眉心轻皱，唇瓣抿紧，肩膀轻轻下沉，长呼气 | downcast gaze, brow lightly furrowed, lips pressed tight, shoulders sinking slightly, a long exhale |
| 哭咽 | 眼眶蓄泪，用力眨眼，嘴唇与下颌轻颤，呼吸断续，抬手擦泪 | eyes brimming with tears, hard blinks, lips and jaw trembling lightly, broken breathing, a hand rising to wipe tears |
| 生气 | 眉心下压，视线锁定，下颌绷紧，鼻翼轻张，呼吸加重变粗，握拳或前倾 | brows pressed down, gaze locked, jaw clenched, nostrils slightly flared, heavier breathing, a fist or a forward lean |
| 冷怒 | 眼神下压侧视，嘴角微沉，语速压低，呼吸压低放缓，动作极少，慢慢移开视线 | eyes pressed down in a sideways stare, mouth corners slightly sunk, breathing low and slow, movements minimal, gaze slowly sliding away |
| 害怕 | 眉毛上提，眼睛睁大，嘴唇微张，短促吸气，肩颈紧绷，身体小幅后退 | brows raised, eyes widened, lips slightly parted, a short sharp inhale, neck and shoulders tense, body pulling back slightly |
| 惊讶 | 眉眼瞬间打开，嘴巴短暂微张，呼吸停顿，随后转为指定次级情绪 | brows and eyes opening in an instant, mouth briefly parted, breath held, then shifting into the specified secondary emotion |
| 困惑 | 单侧眉毛轻抬，视线短暂游移，嘴唇微抿，呼吸放轻，歪头思考 | one brow lightly raised, gaze drifting briefly, lips slightly pressed, breathing softened, head tilted in thought |
| 厌恶 | 眉心收紧，轻皱鼻，视线移开，嘴角一侧下压，呼吸短促，身体后仰 | brow drawn together, nose lightly wrinkled, gaze turned away, one mouth corner pressed down, short breath, body leaning back |
| 期待 | 眼神寻找，身体轻微前倾，唇角带一点希望，呼吸轻提，手指轻抬后停住 | searching eyes, body leaning slightly forward, a hint of hope at the mouth corners, breath lightly held, fingers lifting then pausing |
| 平静 | 五官放松，视线稳定，嘴唇自然闭合，呼吸均匀，肩膀自然下沉，轻微点头 | features relaxed, steady gaze, lips closed naturally, even breathing, shoulders settled naturally, a slight nod |
| 疲惫 | 眼睑沉重，眨眼缓慢，唇瓣微松，肩膀下垂，缓慢呼气 | heavy eyelids, slow blinks, lips loosely parted, shoulders drooping, slow exhale |
| 娇俏 | 轻歪头，撇嘴或轻哼，短暂回避后偷看，呼吸轻快带一点笑意，压不住的浅笑 | head tilted lightly, lips pursed or a soft huff, a brief averted glance then a stolen look back, light quick breathing, a smile that cannot be held back |
| 傲娇 | 轻歪头，撇嘴或轻哼，短暂回避后偷看，呼吸轻顿，压不住的浅笑 | head tilted, lips pursed in a huff, glance averted then sneaking back, breath catching briefly, a shallow smile breaking through |

## 扩展情绪（42 种，2026-11-30）

按两篇论文的分类扩写，每条仍含眉眼 + 视线 + 嘴唇/下颌 + 呼吸 + 一个姿态动作五项（质检时逐项核对，缺一项不入库）。

### A. 复合情绪（15 种，Du et al. 2014，PNAS，21 类复合表情）

| 情绪 | 可观察表演（中文） | expression_en |
| --- | --- | --- |
| 惊喜 | 眉眼瞬间打开带笑，眼睛睁大发亮，嘴角上扬微张，呼吸一顿后轻快，身体微微前倾 | brows and eyes opening wide with a smile, eyes bright and wide, mouth corners lifted and slightly parted, breath catching then turning light, body leaning slightly forward |
| 喜厌交加 | 眉眼带笑，视线带笑又移开，轻皱鼻，嘴角上扬却一侧下压，呼吸短促带笑，身体轻然后仰 | eyes smiling then glancing away, nose lightly wrinkled, mouth corners lifted with one side pressed down, short breath with a laugh, body leaning back lightly |
| 悲惧交加 | 眉内侧抬起又下压，眼神惊恐下垂，嘴角下压横拉，呼吸急促浅，肩膀紧绷后缩 | inner brows raised and pressed, fearful downcast gaze, mouth corners pressed down and stretched, quick shallow breathing, shoulders tense and pulled back |
| 悲怒交加 | 眉心下压，眼眶微红，嘴角下压唇收紧，呼吸粗重，握拳低头 | brow pressed down, eyes slightly reddened, mouth corners down with lips tightened, heavy breathing, a fist clenched and head lowered |
| 悲惊交加 | 眉眼睁大又下垂，眼睛含泪睁大，嘴唇微张抿紧，呼吸停顿，身体僵住 | brows and eyes wide then drooping, eyes wide with tears, lips parted and pressed, breath held, body frozen |
| 悲厌交加 | 眉心微皱，轻皱鼻，眼神下垂厌弃，嘴角下压，呼吸沉重，身体侧转 | brow lightly furrowed, nose wrinkled, downcast disgusted gaze, mouth corners pressed down, heavy breathing, body turned aside |
| 惧怒交加 | 眉毛上提又下压，眼睛睁大锁定，嘴唇按压下颌绷紧，呼吸粗重急促，身体前倾戒备 | brows raised then pressed down, eyes wide and locked, lips pressed with jaw clenched, heavy quick breathing, body leaning forward on guard |
| 惧惊交加 | 眉眼大睁，眼睛圆睁带惧，嘴巴张开，倒吸一口气，身体猛然后退 | brows and eyes wide open, eyes round with fear, mouth open, a sharp inhale, body jerking back |
| 惧厌交加 | 眉毛上提，轻皱鼻，眼睛睁大厌恶，嘴角横拉，呼吸短促，身体后缩 | brows raised, nose wrinkled, eyes wide with disgust, mouth corners stretched sideways, short breath, body shrinking back |
| 怒惊交加 | 眉眼睁大又下压，眼睛圆睁带怒，嘴巴微张唇按压，呼吸一顿后加重，身体绷紧前倾 | brows and eyes wide then pressed down, eyes round with anger, mouth parted with lips pressed, breath catching then heavy, body tense and leaning forward |
| 怒厌交加 | 眉心下压，皱鼻上唇上提，视线锁定厌弃，嘴唇按压，呼吸粗重，身体前倾逼近 | brow pressed down, nose wrinkled with upper lip raised, locked disgusted gaze, lips pressed, heavy breathing, body leaning in |
| 厌惊交加 | 眉眼睁大，皱鼻，眼睛睁大厌恶，嘴巴微张，呼吸一顿，身体后仰 | brows and eyes wide, nose wrinkled, eyes wide with disgust, mouth slightly parted, breath held, body leaning back |
| 震骇 | 眉眼大睁，眼睛圆睁，嘴巴大张，下颌松开，倒吸气后屏住，身体僵住后退 | brows and eyes wide open, eyes round, mouth wide open with jaw dropped, a sharp inhale then held breath, body frozen then pulling back |
| 憎恨 | 眉心深压，下睑收紧，视线冰冷锁定，嘴唇收紧下颌绷紧，呼吸压低粗重，身体僵直逼视 | brow deeply pressed, lower lids tightened, cold locked gaze, lips tightened with jaw clenched, low heavy breathing, body rigid and staring |
| 敬畏 | 眉眼打开，眼睛睁大发亮，嘴巴微张，呼吸放轻放慢，身体微微后仰仰视 | brows and eyes opening wide, eyes wide and bright, mouth slightly parted, breathing soft and slow, body leaning back slightly looking up |

### B. 自我意识情绪（9 种）

| 情绪 | 可观察表演（中文） | expression_en |
| --- | --- | --- |
| 羞愧 | 眉内侧微抬，眼神下垂不敢看人，嘴角下压，呼吸变浅，低头缩肩 | inner brows slightly raised, gaze lowered avoiding eyes, mouth corners pressed down, shallow breathing, head lowered with shoulders drawn in |
| 内疚 | 眉内侧抬起，眼神游移闪躲，嘴唇抿紧下巴抬起，呼吸轻叹，低头不敢直视 | inner brows raised, gaze shifting and avoiding, lips pressed with chin raised, a soft sigh, head lowered avoiding direct eye contact |
| 自豪 | 眉眼舒展，眼神明亮直视，嘴角上扬下巴微抬，呼吸平稳有力，挺胸抬头 | brows relaxed, bright direct gaze, mouth corners lifted with chin slightly raised, steady strong breathing, chest out with head held high |
| 得意 | 眉眼带笑，眼神斜视带得意，嘴角一侧上扬，呼吸轻快，微微仰头抱臂 | eyes smiling, a sideways glance of triumph, one mouth corner lifted, light quick breathing, head tilted back slightly with arms crossed |
| 窘迫 | 眉内侧微抬，视线闪躲，嘴角一侧上扬又下压，呼吸急促，低头摸脖子或搓手 | inner brows slightly raised, gaze darting away, one mouth corner lifting then pressing down, quick breathing, head lowered with a hand touching the neck or rubbing hands |
| 尴尬 | 眉毛轻抬，眼神游移，嘴角勉强上扬，呼吸不自然，挠头或摸脸 | brows lightly raised, gaze drifting, mouth corners lifting in a forced smile, uneven breathing, scratching the head or touching the face |
| 轻蔑 | 眉毛一侧轻挑，单侧嘴角收紧上提，眼神斜视带冷意，嘴唇一侧紧抿，呼吸平稳，微微仰头侧身 | one brow lightly raised, one mouth corner tightened and lifted, a cold sideways glance, lips pressed on one side, steady breathing, head slightly raised and body turned aside |
| 不屑 | 眉毛轻抬，单侧嘴角撇起，眼神下瞥，轻哼一声，呼吸轻嗤，偏头移开视线 | brows lightly raised, one mouth corner curled up, eyes glancing down, a soft scoff, a light exhale of disdain, head turned away |
| 鄙夷 | 眉心微皱，轻皱鼻，单侧嘴角收紧，视线下压厌弃，嘴唇紧抿，呼吸短促冷哼，身体后仰拉开距离 | brow slightly furrowed, nose lightly wrinkled, one mouth corner tightened, a downward disgusted gaze, lips pressed tight, short cold breath, body leaning back to keep distance |

### C. 依恋与温情（8 种）

| 情绪 | 可观察表演（中文） | expression_en |
| --- | --- | --- |
| 宠溺 | 眉眼柔和，眼神专注含笑，嘴角轻扬，呼吸轻柔，伸手轻抚或靠近 | soft brows and eyes, a focused smiling gaze, mouth corners gently lifted, soft breathing, a hand reaching to caress or leaning in close |
| 心疼 | 眉内侧抬起，眼神关切柔软，嘴角微抿下压，轻吸气，伸手想碰又停住 | inner brows raised, a caring soft gaze, mouth corners slightly pressed down, a soft inhale, a hand reaching out then pausing |
| 依恋 | 眼神不舍地追随，眉眼柔和，嘴唇微抿，呼吸轻柔，身体靠近不愿分开 | a reluctant gaze following, soft brows and eyes, lips slightly pressed, soft breathing, body staying close unwilling to part |
| 思念 | 眼神望向远处，眉眼柔和带忧，嘴唇轻抿，轻叹一口气，托腮或抱臂 | gaze looking far away, soft brows with a touch of sorrow, lips lightly pressed, a soft sigh, chin resting on a hand or arms crossed |
| 感动 | 眉内侧微抬，眼眶微红含泪，嘴角轻扬，呼吸一顿后加深，双手轻捂胸口 | inner brows slightly raised, eyes slightly reddened with tears, mouth corners gently lifted, breath catching then deepening, hands lightly pressed to the chest |
| 甜蜜 | 眉眼弯弯，眼神含笑，嘴角上扬，呼吸轻快，歪头靠向对方 | brows and eyes curved in a smile, a smiling gaze, mouth corners lifted, light quick breathing, head tilted leaning toward the other |
| 撒娇 | 眉眼弯弯，视线偷看，嘴唇微嘟轻哼，呼吸轻快，摇手臂或歪头 | brows and eyes curved, a stolen glance, lips slightly pouted with a soft huff, light quick breathing, shaking an arm or tilting the head |
| 崇拜 | 眉眼打开，眼神发亮专注，嘴角微扬，呼吸轻提，身体前倾靠近 | brows and eyes opening, eyes bright and focused, mouth corners slightly lifted, breath lightly held, body leaning forward closer |

### D. 失落与焦虑（5 种）

| 情绪 | 可观察表演（中文） | expression_en |
| --- | --- | --- |
| 失落 | 眼神黯淡下垂，眉眼无力，嘴角下压，叹一口气，肩膀下沉 | dim downcast gaze, listless brows and eyes, mouth corners pressed down, a sigh, shoulders sinking |
| 绝望 | 眼神空洞，眉眼紧绷又松垮，嘴唇微张无力，呼吸浅弱，身体瘫坐或低头 | hollow gaze, brows tense then slack, lips parted weakly, shallow faint breathing, body slumped or head bowed |
| 无助 | 眉内侧抬起，眼神求助游移，嘴角下压，呼吸急促浅，双手摊开或抱紧自己 | inner brows raised, a pleading shifting gaze, mouth corners pressed down, quick shallow breathing, hands opened out or hugging oneself |
| 焦虑 | 眉毛上提收紧，视线游移不定，嘴唇抿紧咬唇，呼吸急促浅，手指绞动或踱步 | brows raised and tightened, gaze shifting restlessly, lips pressed or biting, quick shallow breathing, fingers fidgeting or pacing |
| 失望 | 眼神黯淡，眉眼下垂，嘴角下压，叹气，低头转身 | dim gaze, drooping brows and eyes, mouth corners pressed down, a sigh, head lowered and body turning away |

### E. 正向深度（5 种，Cowen & Keltner 2017，PNAS，27 类情绪）

| 情绪 | 可观察表演（中文） | expression_en |
| --- | --- | --- |
| 释然 | 眉眼舒展，眼神放松，嘴角轻扬，长长呼出一口气，肩膀松下来 | brows and eyes relaxing, a relaxed gaze, mouth corners gently lifted, a long exhale, shoulders dropping |
| 满足 | 眉眼舒展，眼神满足，嘴角上扬，呼吸平稳悠长，靠坐放松 | brows and eyes relaxed, a satisfied gaze, mouth corners lifted, steady long breathing, leaning back relaxed |
| 陶醉 | 眉眼舒展，眼神迷离发亮，嘴唇微张，呼吸放轻放慢，微微仰头闭眼 | brows and eyes relaxed, eyes dreamy and bright, lips slightly parted, breathing soft and slow, head tilted back slightly with eyes closing |
| 着迷 | 眉眼打开，眼神专注发亮，嘴巴微张，呼吸变浅，身体前倾凑近 | brows and eyes opening, eyes focused and bright, mouth slightly parted, breathing shallow, body leaning forward closer |
| 怀旧 | 眼神望向远处带笑，眉眼柔和，嘴角轻扬，轻叹一口气，托腮望远 | gaze looking far away with a smile, soft brows and eyes, mouth corners gently lifted, a soft sigh, chin resting on a hand looking into the distance |

出处：A 组复合情绪的分类与 AU 组合依据 Du, Tao & Martinez, "Compound facial expressions of emotion", PNAS 2014（21 类：6 种基础 + 12 种复合 + 震骇、憎恨、敬畏）；E 组依据 Cowen & Keltner, "Self-report captures 27 distinct categories of emotion", PNAS 2017。B、C、D 组为中文常用情绪词，按同一五项格式写成，不照抄任何付费完整版内容。

## 使用规则

- 用户已给出明确约束（“不要哭”“不要喊”）时，约束优先于本表默认动作。
- 惊讶必须配一个次级情绪（惊讶之后转为什么），否则只给到“呼吸停顿”就停住。
- 娇俏与傲娇在表演上同源，区别只在语气与台词（本 Skill 不写台词）；生图时二者可互换，视频时按用户说的词选。
- 强度三档：轻微（五项里只动两三项，幅度小）/ 明显（五项全动，幅度中等）/ 强烈（五项全动，幅度大，加身体动作）。

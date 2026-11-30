# 游戏的脚本可置于此文件中。
init python:

    ENDINGS_REQUIRED = [
        "ending_a",
        "ending_b",
        "ending_c",
    ]

    def mark_ending(name):
        setattr(persistent, name, True)
        renpy.save_persistent()

    def all_endings_cleared():
        return all(getattr(persistent, name, False) for name in ENDINGS_REQUIRED)

# 声明此游戏使用的角色。颜色参数可使角色姓名着色。

define Baobiao = Character("保镖",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Canjiazhe = Character("参加者",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chuhebai = Character("楚鹤白",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chuheyu = Character("楚鹤羽",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Liangren = Character("两人",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chulaoyezi = Character("楚老爷子",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Nvpu = Character("女仆",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Diandengren = Character("点灯人",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Dongshihuichengyuan = Character("董事会成员",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chufu = Character("楚父",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Guangbo = Character("广播",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Huanzhe = Character("患者",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Keyanrenyuan = Character("科研人员",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Shangwurenyuan = Character("商务人员",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Wujie = Character("吴姐",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Zhongren = Character("众人",color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoChuhebai = Character("小楚鹤白",color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoChuheyu = Character("小楚鹤羽",color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoDiandengren = Character("小点灯人",color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoYulin = Character("小于琳",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yisheng = Character("心理医生",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yanjiurenyuan = Character("研究人员",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yihurenyuan = Character("医护人员",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yisheng2 = Character("医生",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yongren = Character("佣人",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yulin = Character("于琳",color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yuxin = Character("于欣",color="#ffffff",who_outlines=[(4, "#588EC4")])



#*************************************************


# init -50 python: 
#     renpy.register_shader( 
#         "circle_crop2", variables=""" 
#         attribute vec4 a_position; uniform vec2 u_model_size; 
#         uniform float u_radius; uniform vec2 u_anchor; 
#         varying vec4 v_position; """, vertex_functions=""" """, 
#         fragment_functions=""" const vec4 c_transparent_color = vec4(0.0, 0.0, 0.0, 0.0); 
#         // Checks if a point is within a circle 
#         // IN: 
#         //    point, center, radius 
#         // OUT: 
#         //     int: 
#         // 2 - within, 1 - on, 0 - outside int is_inside_circle(vec2 point, vec2 center, float radius) { float distance_sqr = pow(point.x - center.x, 2.0) + pow(point.y - center.y, 2.0);
#         float radius_sqr = pow(radius, 2.0); if (distance_sqr < radius_sqr) { return 2; } if (distance_sqr == radius_sqr) { return 1; } return 0; } """, 
#         vertex_300=""" 
#         v_position = a_position; 
#         """, 
#         fragment_300=""" 
#         vec2 center = u_model_size * u_anchor; 
#         float radius = max(u_model_size.x, u_model_size.y) / 2.0 * u_radius; 
        
#         if (is_inside_circle(v_position.xy, center, radius) == 0) { gl_FragColor.rgba = c_transparent_color; } """ ) 
 
# layeredimage Anran: 
#     group everything: 
#         attribute happy "happy" 
#         attribute angry "angry" 
#     ## 头像 
#     image side Anran = LayeredImageProxy("Anran",
#     [
#     Transform(
#         crop=(200, 20, 200, 200),
#         xoffset=80
#     ),
#     Transform(
#         u_radius=1.0, 
#         u_anchor=(0.5, 0.5), 
#         shader="circle_crop2", 
#         mesh=True
#     )
#     ]
# )
        



#**************************************************

define Baobiao_s = Character("保镖",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Canjiazhe_s = Character("参加者",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chuhebai_s = Character("楚鹤白",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chuheyu_s = Character("楚鹤羽",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Liangren_s = Character("两人",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chulaoyezi_s = Character("楚老爷子",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Nvpu_s = Character("女仆",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Diandengren_s = Character("点灯人",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Dongshihuichengyuan_s = Character("董事会成员",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Chufu_s = Character("楚父",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Guangbo_s = Character("广播",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Huanzhe_s = Character("患者",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Keyanrenyuan_s = Character("科研人员",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Shangwurenyuan_s = Character("商务人员",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Wujie_s = Character("吴姐",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Zhongren_s = Character("众人",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoChuhebai_s = Character("小楚鹤白",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoChuheyu_s = Character("小楚鹤羽",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoDiandengren_s = Character("小点灯人",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define XiaoYulin_s = Character("小于琳",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yisheng_s = Character("心理医生",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yanjiurenyuan_s = Character("研究人员",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yihurenyuan_s = Character("医护人员",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yisheng_s = Character("医生",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yongren_s = Character("佣人",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yulin_s = Character("于琳",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Yuxin_s = Character("于欣",kind=nvl,color="#ffffff",who_outlines=[(4, "#588EC4")])
define Kongbai_s = Character("",kind=nvl,color="#ffffff")

#define e_color = "#ffffff"
#
# 开场画面

label splashscreen:
    scene logo ly onlayer background with dissolve
    pause 3.0
    scene logo llht onlayer background with dissolve
    pause 3.0
    hide logo onlayer background
    return

# 游戏在此开始。

label start:
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0

    scene bg haibianyewan_huiyi onlayer background with dissolve
    play music bgm_youyu fadein 1.0
    window show
    $ quick_menu = True

    $ set_avatar("wujie","huangzhang")
    voice WJ_140
    Wujie "Miss... run... hurry..."
    $ hide_avatar_temporarily()
    "Sister Wu lay on the ground, blood gushing from her abdomen, but she still clung desperately to the foot of the person in front of her."
    $ set_avatar("wujie","huangzhang")
    voice WJ_141
    Wujie "Hurry..."
    scene fj 22 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The person in front of Sister Wu held a knife in both hands—clearly facing me, yet trembling with fear."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_126
    XiaoChuhebai "Sis..."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_071
    XiaoChuheyu "This is mine!!"
    $ hide_avatar_temporarily()
    "The blade's glint reflected the moonlight—moonlight from the round, unnerving moon above her head."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_072
    XiaoChuheyu "All of this should have been mine... all of it is..."
    $ hide_avatar_temporarily()
    "At that, she suddenly looked at me."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_073
    XiaoChuheyu "Yes, it's all because of you!! All because of you!!"
    voice CHY_KID_074
    XiaoChuheyu "If you weren't around, how would I have ended up like this... how could I ever have become like this!!"
    voice CHY_KID_075
    XiaoChuheyu "I... I'm just taking back what's mine!"
    $ hide_avatar_temporarily()
    "Heyu, someone must have said something to you, to push you this far."
    "I know. I don't blame you. At least for now, I don't blame you."

    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 5.0


    if all_endings_cleared():

        menu:
            "新版（已经历）的故事":
                jump normal_start

            "旧版（曾丢失）的故事":
                jump true_route

    else:

        jump normal_start


label normal_start:
    
    play music "audio/effect/DaYu.mp3" fadein 1.0
    pause 2.0
    scene bg yintian onlayer background
    window show
    $ quick_menu = True

    "Old Master Chu has passed away."
    "It wasn't until the rain washed the city outside the car window into a gray blur that I finally realized—Grandpa really was dead."
    "Of course, it was a big deal. So big that even this world on the brink of collapse seemed to pause for an instant for him."
    "The buildings on both sides of the road slid silently backward; some had already been reinforced, while others were nothing but half walls, as if an invisible beast had bitten them in two."
    "【Collapse】 is the global geological disaster that has grown increasingly severe in recent years."
    "Ever more frequent earthquakes, subsidence, and fractured strata, like some incurable disease, are slowly eating away at the entire planet."
    "Buildings worth saving are restored. The rest, like expired food, are consigned to memory and left to slowly rot."
    "I looked out the window and suddenly spotted a faded sign amid the rubble."
    scene fj 37 onlayer background with dissolve
    "“Signature Beef Noodles.”"
    $ grant_achievement_once("game_start")
    "The last word, ‘Noodles,’ has almost dissolved into rust."
    "The Lamplighter sat beside me and followed my gaze."
    $ set_avatar("yuxin","weixiao")
    voice DDR_001
    Diandengren "Do you remember this place?"
    voice DDR_002
    Diandengren "This is where you had your last meal before you left."
    $ hide_avatar_temporarily()
    "I didn't answer."
    "The Lamplighter — a shadow only I can see — always puts into words what I don't want to face."
    "That was one of the few images that hadn't faded since I lost my memory."
    "The old man, Sister Wu, the Lamplighter, and the steam of beef-bone soup washing over my face."
    "At that moment, I belonged here, as I once had."
    scene bg chenei onlayer background with dissolve
    "Sister Wu, who was driving, noticed where I was looking and lowered her voice."
    $ set_avatar("wujie","beishang")
    voice WJ_004
    Wujie "Sorry... ever since ‘Collapse’ began, everything's changed so much."
    $ hide_avatar_temporarily()
    "She paused, then, as if afraid I'd feel bad, quickly added,"
    $ set_avatar("wujie","minzui")
    voice WJ_005
    Wujie "All these years abroad... have you been doing well out there?"
    $ hide_avatar_temporarily()
    "I let out a soft ‘mm.’"
    "She didn't really need to explain."
    "I'd been away too long; the city had long since shattered into a few disconnected fragments."
    "Even I can't tell whether it's a memory or a story stitched together from all I've heard."
    "In the rearview mirror, Wujie glanced at me, then quickly looked away when she caught me staring back."
    "She seemed to have a lot she wanted to say."
    $ set_avatar("wujie","minzui")
    voice WJ_006
    Wujie "At the time, I thought you'd just gone out to clear your head. I never expected it to be... this long."
    stop music
    $ hide_avatar_temporarily()
    "The car went quiet for a moment."
    "The Lamplighter paused in turning the newspaper, but the corners of her mouth lifted slightly."
    "I knew she was waiting to see how I'd answer."
    play music bgm_yayi fadein 1.0
    scene bg yintian onlayer background with dissolve
    "Katrilan. Home to the Joint Research Institute and birthplace of the 【Oracle】 plan."
    "There, they tried to seal air, water, energy, and food inside a small closed-loop city."
    "In today's world, with the collapse spreading ever wider, no one can refuse the title “savior.”"
    "Including me."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_002
    Chuhebai "Actually, Katrilan isn't so bad either."
    $ hide_avatar_temporarily()
    scene bg chenei onlayer background with dissolve
    show wujie minzui at stand_middle onlayer role with dissolve
    "Wujie seemed to finally breathe a sigh of relief."
    $ set_avatar("wujie","minzui")
    voice WJ_007
    Wujie "That's good... Actually, the young lady said she'd come see you whenever she had a free moment. She even had a schedule all worked out."
    $ hide_avatar_temporarily()
    "Her voice suddenly dropped."
    $ set_avatar("wujie","minzui")
    voice WJ_008
    Wujie "It's just that the old master..."
    $ hide_avatar_temporarily()
    "I knew what she wanted to say."
    "It's just that the old man died too suddenly."
    "It's just that the Chu Group can't be without someone at the helm."
    "It's just that this funeral, from the very beginning, wasn't just a funeral."
    hide wujie minzui onlayer role with dissolve
    scene fj 01 onlayer background with dissolve
    "The Lamplighter also handed me the newspaper right on cue."
    "On the front page was someone I was almost completely unfamiliar with—and yet couldn't quite call a stranger."
    "“Chu Biomedical Group’s new head has announced with great fanfare that one billion will be invested in the city to build a new pharmaceutical plant.”"
    "The young woman in the photo was shaking hands with the city's leaders."
    "She wore a black suit with a white flower pinned to her chest, and yet her expression was too composed to be that of someone in mourning."
    "Those eyes stared straight into the lens—beautiful, sharp, and far too self-assured."
    "The Lamplighter read it aloud with the relish of someone who loved a good scandal and hoped it would get even juicier."
    $ set_avatar("yuxin","weixiao")
    voice DDR_006
    Diandengren "楚鹤羽，现任楚氏集团CEO，原楚氏集团董事长之侄孙女。"
    voice DDR_007
    Diandengren "Through a major push into overseas markets, the group's revenue grew nearly tenfold under her, and she was regarded as a rising star in the business world."
    voice DDR_008
    Diandengren "But rumor has it that the group's local faction had long been unhappy with her aggressive expansion strategy, and that she herself held only a quarter of the equity."
    $ hide_avatar_temporarily()
    "She deliberately paused there for a moment."
    "Then she looked at me, all smiles."
    "I stared at the newspaper in silence."
    "Rain streaked down the car window, and Chu Heyu in the photo blurred along with it."
    scene bg chenei onlayer background with dissolve
    show sd_01 at sd onlayer role with dissolve
    "The Lamplighter poked half her face out from behind the newspaper."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_011
    Diandengren "Did you really never consider what you might be walking into when you go home?"
    voice DDR_012_1
    Diandengren "Tell me the truth—you never once considered that it might be you in the paper—"
    play sound "audio/effect/daji.mp3"
    show sd_02 at sd onlayer role
    hide sd_01 at sd onlayer role
    $ hide_avatar_temporarily()
    "Smack."
    "I rolled the newspaper into a paper sword and rapped her on the head."
    "The Lamplighter clutched her head, looking indignant."
    $ set_avatar("yuxin","duzui")  
    voice DDR_014
    Diandengren "Wait, no, I was saying you—"
    $ hide_avatar_temporarily()
    hide sd_02 at sd onlayer role with dissolve
    scene bg yintian onlayer background with dissolve
    "I tossed the paper sword aside, leaned back in my seat, and covered my eyes with my hand."
    "She's right."
    "With my parents gone and the old man getting on in years, the heir should have been chosen between me and Chu Heyu."
    "But I can't even remember my own past."
    "So the old man sent me to Catriland, ostensibly to further my studies and keep me safe—but really just to let me run from one problem into another."
    $ set_avatar("yuxin","nanguo")
    voice DDR_016
    Diandengren "Hebai..."
    $ hide_avatar_temporarily()
    "The Lamplighter's voice softened a little."
    "I didn't answer right away."
    "Outside the car window, the rain came down harder, and the world seemed to be drowning inch by inch."
    "After a long while, I spoke, my voice low."
    $ set_avatar("chuhebai","youyu")
    voice CHB_008
    Chuhebai "But you know if I really took over, I'd only mess everything up, right?"
    $ hide_avatar_temporarily()
    "The Lamplighter fell silent."
    $ set_avatar("chuhebai","youyu")
    voice CHB_010
    Chuhebai "It's fine—I just mean I don't have the knack for managing this kind of company."
    $ hide_avatar_temporarily()
    "I kept my eyes closed, my voice very soft."
    "Maybe I'm only fit to stay in Catriland and keep playing the bookworm."
    "At least there, I don't have to answer who I am."
    "Inside the car, it was so quiet that only the sound of rain remained."
    "Just then, Sister Wu's voice rang out."
    $ set_avatar("wujie","minzui")
    voice WJ_010
    Wujie "Second Miss, we're here."
    scene fj 02 onlayer background with dissolve
    play music "audio/effect/DaYu.mp3"
    $ hide_avatar_temporarily()
    "At her words, the slow-moving car came to a stop, and Sister Wu opened the door, got out, and put up an umbrella."
    "One side of the cemetery was packed with cameras and flashbulbs; the other was an endless sea of black umbrellas."
    "Raindrops drummed against the car roof, as if urging me to get out."
    "Drip, drip..."
    $ set_avatar("yuxin","weixiao")
    voice DDR_020
    Diandengren "Hebai."
    scene fj 03 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The Lamplighter reached over and took my hand, and warmth spread through my chest."
    $ set_avatar("yuxin","weixiao")
    voice DDR_021
    Diandengren "You have to understand... I'll never forget you."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_020
    Chuhebai "I know."
    voice CHB_021
    Chuhebai "You're the only one still by my side."
    $ hide_avatar_temporarily()
    "I said, drawing in a deep breath."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_022
    Chuhebai "Let's go."
    scene bg white onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The flashbulbs formed a blinding white river, and I walked in, leaning on my cane."
    Canjiazhe "I hear that's the legendary Second Miss who never shows her face?"
    Canjiazhe "Not what the gossip made her out to be, huh? Aside from the cane, nothing really stands out."
    "The crowd was like a black pool, and Sister Wu and I slowly parted it, stirring countless ripples."
    nvl clear
    Canjiazhe_s "Which faction do you think she'll back?"
    Canjiazhe_s "Given her background, she should lean toward the local faction, but she was educated abroad, so there's a fair chance she leans overseas as well."
    Canjiazhe_s "They call Catriland overseas, but plenty of local-faction people actually come from there."
    Kongbai_s "The mourners chatted in twos and threes, making no attempt to hide the glances they cast my way."
    Canjiazhe_s "But she flew in on a Catriland government charter, and she's one of Catriland's own."
    Canjiazhe_s "Do you think Catriland will use this shift in ownership to meddle in the group's internal decisions?"
    Canjiazhe_s "It's not the first time they've sent their own envoys."
    nvl clear
    Kongbai_s "None of them had ever met me, yet every one of them seemed to know all there was to know about me—and they were discussing every bit of it."
    Canjiazhe_s "The old chairman has passed away, so what about her parents?"
    Kongbai_s "All of it."
    Canjiazhe_s "Her mother died in the Fronia accident eleven years ago; now she has no immediate family left."
    Canjiazhe_s "Then the shares should go to her. Hopefully she won't also try to claim the chairman's seat."
    nvl clear
    Kongbai_s "……"
    Canjiazhe_s "What's the worry? Even if she wanted it, the board would never approve."
    Canjiazhe_s "Handing the chairman's seat to some crippled, blind, psycho guy—the day after that news got out—"
    nvl hide
    nvl clear
    window show
    stop music
    play sound "audio/effect/ShanBaZhang.mp3"
    "Smack!"
    "A sharp crack cut through the low, restless agitation of the funeral, and then left it dead silent."
    scene fj 04 onlayer background with dissolve
    play music "audio/effect/DaYu.mp3"
    "I looked toward the source of the sound. A man in a suit was crouched on the ground, clutching his face, curled up with an expression of disbelief."
    Canjiazhe "Chu... President Chu??"
    "And the one who had slapped him was none other than the one I'd just seen in the paper—"
    $ set_avatar("chuheyu","yansu")
    voice CHY_001
    Chuheyu "Take him away."
    $ hide_avatar_temporarily()
    "—It was a face almost exactly like mine. She was Chu Heyu."
    Baobiao "Yes!"
    scene bg yintian onlayer background with dissolve
    "The bodyguards around her, silent as mountains, didn't waste words either. They just nodded and carried the man off like a baby chick."
    "Those present fell into line of their own accord, then formed a semicircle with Chu Heyu at the center."
    Canjiazhe "Good day, President Chu."
    "The crowd bowed their heads in unison. Rain fell on every black umbrella; she alone had no umbrella up."
    scene bg jiedaoyintian onlayer background with dissolve
    show chuheyu yansu at stand_middle onlayer role with dissolve
    "She waited until every breath had gone quiet before she spoke."
    $ set_avatar("chuheyu","yansu")
    voice CHY_002
    Chuheyu "I'll only say this once."
    voice CHY_003
    Chuheyu "My little sister just got back from Katrila. She's exhausted from the journey."
    voice CHY_004
    Chuheyu "If she doesn't sleep well today for any reason, I may hold everyone here who's been running their mouth responsible."
    voice CHY_005
    Chuheyu "Do you all understand?"
    $ hide_avatar_temporarily()
    Canjiazhe "Yes, yes..."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_022
    Diandengren "One word from her, and everyone bows their head—your cousin's grip on the company is really something else."
    $ hide_avatar_temporarily()
    "And that cousin with the astonishing grip was now walking toward me."
    "After studying me for a long while, she parted her lips."
    hide chuheyu onlayer role with dissolve
    scene CG01 onlayer background with dissolve
    voice CHY_006
    Chuheyu "Hebai..."
    "She said my name, leaning in slightly, hiding her expression at an angle no one else could see."
    voice CHY_007
    Chuheyu "After the memorial ends, want to come to my car for a bit?"
    voice CHB_023
    Chuhebai "Huh?"
    "The way she asked caught me off guard."
    voice CHB_024
    Chuhebai "Why?"
    voice CHY_008
    Chuheyu "Because I have lots of teddy bear cookies in my car."
    "As she said it, she smiled like a kid sharing a secret hideout with you."
    voice CHY_009
    Chuheyu "Lots and lots."

    window hide
    $ quick_menu = False
    stop sound
    stop music
    scene bg black onlayer background
    pause 3.0
    

    scene bg yidongzhihuizhongxin onlayer background with dissolve
    play music bgm_qingsong fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "Chu Heyu's car came with its own bar, and even a nearly complete information control system."
    "Countless screens wove together before me—a sight that felt strangely familiar."
    show yuxin sikao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","sikao")
    voice DDR_022_1
    Diandengren "Didn't we mess around with this setup in Katrila's Extreme Environment Division? What was it called again?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_025
    Chuhebai "【Mobile Command Center】."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Right. No ordinary commercial vehicle comes with something like this. It's meant for charging into the front lines of exploration."
    "No doubt, Chu Heyu keeps it so she can take command on the front lines when necessary."
    "And now this hands-on, take-charge president was bent over a cabinet in the car—"
    show chuheyu ce_kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_010
    Chuheyu "Huh? I thought I told Sister Wu to stock up on these..."
    $ hide_avatar_temporarily()
    "—help me find the bear cookies."
    show chuhebai nanbeng at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_026
    Chuhebai "Actually, you don't have to..."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_011
    Chuheyu "Ah! Found it!"
    $ hide_avatar_temporarily()
    "Like a kid who'd finally unearthed a treasure, she slapped the packet onto the table with a little smack."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_012
    Chuheyu "I remember this was your favorite flavor, right?"
    $ grant_achievement_once("ACHIEVEMENT_2")
    $ hide_avatar_temporarily()
    "My favorite...?"
    "It was a package I'd never seen, with a little bear I'd never seen waving at me from it."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_027
    Chuhebai "……"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_013
    Chuheyu "And paired with tea—Mm! That's it!"
    $ hide_avatar_temporarily()
    "There it is again, that familiar feeling."
    "She looked at me, yet spoke as though to someone else. The Chu Hebai of the past lay between us."
    $ set_avatar("yuxin","huangzhang")
    voice DDR_023
    Diandengren "Hebai, if you're feeling uncomfortable—"
    $ hide_avatar_temporarily()
    "And the real shadow noticed something at once, glancing at me with a little concern."
    "……………………"
    "………………"
    "……"
    play sound "audio/effect/chibinggan.mp3"
    "Crunch."
    "First a faint saltiness, then a faint sweetness spread across my tongue."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_028
    Chuhebai "Mm... It's the taste I remember."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_014
    Chuheyu "Thank goodness..."
    $ hide_avatar_temporarily()
    "Chu Heyu looked relieved, while the Lamplighter sank back into his recliner with a helpless sigh."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_024
    Diandengren "Honestly, you... This is exactly why the misunderstandings keep sinking deeper."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_029
    Chuhebai "But leaving a good impression on the other person isn't a bad thing, is it?"
    voice CHB_030
    Chuhebai "Then..."
    $ hide_avatar_temporarily()
    "I set down the half-eaten cookie."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_031
    Chuhebai "...Let's talk business."
    show chuheyu jingya onlayer role with dissolve
    $ set_avatar("chuheyu","jingya")
    voice CHY_015
    Chuheyu "Business?"
    $ hide_avatar_temporarily()
    "The president's hand paused as she brewed the tea."
    $ set_avatar("chuheyu","jingya")
    voice CHY_016
    Chuheyu "No, business can wait... It's just been so long. I wanted to chat with you a little longer..."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_032
    Chuhebai "I'm amnesiac, sickly, can't even stand steadily, and emotionally fragile—so fragile that the slightest shock makes me faint."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_033
    Chuhebai "But even so, I'm not so far gone that I can't tell this car was built with 【Red Sea Technology】—that was my parents' technology, after all."
    $ hide_avatar_temporarily()
    "Meanwhile, off to the side, the Lamplighter was intoning the record, whether he realized it or not."
    $ set_avatar("yuxin","weixiao")
    voice DDR_025
    Diandengren "‘Moses stretched out his staff over the sea, and the Lord drove the sea back with a strong east wind all that night; the waters were divided, and the sea became dry ground.’"
    $ set_avatar("chuhebai","yansu")
    voice CHB_034
    Chuhebai "A fully sealed CBRN defense system, plus communications and cabin environmental recycling designed for operation in special environments."
    $ hide_avatar_temporarily()
    "Back then, my parents went to Katrila for advanced study under the old man's arrangement, and eventually launched a project of their own with a lab to match."
    "When I dug out the blueprints at Katrila, their signatures were still there along the edge of the prototype schematics."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_036
    Chuhebai "You really... think I never looked at these schematics?"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_017
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "Chu Heyu didn't answer. The teaspoon circled against the cup wall, the sound tiny and quick."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_037
    Chuhebai "I thought this trip was only to pay respects at the old man's grave—not at my parents' as well."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_018
    Chuheyu "Just as I thought... Hebai is Hebai. Even with amnesia, she's not someone you can fool so easily."
    $ hide_avatar_temporarily()
    "In the quiet clink, I heard a faint, bitter laugh."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_019
    Chuheyu "I really am still not much good at playing the emotional card."
    $ hide_avatar_temporarily()
    "She reached over and tapped a key, and the calendar and meeting details popped up."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_020
    Chuheyu "According to the company schedule, you'll be joining the board meeting once you're back, and under the will, you'll hold thirty percent of the voting rights."
    voice CHY_021
    Chuheyu "Thirty percent is enough to change everything, so... I need you to leave."
    $ hide_avatar_temporarily()
    "Leave?"
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_038
    Chuhebai "Why?"
    $ hide_avatar_temporarily()
    "I thought she'd want me to support her."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_022
    Chuheyu "The power struggle between the company's domestic and overseas factions has gone white-hot. The only reason they've managed to coexist peacefully is the shareholder deadlock."
    voice CHY_023
    Chuheyu "And your arrival will easily upset that balance."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_024
    Chuheyu "If you side with our overseas faction, the ideal the old man championed—the domestic medical project 【Project Jingwei】—will be sold off."
    voice CHY_025
    Chuheyu "If you side with the domestic faction, nearly $200 billion in technology, including 【Red Sea Technology】, will be sold to keep the domestic faction's projects alive."
    voice CHY_026
    Chuheyu "Either choice means going to an extreme, and either will send the company down a road with no way back."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_026
    Diandengren "‘But if it does come to that, you'd better side with the overseas faction.’"
    voice DDR_027
    Diandengren "Otherwise, she wouldn't have gone out of her way to drive this car out."
    $ hide_avatar_temporarily()
    "The Lamplighter called out the CEO's hidden motive, but the CEO didn't hesitate for a second."
    $ set_avatar("chuheyu","yansu")
    voice CHY_027
    Chuheyu "For now, I can arrange for you to leave—on the flight in 3 hours."
    $ hide_avatar_temporarily()
    "As she spoke, she drew the ticket from the drawer and handed it to me."
    show chuheyu ce_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_028
    Chuheyu "What do you say?"
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_039
    Chuhebai "I..."
    $ hide_avatar_temporarily()
    "I looked down at the ticket."
    "Katrila, first class."
    "She was serious."
    "I came back here precisely to stop running away; if I leave now, how is this ticket any different from fleeing?"
    "…………"
    "……"
    play music bgm_yayi fadein 1.0
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_029
    Chuheyu "If you're still hesitating, then forget it."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_040
    Chuhebai "...Huh?"
    $ hide_avatar_temporarily()
    "As she spoke, she plucked the ticket from my hand."
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_030
    Chuheyu "Stay here a little longer—walk around, look around, and you'll find the answer you want."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_028
    Diandengren "Oops... test failed."
    $ hide_avatar_temporarily()
    "The Lamplighter pulled a hugely exaggerated face."
    "Oh, right! This was a test—it only hit me then."
    "The bear biscuits were the appetizer, and so was this car."
    "She first lowered my guard, then held the blade right up to my eyes."
    "What she wanted to test wasn't how much I remembered, but—"
    "whether I was still the Chu Hebai I used to be."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "Everyone loved Chu Hebai, and I'm not Hebai."
    "Everyone loved Chu Hebai, and I'm only the afterimage Chu Hebai left in this world."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_041
    Chuhebai "Tell me, if it were Chu Hebai, what would she do?"
    $ hide_avatar_temporarily()
    "If she truly was someone so dearly loved, then I suppose she'd have been rather selfless."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_042
    Chuhebai "Would she take the plane ticket and leave?"
    $ hide_avatar_temporarily()
    "Chu Heyu, meanwhile, picked up the cup of tea, studied it for a moment, then finally took a small sip."
    play music bgm_huiyi fadein 1.0
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_031
    Chuheyu "...No."
    voice CHY_032
    Chuheyu "She'd demand the sale of the overseas faction's assets and bet that the domestic faction's projects could give the company a lifeline."
    voice CHY_033
    Chuheyu "Rather than die a slow death, she'd sooner be like Icarus: strap on wings made of wax and feathers and stake everything on one bold gamble, even if the wax melted and she fell to her death."
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_029_01
    Diandengren "That's what she says, but I figure Chu Heyu just wants to bare her chest in front of Hebai, hoping Hebai will be the one to shoot her."
    voice DDR_030
    Diandengren "All to satisfy some twisted sense of debt she feels toward Hebai—don't tell me you haven't had the same thought."
    $ hide_avatar_temporarily()
    "There's no way I could have failed to notice. Starting with Sister Wu, everyone's affection was laced with the same scent—"
    "Love, and debt."
    "But I can't bring myself to puncture it."
    "I can't imagine what kind of past it would take to make Chu Heyu want to offer her chest to the muzzle of my gun."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_043
    Chuhebai "I'm not the Chu Hebai you knew. I can't decide for her."
    $ hide_avatar_temporarily()
    "In the end, I decided to say it plainly anyway."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_044
    Chuhebai "I'll only go by my own understanding and conscience, doing what I can and what I want... Will you be hurt if I say that?"
    $ hide_avatar_temporarily()
    "If I don't spell it out, I'll really hate that vague, unresolved feeling."
    "That feeling of wearing someone else's clothes, with another person's sweat stains on my back."
    $ set_avatar("chuheyu","beishang")
    voice CHY_034
    Chuheyu "No, why would I be?"
    $ hide_avatar_temporarily()
    "Chu Heyu nodded, her expression somewhere between a smile and tears."
    $ set_avatar("chuheyu","beishang")
    voice CHY_035
    Chuheyu "If the her from the past were you now, she'd do the same."
    voice CHY_036
    Chuheyu "If anything, everyone wanted you to be yourself."
    $ set_avatar("chuhebai","yansu")
    voice CHB_045
    Chuhebai "...Everyone?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_037
    Chuheyu "Mm... though there aren't many of us left now."
    $ hide_avatar_temporarily()
    "At that, she looked out the window. Outside was already the group's headquarters building."
    "Rain trickled down the window, veiling the world outside in a layer of unreality."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_038
    Chuheyu "Then I'll take you to meet an old friend of mine."

    hide yuxin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0
    
    
    scene bg huiyishi onlayer background with dissolve

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    Shangwurenyuan "So, given the current situation, since this operation can still be sustained, there's no reason to—Ah, President Chu."
    "As we entered the conference room, a long conference table stretched before us, while the suited business elites were talking in small groups."
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_031
    Diandengren "Successful types chatting around an oversized conference table—now that's a textbook big-company meeting scene."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_046
    Chuhebai "Tell me about it."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Before the words had even faded, a group in white lab coats and sandals—some even in slippers—filed in, each looking for their own seat."
    "They looked completely out of place here."
    show chuhebai jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_047
    Chuhebai "Who are they?"
    show chuheyu ce_yansu at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_039
    Chuheyu "The domestic faction."
    voice CHY_040
    Chuheyu "The old chairman got his start with medical institutions, and when he made the leap into business, many of the people he brought along were colleagues from research institutes and hospitals."
    voice CHY_041
    Chuheyu "To thank these old comrades-in-arms, the doctors and researchers were in fact granted equity."
    voice CHY_042
    Chuheyu "At Chu Group, the technical staff have just as much say as we suits do."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_032
    Diandengren "Nice, nice. Finally, we're seeing the interesting side of this company."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_043
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "The other business staff prepared the meeting materials, while Chu Heyu fixed her gaze on a seat opposite her."
    "A seat visibly covered in dust, as if silently telling some story."
    "But by the time members of the domestic faction had taken their seats one by one, with no one left standing in the conference room, that seat was still empty."
    $ set_avatar("chuheyu","yansu")
    voice CHY_044
    Chuheyu "Where's Yu Lin?"
    $ hide_avatar_temporarily()
    "No one answered."
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    "Chu Heyu lowered her head and fell silent for a moment, then looked across the table again."
    show chuheyu yansu at stand_middle onlayer role with dissolve
    play music bgm_jinzhang fadein 1.0
    $ set_avatar("chuheyu","yansu")
    voice CHY_045
    Chuheyu "I asked, where's Yu Lin?"
    play sound "audio/effect/kaimensheng.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    "Only then did an obviously young researcher rush in and whisper a couple of words to the deputy across the table."
    "The deputy nodded, then slowly stood up."
    Yanjiurenyuan "President Yu is in surgery right now and can't make the meeting. As a stand-in, I'll be taking President Yu's place—"
    show chuheyu shengqi onlayer role with dissolve
    $ set_avatar("chuheyu","shengqi")
    voice CHY_046
    Chuheyu "She didn't come when the old man was on his deathbed, she didn't come when he passed, and today—the seventh day since he passed—she didn't come either."
    $ hide_avatar_temporarily()
    "At this point, Chu Heyu's tone had begun to tremble noticeably."
    $ set_avatar("chuheyu","shengqi")
    voice CHY_047
    Chuheyu "Is she really that busy?"
    $ hide_avatar_temporarily()
    Yanjiurenyuan "Saving a life is far more important than mourning one."
    play sound "audio/effect/zhuozi.mp3"
    hide chuheyu onlayer role
    scene fj 05 onlayer background
    "Bang!"
    "Finally, someone from the overseas faction couldn't take it anymore and slammed the table as they stood up."
    Shangwurenyuan "You've gone too far!!"
    "The domestic faction, too, looked like they'd been nursing long-simmering resentment."
    Yanjiurenyuan "Who's going too far, exactly? No matter how big the issue, when there's surgery, everything else waits!"
    Shangwurenyuan "Do you even realize how important today's meeting is?! Can't someone else handle the surgery??"
    Yanjiurenyuan "We don't have the time to listen to you cooking up number traps. There's one—and only one—issue we're here to discuss."
    Yanjiurenyuan "When the hell are we finally getting full funding?! The current funding can't sustain the research at all."
    Shangwurenyuan "Didn't we already discuss that? Your ideas are completely unrealistic!!"
    "The whole office was in such an uproar it felt like it might be ripped apart."
    "I looked at Chu Heyu, but she just unhurriedly took a sip from the cup of tea on the table, as if waiting for something."
    "Until—"
    play sound "audio/effect/kaimensheng.mp3"
    "Click!"
    scene bg huiyishi onlayer background with dissolve
    "The main door opened at the sound—not loud, but it silenced the entire room."
    "The only sound in the whole space was shoe soles dragging across the floor. Then a figure emerged from behind the door."
    show chuheyu yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_048
    Chuheyu "Yu Lin."
    $ hide_avatar_temporarily()
    "She wore plain cloth shoes with no brand visible, her white lab coat was still stained with blood, and on closer inspection there were even food crumbs at the cuffs."
    "But for some reason, try as I might, I couldn't get a clear look at her face."
    show yulin jingya at stand_right onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_001
    Yulin "Huh?"
    $ hide_avatar_temporarily()
    "The person also seemed to have noticed me and came straight toward me."
    hide chuheyu onlayer role with dissolve
    show yulin jingya at right_to_middle onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_011
    Wujie "Director Yu, what's—"
    $ hide_avatar_temporarily()
    "Sister Wu seemed to hesitate over whether to stop the person, but during that time, the person had already walked right up to me."
    $ set_avatar("yulin","jingya")
    voice YL_002
    Yulin "…Hebai."
    hide yulin onlayer role with dissolve
    scene CG02_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The person crouched down in front of me, a faint whiff of blood about them."
    voice YL_003
    Yulin "Do you still remember who I am?"
    "And only now did I finally get a clear look at her face."
    "Indelible exhaustion, faint, flickering shock and pain, and—"
    voice CHB_048
    Chuhebai "Lamp… light…"
    $ grant_achievement_once("ACHIEVEMENT_3")
    "Yes, a face almost exactly like the Lamplighter's."
    play music "audio/effect/ErMing.mp3"
    "Bzzz!!!"
    scene CG02_02 onlayer background with dissolve
    "And the moment I realized it, a violent ringing exploded in my ears, and I began struggling to breathe."
    "The whole world turned into a nauseating red, twisting, spinning—"
    "slowly carrying me away from this world."
    scene CG02_03 onlayer background with dissolve
    voice YL_004
    Yulin "What's wrong with you? Tell me what you're feeling right now."
    "The person seemed to be laying me down flat, frantically trying to do something, but with the last shred of my strength I only managed to get one sentence out."
    voice CHB_049
    Chuhebai "Dark… getting dark… it's coming."

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene op onlayer background with dissolve
    $ renpy.pause(142,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show

    $ hide_avatar_temporarily()
    "The black curtain pressed down over my eyes, sinking lower and lower."
    "Just as I couldn't breathe and my whole body suddenly went numb, I distinctly felt the warmth of a palm."
    $ set_avatar("yuxin","nanguo")
    voice DDR_033
    Diandengren "It's okay, it's okay, I'm right here with you."
    voice DDR_034
    Diandengren "I'm right here beside you."
    $ hide_avatar_temporarily()
    "That warm voice enveloped my consciousness, dragging me little by little into the distance."
    "When, exactly, did all this begin?"
    play music bgm_huiyi fadein 1.0
    scene fj 06 onlayer background with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_035
    Diandengren "‘When the Little Prince and his party arrived on this planet, they greeted the Lamplighter with great respect:’"
    $ hide_avatar_temporarily()
    "Yes, I remember now."
    "My earliest memory began in a hospital room."
    "I lay in bed, drifting in that haze where day and night were indistinguishable, drifting, drifting."
    "Until one day, I suddenly heard her voice—"
    $ set_avatar("yuxin","weixiao")
    voice DDR_036
    Diandengren "‘Good morning—why did you just put out the streetlamp?’"
    voice DDR_037
    Diandengren "‘Good morning. — That’s the order,’ the lamplighter replied."
    voice DDR_038
    Diandengren "‘What’s the order?’"
    voice DDR_039
    Diandengren "‘To put out my streetlamp’—Good evening."
    $ hide_avatar_temporarily()
    "The ceiling was steeped in the sunset’s orange, and the orange room echoed with her voice."
    "And the voice seemed to be telling a story from *The Little Prince*—one called ‘The Lamplighter’."
    $ set_avatar("yuxin","weixiao")
    voice DDR_040
    Diandengren "‘Then why did you light it again?’"
    voice DDR_041
    Diandengren "‘That’s the order,’ the lamplighter replied."
    voice DDR_042
    Diandengren "‘I don’t understand,’ said the little prince."
    voice DDR_043
    Diandengren "‘There’s nothing to understand. An order is an order,’ the lamplighter replied. ‘Good morning.’"
    voice DDR_044
    Diandengren "So he put out the streetlamp again."
    voice DDR_045
    Diandengren "Then, holding a red-checkered handkerchief, he wiped his forehead."
    voice DDR_046
    Diandengren "‘I have a terrible job. It used to be bearable: put out the lamp in the morning, light it in the evening, and the rest of the time I rested during the day and slept at night…"
    scene bg bingfang_huiyi onlayer background with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_050
    Chuhebai "…Stop reading."
    $ hide_avatar_temporarily()
    "I interrupted her, because I already knew how the story ended."
    "The lamplighter would need to light the lamp once a minute and put it out once a minute, without ever stopping."
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_047
    Diandengren "Hmm? You don’t like this story?"
    $ hide_avatar_temporarily()
    "She seemed a little surprised by that."
    $ set_avatar("chuhebai","beishang")
    voice CHB_051
    Chuhebai "It’s just a stupid Sisyphean story—a desperate person doing a desperate thing."
    voice CHB_052
    Chuhebai "I hate stories like this."
    $ set_avatar("yuxin","weixiao")
    voice DDR_048
    Diandengren "Really… You think the lamplighter is pitiful?"
    $ hide_avatar_temporarily()
    "Her tone was quite lighthearted, enough to make me feel a little irritated."
    $ set_avatar("chuhebai","beishang")
    voice CHB_053
    Chuhebai "If it were you, would you like a job like that?"
    voice CHB_054
    Chuhebai "In that almost endless stretch of time, doing nothing but turn the lamp on and off."
    $ set_avatar("yuxin","weixiao")
    voice DDR_049
    Diandengren "Hmm—"
    $ hide_avatar_temporarily()
    "The voice sounded for a while, then finally dissolved into a soft laugh."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_050
    Diandengren "Maybe it’s a little boring at first, but I’d end up liking the job."
    $ set_avatar("chuhebai","jingya")
    voice CHB_055
    Chuhebai "Why?"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_051
    Diandengren "Because when the world goes dark, there’s always a child like you who’s afraid of the dark, looking for a lamp to light the way."
    voice DDR_052
    Diandengren "I’d be quite content to light this lamp for you."
    $ hide_avatar_temporarily()
    "From then on, she stayed by my side, inseparable."
    "Whether by day or by night, whether awake or dreaming."
    hide yuxin onlayer role with dissolve
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0
    

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_youxian fadein 1.0
    play sound "audio/effect/yugang.ogg" loop

    window show
    $ quick_menu = True

    
    $ set_avatar("chuheyu","yansu")
    voice CHY_049
    Chuheyu "Ah—don't move!"
    $ hide_avatar_temporarily()
    "When I came to again, I found myself in a room."
    "The ceiling above me was strange yet familiar, and with a slight turn of my neck I could see the sky outside the window."
    "The furnishings were utterly ordinary: a desk, a rocking chair, a computer, a sofa. If not for the monitor by the bed, I'd hardly have taken it for a hospital room."
    "没记错的话，这里应该是楚氏集团下属医院的VIP病房，设备齐全可满足日常起居。"
    $ set_avatar("chuhebai","jingya")
    voice CHB_056
    Chuhebai "Hm?"
    $ hide_avatar_temporarily()
    "But—had I just imagined hearing something?"
    $ set_avatar("chuheyu","yansu")
    voice CHY_050
    Chuheyu "I told you not to move. You're the one who said Hebai can't stand the smell of blood, right? And you still came here like this after knowing that!"
    $ hide_avatar_temporarily()
    "Ah, so it wasn't my imagination. It came from the shower."
    $ set_avatar("yulin","buman")
    voice YL_006
    Yulin "But I don't smell anything anymore."
    $ set_avatar("chuheyu","yansu")
    voice CHY_051
    Chuheyu "That's because you've been marinated in it—your nose is numb, so of course you can't smell it! Hey, you're nearly thirty, don't act like a kid!"
    $ set_avatar("yulin","buman")
    voice YL_007
    Yulin "I disinfected it earlier, so that should be fine, right?"
    $ set_avatar("chuheyu","yansu")
    voice CHY_052
    Chuheyu "The smell of disinfectant won't do either. Close your eyes—one last rinse and I'll let you go!"
    $ hide_avatar_temporarily()
    "Then the shower room echoed with water again, and before I knew it, the Lamplighter was standing in the shower doorway, watching me."
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_053
    Diandengren "The moment I think that Yulin looks like me and Chuheyu looks like you, a rather dubious mental image pops into my head."
    $ set_avatar("chuhebai","jingya")
    voice CHB_057
    Chuhebai "You hate baths too?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_054
    Diandengren "That's not it, but... what kind of relationship is it, exactly, where you can bathe together?"
    hide yuxin onlayer role with dissolve
    stop sound
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Meanwhile, the water stopped, but the commotion in the shower room didn't let up."
    $ set_avatar("yulin","buman")
    voice YL_008
    Yulin "Where are my clothes?"
    $ set_avatar("chuheyu","yansu")
    voice CHY_053
    Chuheyu "I had someone take the old clothes to be dry-cleaned. Wear this set."
    $ set_avatar("yulin","buman")
    voice YL_009
    Yulin "My clothes..."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_054
    Chuheyu "The styles are exactly the same, right?? I even had them pick these out specially."
    $ set_avatar("yulin","yansu")
    voice YL_010
    Yulin "The old clothes are more comfortable..."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_055
    Chuheyu "We're seeing Hebai soon—are you sure? Listen to me!"
    $ hide_avatar_temporarily()
    "The bathroom finally fell quiet, and then—"
    $ set_avatar("yulin","yansu")
    voice YL_011
    Yulin "All right, she's about to wake up. I should go check on her."
    $ set_avatar("chuheyu","jingya")
    voice CHY_056
    Chuheyu "No, your hair's not—"
    play sound "audio/effect/kaimensheng.mp3" 
    $ hide_avatar_temporarily()
    "Click!"
    scene bg bingfang_baitian onlayer background with dissolve
    "With that crisp click, the bathroom door opened, and a billowing cloud of fragrant steam poured out."
    show sd_03 at sd onlayer role with dissolve
    "The moment Yulin stepped out, she grabbed the tablet on the cabinet, while Chuheyu chased after her with a hair dryer."
    $ set_avatar("chuheyu","jingya")
    voice CHY_057
    Chuheyu "Ah..."
    $ hide_avatar_temporarily()
    "Then, already sitting up in bed, I exchanged a helpless look with him."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_055
    Diandengren "楚氏集团两大boss私下交情莫逆，竟同室而浴！"
    voice DDR_056
    Diandengren "How many hundred thousand copies do you think that headline would sell?"
    $ hide_avatar_temporarily()
    "In any case, I'd buy a copy."
    $ set_avatar("chuheyu","huangzhang")
    voice CHY_058
    Chuheyu "Ah... no... just hear me out—"
    hide sd_03 at sd onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Chuheyu was still dithering over where to put the hair dryer, while Yulin, without batting an eye, had already sat down beside me and pulled the bedside device over."
    show yulin yansu at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_012
    Yulin "Feeling all right? Any nausea, headaches, dizziness, or anything like that?"
    $ hide_avatar_temporarily()
    "Her voice was calm and professional—except the body wash was so fragrant I zoned out a little."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_058
    Chuhebai "A little dizzy."
    $ set_avatar("yulin","yansu")
    voice YL_013
    Yulin "Then I'll run another check. I'm concerned the earlier data might be off."
    $ hide_avatar_temporarily()
    "I readily started unbuttoning my shirt so she could attach the electrodes, but Yulin stopped me."
    $ set_avatar("yulin","yansu")
    voice YL_014
    Yulin "Just lie on the bed."
    show chuheyu ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_059
    Chuheyu "那台机器是MT20。"
    $ hide_avatar_temporarily()
    "Chuheyu finally found a spot for the hair dryer and took a seat not far from us."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_058_1
    Chuhebai "MT20？"
    $ hide_avatar_temporarily()
    "I'd heard that name before."
    $ set_avatar("chuhebai","jingya")
    voice CHB_058_2
    Chuhebai "The prototype Catrilan and Chu Medical jointly unveiled at the earlier press conference?"
    $ hide_avatar_temporarily()
    "A device that, once the bed's framework was designed, used bioelectric current monitoring to diagnose the body's condition in real time."
    "Catrilan had once discussed whether the invention could be used directly for region-wide scans, but the proposal was shelved over ethical concerns."
    $ set_avatar("chuhebai","jingya")
    voice CHB_059
    Chuhebai "Wasn't this thing only released three months ago?"
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_060
    Chuheyu "The hospital you're at is Chu Biotech's affiliated hospital—all Chu Group research gets applied here first."
    $ set_avatar("yulin","yansu")
    voice YL_015
    Yulin "Quiet!"
    show chuheyu kuxiao at right_to_right onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Chuheyu gave a helpless smile, then stepped back and stood against the wall, silently watching Yulin work on me."
    hide chuheyu onlayer role with dissolve
    show yulin minzui at middle_to_right onlayer role with dissolve
    "Before long, Yulin gave the keyboard a light tap and turned to me with a rather complicated expression."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_061
    Chuhebai "...Doctor?"
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_016
    Yulin "Sigh..."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_057
    Diandengren "Oh dear, oh dear..."
    voice DDR_058
    Diandengren "A doctor sighing in front of you—that's terrifying!"
    $ hide_avatar_temporarily()
    "Yulin pushed the device aside, turned to me, and asked—"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_017
    Yulin "Do you only eat twice a day?"
    $ hide_avatar_temporarily()
    "Huh?"
    "That question... seems... more normal than I expected?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_062
    Chuhebai "Yes... that's... right..."
    $ set_avatar("yulin","yansu")
    voice YL_018
    Yulin "Only five hours of sleep at night?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_063
    Chuhebai "Because of Catriland... you know, it's been really busy."
    $ set_avatar("yulin","yansu")
    voice YL_019
    Yulin "And you've still got too much caffeine in your system."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_064
    Chuhebai "When I'm up late working, sitting in meetings, drafting proposals—I do need it."
    $ set_avatar("yulin","yansu")
    voice YL_020
    Yulin "Weight loss?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_065
    Chuhebai "That's... wait, my weight is in this database too? From when? Before I went abroad?"
    $ hide_avatar_temporarily()
    show yulin tanqi onlayer role with dissolve
    "The more she spoke, the more complicated Yulin's expression grew."
    "Finally, she pressed the room's call button as if giving up."
    $ set_avatar("wujie","yansu")
    voice WJ_012
    Wujie "What would you like?"
    $ hide_avatar_temporarily()
    "Sister Wu poked her head in at the door."
    $ set_avatar("yulin","tanqi")
    voice YL_021
    Yulin "Are you her housekeeper?"
    $ set_avatar("wujie","yansu")
    voice WJ_013
    Wujie "Sort of... I guess you could say that?"
    $ hide_avatar_temporarily()
    "Sister Wu looked at Chuheyu, and Chuheyu, leaning against the wall, nodded."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_062
    Chuheyu "As of today, you are."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_024
    Yulin "……"
    $ hide_avatar_temporarily()
    "Yulin stared at Chuheyu for a moment, at a loss for words, then pulled out the computer hidden under the equipment and started writing a prescription."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_026
    Yulin "Whatever you originally wanted her to do, she's confined for two weeks starting now—no contact with any work."
    voice YL_027
    Yulin "Her daily routine will follow the protocol from the psychiatry department next door, with Housekeeper Wu supervising."
    stop music
    hide chuhebai onlayer role
    hide yulin onlayer role
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice DR_007
    Zhongren "What??"
    pause 2.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    show chuhebai miyanxiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_066
    Chuhebai "Dr. Yu—"
    show chuheyu jingya at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","jingya")
    voice CHY_067
    Chuheyu "Yulin, are you crazy?!"
    $ hide_avatar_temporarily()
    "Thanks, Dr. Yu. First time I've heard the big-shot CEO yell."
    $ set_avatar("chuheyu","jingya")
    voice CHY_068
    Chuheyu "The very day the Chu Group's largest shareholder returned to China, she was placed under house arrest in the hospital for two weeks—you know what'll happen if word gets out, right?"
    voice CHY_069
    Chuheyu "I already had my hands full burying the story that you scared her into fainting—and now you pull this too??"
    show yulin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_028
    Yulin "You brought that up just a few words ago, CEO—already forgotten?"
    $ set_avatar("chuheyu","jingya")
    voice CHY_070
    Chuheyu "Hospital matters are yours to handle, sure, but—"
    $ set_avatar("yulin","weixiao")
    voice YL_029
    Yulin "Is Hebai's health an in-hospital matter or an out-of-hospital one?"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_071
    Chuheyu "You... I..."
    $ hide_avatar_temporarily()
    "The big-shot CEO stalled for a moment, then finally shook his head."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_072
    Chuheyu "Fine. I'll step out and make the arrangements in a bit, but don't cause me any more trouble."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_030
    Yulin "I don't care about your business."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_073
    Chuheyu "That's exactly why you're the problem..."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_067
    Chuhebai "Um—"
    $ hide_avatar_temporarily()
    "I timidly decided to speak up."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_068
    Chuhebai "Even though— I mean, even though..."
    voice CHB_069
    Chuhebai "Even though I heard all sorts of rumors on the way here about the two of you being on bad terms, and I could tell from the atmosphere in the meeting room..."
    voice CHB_070
    Chuhebai "But... what's it really like between you two?"
    voice CHB_071
    Chuhebai "If you're on bad terms, you're at the 'sharing one bottle of shampoo' level."
    voice CHB_072
    Chuhebai "If you're on good terms, then from the moment I walked in you've been trading barbs in words I don't understand."
    hide chuheyu onlayer role
    hide yulin onlayer role
    hide chuhebai onlayer role
    scene fj 35 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice DR_001
    Liangren "Huh?"

    pause 1.0

    $ hide_avatar_temporarily()
    "Hearing this, Yulin and Chuheyu froze for a moment, then slowly looked at each other."
    $ set_avatar("wujie","yansu")
    voice WJ_014
    Wujie "I'll go see to the second young lady's luggage first. If you need anything, just call me."
    $ hide_avatar_temporarily()
    "Sister Wu tactfully slipped out of the room."
    play sound "audio/effect/guanmen.mp3"
    "Click!"
    scene fj 36 onlayer background with dissolve
    voice DR_002
    Liangren "No such thing!/How could that be?"
    "At the sound of the door closing, as if a starting gun had fired, both of them shouted at once."
    voice DR_003
    Liangren "She meddles in hospital affairs every day—/This guy always goes over budget—"
    voice DR_004
    Liangren "And she even—/Her train of thought just—"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_073
    Chuhebai "Stop!"
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "I understood why Sister Wu had slipped out."
    "They were so in sync they were practically one person, and yet every sentence had to land a jab on the other."
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_074
    Chuhebai "One at a time, okay? If you both talk at once, I can't tell who's speaking."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_075
    Chuhebai "You first, Dr. Yu."
    show yulin ce_minzui at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_035
    Yulin "……"
    $ hide_avatar_temporarily()
    "Yulin's expression turned complicated again for a moment, and in the end she let out a sigh."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_036
    Yulin "Forget it. It's nothing."
    show chuheyu shengqi at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","shengqi")
    voice CHY_078
    Chuheyu "Nothing? You're telling me it's nothing?????"
    $ hide_avatar_temporarily()
    "Those words were like a spark dropped into oil. Chuheyu slammed his hand on the table and stood up, hair dryer in hand."
    $ set_avatar("chuheyu","shengqi")
    voice CHY_079
    Chuheyu "The old man did so much for us, and yes, things did happen between us—but you didn't even want to go to his funeral. What are you playing at?"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_037
    Yulin "You're holding a hair dryer. What are you planning to do with it?"
    $ hide_avatar_temporarily()
    "Eh?"
    "Is this really the time to be worrying about that?"
    "Chuheyu looked at the hair dryer he'd picked up without thinking, then at Yulin, and finally—"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_082
    Chuheyu "Forget it..."
    $ hide_avatar_temporarily()
    "He set the hair dryer on my nightstand."
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_082_1
    Chuheyu "If you let your hair air-dry, it tends to stick up, so once you're done, remember to blow-dry it yourself."
    voice CHY_082_2
    Chuheyu "I'll go clean up the mess you left behind."
    hide chuheyu onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    "Chuheyu slammed the door and stormed out, disappearing from the doorway."
    "So this is the power to send the CEO storming off...? Impressive."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_038
    Yulin "……"
    hide chuhebai onlayer role
    hide yulin onlayer role with dissolve
    scene fj 07 onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    $ hide_avatar_temporarily()
    "Meanwhile, Yulin stayed by my bed, still without a flicker of expression, jotting something onto her tablet."
    "This—"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_075_1
    Chuhebai "Doctor Yu?"
    $ set_avatar("yulin","yansu")
    voice YL_039
    Yulin "Hmm?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_076
    Chuhebai "Doctor Yu, you didn't... defend yourself just now."
    $ set_avatar("yulin","minzui")
    voice YL_040
    Yulin "Mm..."
    "She fell silent for two seconds, as if searching for the right words, but in the end she seemed to decide to just tell the truth."
    $ set_avatar("yulin","minzui")
    voice YL_046
    Yulin "That's because he knows my reasons too... He even accepts them, so he didn't say a word."
    voice YL_047
    Yulin "But I really did forget that I owe you an explanation too—"
    $ hide_avatar_temporarily()
    "Yulin stopped writing, as if she'd given up."
    $ set_avatar("yulin","yansu")
    voice YL_048
    Yulin "I didn't go to the venue that day simply because there were patients, and the on-call surgeons were shorthanded."
    voice YL_049
    Yulin "I figured the old man wouldn't have wanted me to abandon my patients to attend his memorial service."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_081
    Chuhebai "That's true, I suppose..."
    scene bg bingfang_baitian onlayer background with dissolve
    show yulin minzui at stand_right onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_051
    Yulin "Rather than dwell on that—"
    $ hide_avatar_temporarily()
    "Yulin looked at me."
    $ set_avatar("yulin","minzui")
    voice YL_052
    Yulin "How have you been all these years since you went abroad?"
    show chuhebai sikao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_082
    Chuhebai "Abroad? You mean... my research?"
    show yulin miyanxiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Yulin's eyebrow twitched."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_083
    Chuhebai "Ah, no work talk, no work talk."
    $ hide_avatar_temporarily()
    "Coming from the person in front of me, that didn't sound very convincing."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_084
    Chuhebai "It's just... how do I put it... I've been through a lot."
    voice CHB_085
    Chuhebai "I studied, opened a flower shop, ended up closing it, and joined Catriland."
    show yulin ce_sikao onlayer role with dissolve
    $ set_avatar("yulin","ce_sikao")
    voice YL_053
    Yulin "Flowers...?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_086
    Chuhebai "Mm..."
    $ hide_avatar_temporarily()
    "I lowered my head and gathered my thoughts."
    hide yulin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene fj 08 onlayer background with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_087
    Chuhebai "I mean, after I went abroad, I just kept noticing those bright flowers."
    voice CHB_089
    Chuhebai "—Where exactly did they come from, and what made them end up in someone's hands?"
    voice CHB_091
    Chuhebai "Would I ever be able to give flowers to the person I had in mind?"
    voice CHB_092
    Chuhebai "Thinking about it like that... one day I thought, why not open a flower shop? And then I did."
    $ set_avatar("yulin","ce_yansu")
    voice YL_054
    Yulin "So... what happened after that? Why did you close the flower shop?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_093
    Chuhebai "Actually... it wasn't for any particularly important reason."
    $ hide_avatar_temporarily()
    "I looked at my fingers, trying to straighten them one by one, then press them back down."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_094
    Chuhebai "I just suddenly understood."
    voice CHB_095
    Chuhebai "I realized that flowers bloomed and faded while I just sat there, doing nothing."
    voice CHB_096
    Chuhebai "And while I did nothing, everything in the world was changing."
    voice CHB_097
    Chuhebai "Around that time, I received an invitation from Catriland — 'The Lightness of Changing the World.'"
    voice CHB_098
    Chuhebai "I thought, since the world is always changing, having it change because of me is better than doing nothing."
    $ set_avatar("yulin","minzui")
    voice YL_055
    Yulin "So... were you happy? With the flower shop and your time in Catriland?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_099
    Chuhebai "Whether I was happy or not, honestly, I can't really judge. But how do I put it?"
    voice CHB_100
    Chuhebai "I went to a lot of places, saw a lot of things, and realized the world is big, yet empty."
    voice CHB_101
    Chuhebai "And all of us are looking for something in this big, empty world. I just haven't found it yet. That's all."
    $ set_avatar("yulin","ce_minzui")
    voice YL_056
    Yulin "I see..."
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Yulin murmured to herself, slowly reaching out toward me, as if trying to grasp something."
    "But in the end, she just hung the medical chart at the head of my bed. The machine blinked, and its indicator light came on."
    "And after that, for the first time, I saw her smile genuinely."
    show yulin weixiao at stand_middle onlayer background with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_057
    Yulin "Maybe what you're looking for is closer than you think."
    voice YL_058
    Yulin "You're not in the best of health, so don't push yourself. Since you don't have to worry about anything right now, get some proper rest."
    hide yulin onlayer role with dissolve 
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg yewan onlayer background with dissolve
    play music bgm_anjing fadein 1.0

    window show
    $ quick_menu = True


    $ hide_avatar_temporarily()
    "After Yulin left, the day passed uneventfully."
    "Worn out from the journey, I dutifully followed Yulin's schedule: meals, rehab exercises, and chatting with the lamplighter."
    "Then I stared blankly at the sky full of stars."

    scene bg bingfang_dengguang onlayer background with dissolve

    $ set_avatar("chuhebai","weixiao")
    voice CHB_102
    Chuhebai "They really do look alike..."

    show yuxin ce_duzui at stand_middle onlayer role with dissolve

    $ set_avatar("yuxin","ce_duzui")
    voice DDR_060
    Diandengren "Me and Yulin?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_103
    Chuhebai "Though our personalities couldn't be more different."

    show yuxin ce_huaixiao onlayer role with dissolve

    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_061
    Diandengren "If you're gonna put it that way, I've got a theory."
    $ hide_avatar_temporarily()
    "The Lamplighter leaned right against the windowsill."
    $ set_avatar("chuhebai","sikao")
    voice CHB_104
    Chuhebai "For example?"

    show yuxin weixiao onlayer role with dissolve

    $ set_avatar("yuxin","weixiao")
    voice DDR_062
    Diandengren "My look didn't come out of nowhere."
    voice DDR_063
    Diandengren "In other words, I was probably born from your brain modeling me on an image that already existed."
    voice DDR_064
    Diandengren "She's way more grown-up than me now, sure—but what about before you went abroad?"
    voice DDR_065
    Diandengren "Maybe you just pasted her face onto me?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_105
    Chuhebai "Not impossible. It's just that the way you're putting it makes it sound like stand-in fic."
    $ set_avatar("yuxin","weixiao")
    voice DDR_066
    Diandengren "I like turning stand-ins into the main course. So what? Is that a crime?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_106
    Chuhebai "You..."

    show yuxin duzui onlayer role with dissolve

    $ set_avatar("yuxin","duzui")
    voice DDR_067
    Diandengren "Oh, right. The doctor said she'd come see you tonight."
    $ set_avatar("chuhebai","yansu")
    voice CHB_107
    Chuhebai "Ah... her."
    $ set_avatar("yuxin","duzui")
    voice DDR_068
    Diandengren "I bet she's heard about you fainting today."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_108
    Chuhebai "Fine, fine. Another doctor visit."
    $ hide_avatar_temporarily()
    "I really didn't want to see her, but drowsiness came over me first."
    "It wasn't even ten yet, which was unusual for someone used to falling asleep at three in the morning."
    "Maybe it was jet lag. Maybe the rain back home."
    "Or maybe it was those people, familiar yet unfamiliar."
    "Forget it. Just sleep."
    "I buried my face in the pillow and let the darkness creep up around me."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_069
    Diandengren "See you on the other side."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "At that, I sank into darkness."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yisheng fadein 1.0
    window show
    $ quick_menu = True

    $ set_avatar("yuxin","duzui")
    voice DDR_070
    Diandengren "So, Hebai here—for all she's a young lady—went and ran off to the godforsaken backwoods of Catrilan—"
    $ set_avatar("yuxin","weixiao")
    voice DDR_072
    Diandengren "Ah, she's here."
    $ hide_avatar_temporarily()
    "I found myself sunk into a leather sofa deep enough to swallow a person whole; the air carried a nostalgic incense."
    "The logs in the fireplace crackled, and a huge landscape painting hung on the wall, showing an endless sea of flowers."
    "The doctor, whose face I couldn't make out, flipped through a very, very thick book by the fire, unhurried, exuding a sense of ease."
    "Behind the doctor stood a rather antique-style mantel clock, its intricate ornamentation making its origin and era impossible to guess."
    "The only things out of place were the computer chair and game console in the corner, and the snack vending machine beside them—and the Lamplighter was right there."
    play sound "audio/effect/daji.mp3"
    "Snap!"
    "The doctor closed the book and leaned forward slightly."
    show yisheng yisheng at stand_left onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_001
    Yisheng "All right, time's limited. Shall we begin?"
    $ hide_avatar_temporarily()
    "I opened my eyes wide, trying to see clearly, but just like countless times before, I couldn't make out her face at all."
    show chuhebai tanqi at stand_right onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_109
    Chuhebai "I just hope this interrogation ends soon."
    $ set_avatar("yisheng","yisheng")
    voice Doc_002
    Yisheng "That's up to you."
    $ hide_avatar_temporarily()
    "This place is clearly part of my inner world, yet the one in charge is this “therapist” in front of me."
    "Whenever reality pushes me to the point of blacking out, she appears and sorts out the things I don't want to touch."
    "It works, but it's annoying."
    $ set_avatar("yisheng","yisheng")
    voice Doc_003
    Yisheng "So you ignored my diagnosis and your grandfather's letter, took an extended leave from Catrilan, and came back here."
    voice Doc_004
    Yisheng "How are you feeling now?"
    $ hide_avatar_temporarily()
    "Of course, she seems none too pleased with me either."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_110
    Chuhebai "She doesn't seem all that happy either."
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_073
    Diandengren "Come on, Doctor, don't be hard on her. The letter told her to live well, and he even gave her a stake."
    voice DDR_074
    Diandengren "And Chu Heyu even sent the memorial service date to the dean's office—isn't that basically telling her to come back?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_005
    Yisheng "...Keep talking nonsense, Lamplighter, and I'll have your snack machine removed."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_075
    Diandengren "Fine, fine, fine... You two carry on, just don't take it out on me."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "The Lamplighter made a gesture of surrender and turned back to his game."
    $ set_avatar("yisheng","yisheng")
    voice Doc_006
    Yisheng "You should know that your condition will only stabilize if you stay abroad."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_076
    Diandengren "And, unsurprisingly, you collapsed on day one—hmm, right into that Dr. Yu's arms."
    $ set_avatar("yisheng","yisheng")
    voice Doc_007
    Yisheng "Thanks for the input, but please go back to your game. As for you, Hebai—"
    $ hide_avatar_temporarily()
    "The doctor looked like she really wanted to give me a piece of her mind, but she held back in the end."
    $ set_avatar("yisheng","yisheng")
    voice Doc_008
    Yisheng "Is it really worth the risk you're taking?"
    voice Doc_009
    Yisheng "You and I both know that, aside from your parents, you don't feel anything for your family."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_111
    Chuhebai "Then is there anyone or anything left I can feel something for?"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_112
    Chuhebai "Of course. In other words, Doctor, every bit of advice you've given me is built on the premise that I avoid mood swings."
    voice CHB_113
    Chuhebai "But... without mood swings, is a person really alive?"
    $ set_avatar("yisheng","yisheng")
    Yisheng "……"
    $ hide_avatar_temporarily()
    "The doctor fell silent."
    hide yisheng onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene fj 09 onlayer background with dissolve
    "The logs in the fireplace crackled, and she casually reached for another log, fed it into the fire, then began poking at it with the fire tongs."
    "Just when I thought she'd go on jabbing at the fire forever, she spoke up."
    $ set_avatar("yisheng","yisheng")
    voice Doc_010
    Yisheng "You were born with a gift for extraordinary sensitivity—and that gift is a curse as well."
    voice Doc_011
    Yisheng "So your body chose to seal it away. That was your survival instinct."
    voice Doc_012
    Yisheng "But your gift doesn't vanish because of that—or rather, its absence is itself a kind of presence."
    voice Doc_013
    Yisheng "You know something is missing, so you keep searching for it, but—"
    $ set_avatar("chuhebai","youyu")
    voice CHB_114
    Chuhebai "‘That thing is closer than I imagined.’"
    $ hide_avatar_temporarily()
    "Suddenly, those words came back to me."
    $ set_avatar("yisheng","yisheng")
    Yisheng "……"
    voice Doc_014
    Yisheng "Xiao Yu is more impulsive than I imagined… though I suppose I can't blame her for it."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_115
    Chuhebai "Sure enough, I must have met her before."
    $ set_avatar("yisheng","yisheng")
    voice Doc_015
    Yisheng "Since you've come this far, there's no reason to keep it from you."
    voice Doc_016
    Yisheng "But you should understand: finding it may also mean losing it."
    voice Doc_017
    Yisheng "If you're not sure what the price is, would you still try to grasp it?"
    voice Doc_018
    Yisheng "Your body had good reason to protect itself."
    $ set_avatar("chuhebai","sikao")
    voice CHB_116
    Chuhebai "Maybe… but what exactly is the price?"
    $ hide_avatar_temporarily()
    "She fell silent again and put the fire tongs back in their place."
    scene bg xinlikaidaoshi onlayer background with dissolve
    show yisheng yisheng at stand_middle onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_019
    Yisheng "By the time you know what the price is, you've already lost it."
    voice Doc_020
    Yisheng "Isn't that just life?"
    $ set_avatar("chuhebai","tanqi")
    Chuhebai "……"
    voice CHB_117
    Chuhebai "…Yeah. That's just how life is."
    play sound "audio/effect/zuozhong.mp3"
    $ hide_avatar_temporarily()
    "Clang! Clang! Clang!"
    "Just then, the mantel clock chimed, and a trace of regret crossed the doctor's face."
    $ set_avatar("yisheng","yisheng")
    voice Doc_022
    Yisheng "Earlier, you and Heyu talked about something called the 【Jingwei Project】, right?"
    $ set_avatar("chuhebai","sikao")
    voice CHB_118
    Chuhebai "You're trying to say—"
    $ set_avatar("yisheng","yisheng")
    voice Doc_023
    Yisheng "Yan Di's young daughter was named Nüwa. Nüwa went to play in the Eastern Sea, drowned and never returned, and so she became Jingwei, who forever carries branches and stones from the Western Mountains in her beak to fill in the Eastern Sea."
    hide yisheng onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Her voice carried a trace of loneliness, and the therapy room grew hazier along with it, until it vanished completely."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg bingfang_huanghun onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "Although when I asked for leave, Catrilana had also told me not to dwell on things once I got back and to get some proper rest."
    "But normally, even when I had free time, I'd have my laptop set up, looking up papers and revising blueprints, and now—"
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_119
    Chuhebai "I didn't expect Dr. Yu to actually cut off all my internet access."
    $ hide_avatar_temporarily()
    "—All I could do was lean at the window, munching on a pear as I watched the patients downstairs do their morning exercises."
    show wujie yansu at stand_right onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_015
    Wujie "I'm sorry, but Director Yu gave orders that you need to rest and recuperate, and that all work is forbidden during this period."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_018
    Wujie "Actually, they're all just concerned about you, Second Miss."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_123
    Chuhebai "Yeah, yeah, I know."
    $ hide_avatar_temporarily()
    "As I said it, I bit down hard on the pear in my hand."
    $ set_avatar("chuhebai","youyu")
    voice CHB_124
    Chuhebai "It's just that being suddenly idle feels strange to me."
    $ hide_avatar_temporarily()
    "Or rather, it makes me uneasy."
    "When the things that filled my time suddenly disappear, the emptiness of the world is laid bare in an instant."
    "That's what I'm really afraid of."
    "……"
    hide wujie weixiao onlayer role with dissolve
    hide chuhebai youyu onlayer role with dissolve
    play sound "audio/effect/qiaomen.ogg"
    "Knock, knock!"
    "Just as I was still running my mouth, someone knocked, and the door was flung wide open—Yulin stood behind it, with a group of doctors in tow."
    $ set_avatar("yulin","yansu")
    voice YL_062
    Yulin "That's my patient."
    $ hide_avatar_temporarily()
    "The doctor behind her nodded and passed Yulin a rather old folder, and she came over to me by herself."
    show yulin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_063
    Yulin "How are you feeling? Any of that dizziness from earlier?"
    show yulin at middle_to_right onlayer role with dissolve
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_128
    Chuhebai "No, just a little uneasy from having nothing to do. Everything else is fine, and—"
    $ hide_avatar_temporarily()
    "As I spoke, I stole a glance at the group of doctors off in the distance; they seemed to be discussing something in jargon I couldn't follow."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_129
    Chuhebai "—Yesterday I was swarmed by cameras, and today it's suddenly as if nobody knows me at all. Honestly, it's a little unexpected."
    voice CHB_130
    Chuhebai "It feels like I've suddenly wandered into another world."
    show yulin ce_miyanxiao onlayer role with dissolve
    $ set_avatar("yulin","ce_miyanxiao")
    voice YL_064
    Yulin "If you want to give an interview, shall I have Chuheyu bring a crew here and set up a livestream studio?"
    $ hide_avatar_temporarily()
    "She didn't look like she was joking, and she was still leafing through my medical chart."
    show chuhebai huangzhang onlayer role with dissolve
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_131
    Chuhebai "Ah, no, no, no. This is good. This is really good."
    $ set_avatar("yulin","ce_miyanxiao")
    voice YL_065
    Yulin "Still, it's normal for you to feel unwell."
    $ hide_avatar_temporarily()
    "The medical chart in her hands was new only on the first page; the rest had already yellowed with age, varying only in how worn they were."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_066
    Yulin "As one of the aftereffects of a traumatic event, your brain deliberately tries to forget certain things."
    voice YL_067
    Yulin "From the people you've met, to the places you've been, the things you've been through... You really did experience all of it, but it won't come to mind."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_132
    Chuhebai "That's right. Like you said, I forgot a lot after that incident."
    $ hide_avatar_temporarily()
    "All I have left of my memories of back home are the way my old house was furnished, a few fragmented scenes, and faint voices."
    "And I can't connect any of it to what I'm seeing now."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","ce_yansu")
    voice YL_068
    Yulin "Actually, strictly speaking, it isn't that you forgot; it's that you can't recall. Those are two different concepts."
    $ hide_avatar_temporarily()
    "Can't recall...?"
    $ set_avatar("yulin","ce_yansu")
    voice YL_069
    Yulin "On top of that, having lived abroad for so long, your current state is fairly normal."
    voice YL_070
    Yulin "But as time goes on and your sense of self changes, you'll gradually recall things. When that happens, be sure to confirm it with me."
    voice YL_071
    Yulin "As your attending physician, I need to stay on top of your physical condition at all times."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_133
    Chuhebai "Then, Dr. Yu, may I ask you a few questions?"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_072
    Yulin "Go ahead, as long as you don't mind Chuheyu hearing it too."
    $ hide_avatar_temporarily()
    "She shot Sister Wu a glance, as if telling her to leave, but Sister Wu returned an apologetic look."
    "Sigh. No wonder the papers said the two of them didn't get along."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_134
    Chuhebai "Can I take a look at my medical records?"
    show yulin ce_sikao onlayer role with dissolve
    $ set_avatar("yulin","ce_sikao")
    voice YL_073
    Yulin "Medical records?"
    $ hide_avatar_temporarily()
    "Yulin glanced at the yellowed file in her hand, then shook her head."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_074
    Yulin "You can, but I wouldn't recommend it."
    voice YL_075
    Yulin "Since there's no record of your traumatic event in the file, the best possible outcome of reading your records is that nothing happens at all."
    voice YL_076
    Yulin "But the file also says that after you asked to see it, you slipped into a coma for three days, and when you woke up, you'd completely forgotten you'd ever read it."
    voice YL_077
    Yulin "If we did it again now, even here in the hospital, there's still no controlling the consequences."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","ce_yansu")
    voice YL_078
    Yulin "As your attending physician, I don't recommend doing something like that."
    $ hide_avatar_temporarily()
    "Well, if she'd put it that way..."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_135
    Chuhebai "All right... but I still have to thank you, Dr. Yu. Even now that you're the director, with how busy you are, you still personally took on my case."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_079
    Yulin "Mm..."
    $ hide_avatar_temporarily()
    "Yulin's expression grew complicated once more, but in the end she put the file away."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_080
    Yulin "I hope you recover soon."
    $ hide_avatar_temporarily()
    "With that, she took two steps back."
    "But in the end she stopped and turned back."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","")
    voice YL_081
    Yulin "The truth is, I was your attending before I ever became director."
    voice YL_082
    Yulin "For the past ten years, I've been your attending. Not once has that changed."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_136
    Chuhebai "Huh?"
    $ hide_avatar_temporarily()
    "Ten... years ago?"
    hide yulin onlayer role with dissolve
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Before I could react, the crowd ahead started bustling again and vanished into the corridor leading down."
    $ set_avatar("chuhebai","jingya")
    voice CHB_137
    Chuhebai "Wait, Dr. Yu, have we... met before?"
    play music bgm_yuxin fadein 1.0
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_077
    Diandengren "Look closer. The person in front of you is me."
    $ set_avatar("chuhebai","jingya")
    voice CHB_138
    Chuhebai "Ah!"
    show yuxin huaixiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "The dream dispersed as if swept away by the wind, and the Lamplighter before me wore a roguish grin."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_078
    Diandengren "What, fallen for me again?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_139
    Chuhebai "Not exactly..."
    $ hide_avatar_temporarily()
    "I leaned back against the windowsill again, watching the sunset stain the lawn crimson."
    $ set_avatar("chuhebai","youyu")
    voice CHB_140
    Chuhebai "It's just... I'm a little nostalgic."
    $ hide_avatar_temporarily()
    "For someone with no past, “nostalgia” itself is a luxury."
    "The Lamplighter could tell what I was thinking, too."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_079
    Diandengren "You're pretty free right now, aren't you?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_141
    Chuhebai "Dr. Yu told me not to push myself."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_080
    Diandengren "The doctor won't scold you for going out for a walk once in a while, will he? It's just that you often coincidentally end up in the same place as her."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_142
    Chuhebai "Frequently coincidentally... Don't you think there's something wrong with your Chinese grammar?"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_081
    Diandengren "Honestly—"
    $ hide_avatar_temporarily()
    "The Lamplighter's tone shifted."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_083
    Diandengren "If you were really that obedient, you wouldn't have fought through every obstacle, ignored every warning, and gotten yourself back to this place."
    $ set_avatar("chuhebai","yansu")
    voice CHB_143
    Chuhebai "Can I take that as a hint that I should do what my therapist doesn't want me to?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_082
    Diandengren "That's explicit—see, at the very beginning, didn't Heyu tell you about two plans, 【Red Sea Project】 and 【Jingwei Project】?"
    voice DDR_082_1
    Diandengren "As head of the company, that was the briefing she should have given you—but she only picked the parts you understood, didn't she?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_144
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "She barely explained 【Red Sea Project】, yet knew the name alone was enough to capture all of my attention."
    "What was really hidden was 【Jingwei Project】."
    "Perhaps it was also the core everyone was reluctant to let me touch."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_084
    Diandengren "Now that Alice has found her rabbit hole, what's there to worry about missing the Cheshire Cat?"
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "I glanced back over my shoulder, and Wujie gave a slight bow."
    show wujie weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_030
    Wujie "Do you have any instructions?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_145
    Chuhebai "Could you please pull up the documents related to 【Jingwei Project】 and let me take a look?"
    show wujie jingya onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_031
    Wujie "Okay... Huh?"
    $ hide_avatar_temporarily()
    "Wujie was momentarily stunned."
    $ set_avatar("wujie","jingya")
    voice WJ_032
    Wujie "Are you sure I'm the one who should handle this?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_085
    Diandengren "Given her position, she'd have to report this up the chain, wouldn't she?—Of course, that could be one of your goals as well."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_146
    Chuhebai "Do everything you have to."
    $ hide_avatar_temporarily()
    "I replied."
    hide wujie onlayer role with dissolve

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0

    scene bg bingfang_dengguang onlayer background with dissolve
    play music bgm_youyu fadein 1.0

    $ quick_menu = True
    window show

    $ hide_avatar_temporarily()
    "That same day, late at night, just as I'd finished dinner and was admiring the moon, there was a knock at the door."
    $ set_avatar("wujie","yansu")
    voice WJ_033
    Wujie "Second Young Miss, the CEO is here."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_147
    Chuhebai "Come in."
    show chuheyu ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_083
    Chuheyu "Honestly, with only my own clearance I can't pull up what you asked for... But I brought your medical records."
    $ hide_avatar_temporarily()
    "As she spoke, she set on the desk a copy of the document I'd already seen that morning—I even remembered how the frayed edge of the penultimate page had curled up slightly from being thumbed through so often."
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_084
    Chuheyu "I went to quite a bit of trouble to keep Yulin from noticing I'd taken these things out. In return—"
    $ hide_avatar_temporarily()
    "She sat herself on the desk, too."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_085
    Chuheyu "—Promise me you'll read it in front of me."
    show chuhebai jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_147_1
    Chuhebai "My medical records... have something to do with 【Project Jingwei】?"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_085_1
    Chuheyu"你的病历，就是【精卫计划】的序章。"
    $ hide_avatar_temporarily()
    "Her expression was calm—at least, she was doing her best to seem calm—but then she smiled, as if she'd come to terms with it."
    $ hide_avatar_temporarily()
    "I sat down at the desk and turned on the desk lamp."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_149
    Chuhebai "Only today did I learn that Director Yu used to be my attending physician."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_087
    Chuheyu "She even told you that, huh."
    voice CHY_087_1
    Chuheyu "Fine, I get it. She doesn't hide things, but she's better than I am at making you back off."
    $ hide_avatar_temporarily()
    "Chuheyu's words sounded a little resigned."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_150
    Chuhebai "You should know she's not the sort who can hide things."
    $ hide_avatar_temporarily()
    "At least, that was the impression she gave at first glance."
    "Fragile, strong, sincere, saying one thing and meaning another—these contradictory words could all, subtly, describe her."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_151
    Chuhebai "Now it's your turn. Before I open this file, is there anything you want to come clean about? Like our past relationship, for instance?"
    $ hide_avatar_temporarily()
    "If Yulin had known me back then, then considering how close the two of them were, she couldn't possibly have had no recollection of me."
    "At least, that's what the fragments of my memory tell me."
    show chuheyu sikao onlayer role with dissolve
    $ set_avatar("chuheyu","sikao")
    voice CHY_088
    Chuheyu "Let me think—"
    hide chuheyu onlayer role
    hide chuhebai onlayer role
    scene CG03 onlayer background with dissolve
    play music bgm_chuheyu fadein 1.0
    $ hide_avatar_temporarily()
    voice CHB_152
    Chuhebai "Huh?"
    "While I was still trying to remember, Chuheyu tilted my chin up with her finger."
    voice CHY_089
    Chuheyu "—If I had to put it in one word, it'd be 'girlfriend,' I guess."
    voice CHB_153
    Chuhebai "Girlfriend?"
    "The word 'girlfriend' pricked my heart like a needle. Chuheyu stared at my face and continued."
    voice CHY_090
    Chuheyu "The heroine who lost her memory in an accident years ago—after all her wandering—finally returned to her hometown."
    voice CHY_091
    Chuheyu "The second female lead, who had once loved the heroine years ago, welcomed her—even though the heroine was right there before her, even though that love was as strong as ever."
    voice CHY_092
    Chuheyu "But she knew full well that the heroine had forgotten her, and that rushing to reveal herself would only make things worse."
    voice CHY_093
    Chuheyu "Traumatic memories could affect the heroine's personality—even leave her unable to live normally."
    voice CHY_094
    Chuheyu "So all she could do was keep silent watch over her, protect her, and suppress her own feelings."
    Chuhebai "……"
    scene bg bingfang_dengguang onlayer background with dissolve
    "And I took her hand away from my chin."
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_154
    Chuhebai "……How much of what you just said did you make up?"
    $ hide_avatar_temporarily()
    "When she heard that, she gave a sly little smile."
    show chuheyu ce_huaixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_huaixiao")
    voice CHY_095
    Chuheyu "A little, just a little."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_155
    Chuhebai "CEO, did you ever want to write novels?"
    show chuheyu ce_jingya onlayer role with dissolve
    $ set_avatar("chuheyu","ce_jingya")
    voice CHY_096
    Chuheyu "Huh? I made it up that well?"
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu ")
    voice CHB_156
    Chuhebai "I didn't say you made it up well. You just looked so happy making it up, so I'm reminding you that you're not cut out for this line of work."
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_097
    Chuheyu "Eh? Do you have to be so harsh?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_157
    Chuhebai "I just instinctively feel it's better to be a little harsher with you."
    $ hide_avatar_temporarily()
    "Otherwise she'd definitely take an inch and run a mile."
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_098
    Chuheyu "Eh? Aren't we sisters? Don't be so cold."
    $ hide_avatar_temporarily()
    "You're the one saying that with that domineering CEO face of yours, right?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_158
    Chuhebai "Then do something reliable for once."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_099
    Chuheyu "Didn't I bring you everything you asked for?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_159
    Chuhebai "So you just brought my medical records...?"
    $ hide_avatar_temporarily()
    "I tried to press the frayed edges of the medical record flat. It looked really old—so old it didn't seem like a bomb at all."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_100
    Chuheyu "The medical record alone is dangerous enough... so dangerous that I canceled everything tonight just to stay by your side."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_160
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "I looked at the Lamplighter; they still had that 'of course' look on their face."
    $ set_avatar("yuxin","duzui")
    voice DDR_087
    Diandengren "You should've known she'd do that when you asked for it, right?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_161
    Chuhebai "……You're surprisingly reliable when it comes to things like this."
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_101
    Chuheyu "After all, you're my precious little sister... Oh, right, and the current key figure at Chu Group."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_162
    Chuhebai "It would've been more touching if you'd left that last bit out."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_102
    Chuheyu "So that's why you said I'm not cut out for writing novels."
    $ hide_avatar_temporarily()
    "Chuheyu gave a wry smile, and for some reason I saw a trace of nostalgia in her expression."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_103
    Chuheyu "Thanks for the sharp critique, but I'd like to keep at it a little longer and see if I can launch my writing career."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_104
    Chuheyu "And personally, I really recommend it. Forget those plans—wouldn't it be nice to just chat with me? I can even bring you bear-shaped cookies."
    $ hide_avatar_temporarily()
    "Uh..."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_163
    Chuhebai "Domineering CEO, is this how you talk at work every day?"
    $ hide_avatar_temporarily()
    "It was so greasy it looked like something that had come wrapped in oiled paper from the previous world's sewer."
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_107
    Chuheyu "Because you're my little sister."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_164
    Chuhebai "……"
    voice CHB_165
    Chuhebai "……Let's go. We're taking you off the family register."
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_108
    Chuheyu "Why?! Besides, we're not even on the same family register!!"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_166
    Chuhebai "I'm striking you from the register."
    $ set_avatar("chuheyu","beishang")
    voice CHY_109
    Chuheyu "Who doesn't love a domineering CEO big sister?"
    hide chuhebai tanqi onlayer role with dissolve
    hide chuheyu beishang onlayer role with dissolve
    scene bg yueliang onlayer background with dissolve
    $ hide_avatar_temporarily()
    "And so, after the cheering died down, Chuheyu still insisted on staying and watched me open the medical chart."
    "Actually, I'd known what was in my medical record from the very start."
    "I'd been frail and sickly since childhood, with a bad heart, so I was kept confined—and my checkup reports ran half a hardcover book thick."
    "But that wasn't the main issue. The main issue was that huge chunks were missing from the middle of the chart, and every appendix read, \"For details, see 【Project Jingwei】, page so-and-so.\""
    "Except for the second-to-last page—it clearly stated that after 【Patient Zero】 was given the drug, the patient entered a state of apparent death, but all vital signs were trending toward stable."
    "Then……what was it? I distinctly remembered something there, but I couldn't grasp it no matter how hard I tried. The memory was right before my eyes, yet behind a pane of glass I couldn't touch."
    $ set_avatar("chuheyu","jingya")
    voice CHY_109_1
    Chuheyu "Hebai?"
    $ set_avatar("chuhebai","beishang")
    voice CHB_166_1
    Chuhebai "I'm fine……I……fine……"
    $ hide_avatar_temporarily()
    "But the tears came pouring down—"
    $ set_avatar("chuhebai","beishang")
    voice CHB_166_2
    Chuhebai "I……"
    stop music
    play music "audio/effect/ErMing.mp3" fadein 1.0
    scene bg white onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Then I realized everything had disappeared."
    "The world turned into a soft white light, and that soft white light turned into bone-chilling rain."
    scene fj 38 onlayer background with dissolve
    "She walked toward me through the rain cascading like a waterfall, then crouched in front of me as if to show me something."
    "And only then did it hit me—wait, was she missing a piece somewhere?"
    "Which piece was missing, exactly? The answer was so simple it was right in front of me, yet I couldn't reach it no matter what."
    "No matter how……"
    $ set_avatar("yuxin","weixiao")
    voice DDR_121
    Diandengren "Don't overthink it."
    $ hide_avatar_temporarily()
    "The Lamplighter gave my head a rough rub."
    "Then the world turned into a sweetness that tasted like strawberries."


    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_huiyi fadein 1.0

    $ quick_menu = True
    window show
    show yulin shengqi at stand_left onlayer role with dissolve
    $ set_avatar("yulin","shengqi")
    voice YL_115_1
    Yulin "Did you think about the consequences of what you did?"
    $ hide_avatar_temporarily()
    "When I could hear again, the faint sound of arguing reached my ears—"
    $ set_avatar("yulin","shengqi")
    voice YL_115_2
    Yulin "Just two weeks. I only asked you to keep her quiet for two weeks—is that any way to go about it?!"
    show chuheyu kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_158_1
    Chuheyu "Two weeks? Hebai came here with a question, looking for an answer."
    show yulin buman onlayer role with dissolve
    $ set_avatar("yulin","buman")
    voice YL_115_3
    Yulin "Then make her understand how serious this is—"
    show chuheyu ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_158_2
    Chuheyu "Right, make her understand. And then what? You really think the words \"serious consequences\" will stop her?"
    voice CHY_158_3
    Chuheyu "She only judges by right and wrong, never by consequences……especially when the consequences only concern herself……"
    show yulin ce_buman onlayer role with dissolve
    $ set_avatar("yulin","ce_buman")
    voice YL_115_4
    Yulin "You……"
    $ hide_avatar_temporarily()
    "For a fleeting second, that voice seemed to catch."
    $ set_avatar("yulin","ce_buman")
    voice YL_115_5
    Yulin "You…… always…… say things I can't very well argue with."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_158_4
    Chuheyu "You, too, always make it so I can't bring myself to say these things……"
    $ hide_avatar_temporarily()
    "I vaguely heard a lighter flick open, then snap shut again—Chuheyu must have instinctively gone to light a cigarette."
    voice CHY_158_5
    Chuheyu "And don't tell me that when you saw her return, you didn't think about unsealing 【Patient Zero's Medical Record】."
    $ hide_avatar_temporarily()
    "Yulin didn't answer, but I could distinctly hear her breathing grow heavier."

    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_158
    Chuheyu "For now, we're only short a few data points—the very ones we managed to stumble across by chance back then—"
    voice CHY_159
    Chuheyu "If 【Jingwei Drug】 is successfully developed, the group's current difficulties will be nothing to worry about; I could even double Chu Corporation's value again."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_115
    Yulin "If 【Jingwei Drug】 is successfully developed, the survival rate of people caught in the disaster could rise by at least thirty percent."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_160
    Chuheyu "And right now, the opportunity is right in front of us."
    $ set_avatar("yulin","minzui")
    voice YL_116
    Yulin "As long as we can get our hands on 【Jingwei Drug】."
    $ hide_avatar_temporarily()
    Liangren "……"
    "The two of them were briefly silent, their breathing growing heavier still, until—"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_162
    Chuheyu "Forget it……"
    $ hide_avatar_temporarily()
    "Chuheyu merely sighed softly; Yulin stayed silent a moment, then only echoed him."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_118
    Yulin "Mm, forget it. Things haven't reached the point of no return."
    voice YL_119
    Yulin "Although things would certainly be much better with 【Jingwei Drug】 than they are now, who can really predict how the future will turn out?"
    voice YL_120
    Yulin "It's just that development of 【Jingwei Drug】 may have to pause for a while."
    $ hide_avatar_temporarily()
    "Yulin paused a little at that."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_121
    Yulin "What about your end? How's the situation?"
    show chuheyu ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_163
    Chuheyu "The group's Extreme Environment Development Department reported not long ago that many of our designs proved their practical worth in the recent earthquake."
    voice CHY_164
    Chuheyu "If we can work things out with Carterlan Institute of Technology, this might actually be a chance to upgrade our equipment and designs."
    show yulin buman onlayer role with dissolve
    $ set_avatar("yulin","buman")
    voice YL_122
    Yulin "And the money?"
    $ hide_avatar_temporarily()
    "Yulin's voice sounded somewhat displeased."
    $ set_avatar("yulin","buman")
    voice YL_123
    Yulin "I can already guess your cash flow is tight."
    voice YL_124
    Yulin "I said I'd halt 【Jingwei Project】 on my end; what about yours?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_165
    Chuheyu "……"
    voice CHY_166
    Chuheyu "All right! I get it! I'll sell off some of the company's businesses to raise cash."
    $ hide_avatar_temporarily()
    "As he spoke, Chuheyu fiddled with the lighter again, producing a crisp metallic click."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_167
    Chuheyu "Honestly, did you have to force it out of me?"
    $ hide_avatar_temporarily()
    "Yulin, meanwhile, got up and patted Chuheyu on the shoulder."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_125
    Yulin "……I know it's hard for you too, but on this, we two have to be on the same page."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_168
    Chuheyu "That's why I don't like these little meetings with you, you know. Every time, we have to talk about something so heavy."
    $ set_avatar("yulin","yansu")
    voice YL_126
    Yulin "I don't want to either, honestly. If we're talking complaints, I've got plenty I could say too. Look, that 【Patient Zero】 is right——"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_169
    Chuheyu "Okay, okay, okay, stop, stop, stop! I know you have it hard too! I'm sorry, I shouldn't have unloaded all this on you like that!"

    $ hide_avatar_temporarily()
    "For a moment, things between them got lively, but that liveliness felt a bit out of place, and soon fell quiet again."
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_169_1
    Chuheyu "Tell me……"
    $ hide_avatar_temporarily()
    "Finally, Heyu was still the one to speak up first——as if it was always her job to say the unpleasant things."
    $ set_avatar("chuheyu","beishang")
    voice CHY_169_2
    Chuheyu "What if Hebai turns out just like she used to be?"
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_126_1
    Yulin "……"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_126_2
    Yulin "Then we'll be just like before, too."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_169_3
    Chuheyu "Mm…… same as before."
    $ hide_avatar_temporarily()
    "As if they were declaring something, those words slowly drew me into a deep sleep."
    hide yulin minzui onlayer role with dissolve
    hide chuheyu weixiao onlayer role with dissolve

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0


    scene bg bingfang_huanghun onlayer background with dissolve
    window show
    $ quick_menu = True
    "When I woke up again…… it seemed like a lovely afternoon."
    "Sunlight wrapped Yulin in a golden sheen as she slept on my chest."
    "Heyu, meanwhile, leaned by the window, looking at the tablet in her hands, while Sister Wu peeled an apple."
    "Everything was calm and beautiful, so beautiful that I thought days like this would last forever."

    $ set_avatar("chuhebai","youyu")
    voice CHB_264
    Chuhebai "Yulin… Heyu…"
    $ hide_avatar_temporarily()
    show yulin huangzhang at stand_left onlayer role with dissolve
    show chuheyu yansu at stand_right onlayer role with dissolve
    "That made the two of them look at me in unison, their eyes full of joy, surprise, and confusion."
    show yulin ce_yansu at stand_left onlayer role with dissolve
    "The two exchanged a glance, then quickly looked away."
    pause 1.0
    show chuhebai weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_274
    Chuhebai "Don't panic, I'm fine. I still remember you—every single one of you."
    $ hide_avatar_temporarily()
    voice DR_006
    Liangren "Then the checkup——"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_275
    Chuhebai "That can wait. I need to say something…… No, I want to make an announcement as a shareholder of the company."
    play music bgm_jinzhang fadein 1.0
    $ hide_avatar_temporarily()
    "Seeing the two of them still looked like they had more to say, I changed my wording to something more formal."
    $ set_avatar("chuheyu","jingya")
    voice CHY_197
    Chuheyu "One thing?"
    $ hide_avatar_temporarily()
    "Chuheyu was still spacing out, while Sister Wu had already pulled out her notebook."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_276
    Chuhebai "In the next vote, I'll choose to support continuing 【Project Jingwei】."
    show yulin minzui onlayer role with dissolve
    show chuheyu ce_yansu onlayer role with dissolve
    pause 2.0
    $ hide_avatar_temporarily()
    "Chuheyu's face twitched, Yulin clenched her hands into fists, and Sister Wu silently closed her notebook again."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_138
    Diandengren "If you want something, you just go and get it. You really do have a spoiled young lady's temper, don't you?"
    $ hide_avatar_temporarily()
    "The Lamplighter used a tone I'd never heard from him before, saying things that, for some reason, made me feel quite nostalgic."
    $ set_avatar("yuxin","weixiao")
    voice DDR_139
    Diandengren "But I quite like that about you, actually."
    $ hide_avatar_temporarily()
    "Would they start arguing?——At least I was prepared for them to argue right in front of me."
    $ set_avatar("yuxin","weixiao")
    voice DDR_140
    Diandengren "No."
    $ hide_avatar_temporarily()
    "But the Lamplighter answered my question directly."
    $ set_avatar("yuxin","weixiao")
    voice DDR_141
    Diandengren "If it weren't such a big deal, they'd definitely argue—but this time, they won't."
    $ hide_avatar_temporarily()
    "Chuheyu gestured to Yulin, and after the two of them whispered for a while right in front of me, Chuheyu left the room first."
    "Before leaving, she glanced at me, as if she wanted to say something, but in the end she said nothing."
    hide chuheyu onlayer role with dissolve
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_187
    Yulin "Until the shareholders' meeting this week, to keep Chuhebai's health from taking another turn for the worse, let her continue recuperating here for now."
    $ hide_avatar_temporarily()
    "After saying that, Yulin also made to leave, but before she went, she met my gaze."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_188
    Yulin "It'll be fine."
    $ hide_avatar_temporarily()
    "She smiled."
    $ set_avatar("yulin","weixiao")
    voice YL_189
    Yulin "Just wait a little longer."
    hide yulin onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Click."
    "With that, she left the room with Sister Wu."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_278
    Chuhebai "…Did I come across as that lonely?"
    hide chuhebai onlayer role with dissolve
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_142
    Diandengren "Aren't you always the one most afraid of loneliness?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_279
    Chuhebai "What about the others? What about Yulin?"
    $ hide_avatar_temporarily()
    "She's clearly dying of loneliness."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_143
    Diandengren "Feeling lonely and being afraid of loneliness often aren't the same thing."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_280
    Chuhebai "Speak plainly."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_144
    Diandengren "She thought of you."
    $ set_avatar("chuhebai","youyu")
    voice CHB_281
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "But the person she thought of definitely isn't me."
    "After all, I only just met her."
    hide yuxin onlayer role with dissolve
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True
    $ set_avatar("chuhebai","weixiao")
    voice CHB_282
    Chuhebai "Nothing happened today either?"
    $ hide_avatar_temporarily()
    "When Sister Wu came in to deliver lunch, I asked her just that, and Sister Wu's attitude was the same as always."
    $ set_avatar("wujie","yansu")
    voice WJ_063
    Wujie "If there's anything you need to attend to, I can arrange a car for you—just let me know your plans."
    $ hide_avatar_temporarily()
    "But where could I go?"
    "So these conversations often fizzled out—though we both knew what the other was waiting for."
    "It wasn't until the fourth day that an invitation was served alongside the midday meal."
    show chuhebai jingya at stand_left onlayer role with dissolve
    "The opening ceremony for the Chu family's Feiniaopo Aquarium?"
    $ hide_avatar_temporarily()
    "Opening the title page, there was a brief introduction to the building: it was modeled after the Bailuzhou Feiniaopo Aquarium, which had collapsed in an earthquake."
    "The building's style, the configuration of its equipment inside, and the varieties of fish were all exactly the same as back then."
    show wujie weixiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_064
    Wujie "The two of them asked me to tell you that if the second young lady is free, they hope you'll attend."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_283
    Chuhebai "How many people will be going?"
    $ set_avatar("wujie","weixiao")
    voice WJ_065
    Wujie "Just you, the CEO, Director Yu, and me."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_145
    Diandengren "It's practically a reunion of old acquaintances."
    $ hide_avatar_temporarily()
    "Yeah."
    "I ran my fingers over the invitation in my hand."
    "It was the cheapest inkjet print, and you could even feel a rough, grainy texture when you touched it."
    "But—"
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg bingfang_huiyi onlayer background with dissolve
    show sd_04 at sd onlayer role with dissolve
    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_001
    XiaoChuheyu "Look! What's this?!"
    $ set_avatar("yulin","you_jingya")
    voice YL_kid_001
    XiaoYulin "An aquarium flyer?! No, last time you took Hebai to the arcade you had to write a 20,000-word self-criticism, and now you're at it again?"
    $ set_avatar("yulin","you_yansu")
    voice YL_kid_002
    XiaoYulin "We're out in the suburbs; a round trip into the city takes four hours, and the hospital does ward rounds every six hours—there's no time!"
    $ set_avatar("chuheyu","you_ce_weixiao")
    voice CHY_KID_002
    XiaoChuheyu "So look at the address! The address!"
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_003
    XiaoYulin "In... Feiniaopo?"
    $ set_avatar("chuheyu","you_ce_weixiao")
    voice CHY_KID_003
    XiaoChuheyu "This aquarium is right near our hospital—it's only half an hour there and back!"
    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_004
    XiaoChuheyu "It's not like the head nurse personally does rounds every time—if we time it right, we'll be fine!"
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_004
    XiaoYulin "But hospital regulations—"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_005
    XiaoChuheyu "Hebai's bored to death cooped up in the hospital every day, right?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_001
    XiaoChuhebai "I do want to go out, but if Yulin's still reluctant—"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_006
    XiaoChuheyu "So, Yulin, come with us!"
    hide sd_04 onlayer role with dissolve
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "For some reason, when I picked it up, all I could feel was nostalgia."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    jump shoushu

label shoushu:
    
    scene bg shuizuguanmenkou onlayer background with dissolve
    play music bgm_anjing fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "The next day was bright and sunny, and the aquarium sat in a secluded corner not far from the hospital."
    "Wujie walked with me into the ticket hall, then stopped where she was; farther off, the roof of a white ambulance reflected the sunlight."
    $ set_avatar("wujie","weixiao")
    voice WJ_066
    Wujie "From here on, you'll have to go alone, Second Young Lady—please take this."
    $ hide_avatar_temporarily()
    "Wujie placed a card into my hand, its surface already faded."
    "Bailuzhou... Municipal Aquarium, annual pass?"

    scene bg shuizuguanmenkou_huiyi onlayer background with dissolve
    show sd_05 at sd onlayer role with dissolve

    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_007
    XiaoChuheyu "Look what I got for you?! Ta-da!"
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_002
    XiaoChuhebai "An aquarium annual pass? Sis, you didn't have to splurge like this—I only get out of the hospital a few times a year."
    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_008
    XiaoChuheyu "That's all the more reason to treat every day we can get out like a holiday, don't you think?"
    voice CHY_KID_009
    XiaoChuheyu "Whenever you want to go out, just let me know and I'll sneak you out."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_003
    XiaoChuhebai "But Grandpa will worry if we sneak out like that."
    $ set_avatar("chuheyu","you_ce_weixiao")
    voice CHY_KID_010
    XiaoChuheyu "So he won't hear a thing—"

    hide sd_05 onlayer role with dissolve
    $ hide_avatar_temporarily()
    scene bg shuizuguanmenkou onlayer background with dissolve

    $ set_avatar("wujie","minzui")
    voice WJ_067
    Wujie "Second Miss?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_284
    Chuhebai "Sorry, I... I zoned out for a moment. Where did you leave off?"
    $ set_avatar("wujie","yansu")
    voice WJ_068
    Wujie "This is an old-fashioned turnstile. Would you like me to show you how to use the card, Second Miss?"
    $ hide_avatar_temporarily()
    scene bg shuizuguanmenkou_huiyi onlayer background with dissolve
    show sd_06 at sd onlayer role with dissolve

    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_011
    XiaoChuheyu "Look, you press the card here and swipe it like this—"
    play sound "audio/effect/ShuaKa.mp3"
    $ hide_avatar_temporarily()
    "Beep!"
    hide sd_06 onlayer role with dissolve
    scene bg shuizuguanmenkou onlayer background with dissolve

    $ set_avatar("chuhebai","weixiao")
    voice CHB_285
    Chuhebai "...It's fine. I remember."
    $ hide_avatar_temporarily()
    "After a moment's surprise, Sister Wu immediately understood what was going on. She gave a slightly wistful smile and stepped aside."
    "I walked toward the bluish entrance in front of me, passing exhibition halls plastered with all sorts of posters."
    "Bunny Land's Day Eight, Tomorrow's Tomorrow, Biohazard Leak."
    "Biohazard Leak 3."
    "……"
    scene bg shuizuguanmenkou_huiyi onlayer background with dissolve
    show sd_07 at sd onlayer role with dissolve

    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_012
    XiaoChuheyu "Awoo!!!?"
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_004
    XiaoChuhebai "Eek!!!"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_013
    XiaoChuheyu "Heh, did I scare you? You into zombie flicks?"
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_005
    XiaoChuhebai "No, I just... saw the trailer for it on a tablet at the hospital."
    voice CHB_kid_006
    XiaoChuhebai "Once a person turns into a zombie, they lose their reason, but still have the urge to eat."
    voice CHB_kid_007
    XiaoChuhebai "But since their digestive systems are already damaged, the more zombies eat, the hungrier they get—until they eat themselves to death."
    $ set_avatar("chuhebai","you_sikao")
    voice CHB_kid_008
    XiaoChuhebai "I don't know how to describe this desire that keeps sinking deeper."
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_014
    XiaoChuheyu "What's abnormal about that? Humans have that kind of desire too."
    $ set_avatar("chuhebai","you_sikao")
    voice CHB_kid_009
    XiaoChuhebai "Like what?"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_015
    XiaoChuheyu "Like right now—you're beside me, and I already want to eat you up."
    $ hide_avatar_temporarily()
    hide sd_07 onlayer role with dissolve
    scene bg shuizuguanmenkou onlayer background with dissolve
    show sd_08 at sd onlayer role with dissolve

    $ set_avatar("chuheyu","huaixiao")
    voice CHY_198
    Chuheyu "Awoo!"
    $ hide_avatar_temporarily()
    "A soft growl interrupted my thoughts. I turned around to see the CEO himself striking a thoroughly undignified pose, fangs bared and claws raised."
    $ set_avatar("chuheyu","huaixiao")
    voice CHY_199
    Chuheyu "Did I scare you?"
    $ set_avatar("chuhebai","nanbeng")
    Chuhebai "……"
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_200
    Chuheyu "Ah, no—come on, give me a reaction! I'm playing the domineering CEO here, and I put a lot of thought into this pose, okay?"
    voice CHY_201
    Chuheyu "Huh? Why did your eyes get even more scornful after I said that???"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_286
    Chuhebai "...I was just thinking that after all these years, your ways haven't changed one bit."
    hide sd_08 onlayer role with dissolve
    show chuheyu beishang at stand_middle onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Hearing that, Chuheyu was briefly taken aback."
    $ set_avatar("chuheyu","beishang")
    voice CHY_202
    Chuheyu "Sorry, I..."
    show chuheyu weixiao at middle_to_right onlayer role with dissolve
    $ hide_avatar_temporarily()
    "She took two steps back, then slowly lowered her hands and smoothed her bangs back into place."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_203
    Chuheyu "Was I just talking to Hebai?"
    $ hide_avatar_temporarily()
    "Her voice trembled slightly."
    "Hebai... Of course, I'm Chuhebai, but—"
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_287
    Chuhebai "I am Chuhebai."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_204
    Chuheyu "Sorry..."
    $ hide_avatar_temporarily()
    "It was the second time she'd apologized, and she smoothed her hair again."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_146
    Diandengren "The first apology was because she knew asking that would inevitably hurt the you of now, but she had to ask."
    $ set_avatar("yuxin","weixiao")
    voice DDR_147
    Diandengren "The second was because she knew full well that asking would get her no answer, and that she was compromising her own dignity by doing it."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_288
    Chuhebai "There's really no need for that—it's just that—"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_205
    Chuheyu "Just that?"
    $ hide_avatar_temporarily()
    "Before I spoke, I first apologized inwardly to my past self."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_289
    Chuhebai "From what little I remember, I—seem to be an incredible person?"
    $ hide_avatar_temporarily()
    "In the end, 'incredible' was the only word I could settle on, even though the word itself is rather harsh."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_206
    Chuheyu "...Haha!"
    $ hide_avatar_temporarily()
    "But Heyu showed no sign of that concern at all; instead, she laughed."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_207
    Chuheyu "Right, back then everyone said Miss Hebai was an incredible person."
    voice CHY_208
    Chuheyu "She always sensed strange... currents of emotion—or rather, desire—in strange places."
    voice CHY_209
    Chuheyu "In plainer terms—she always understands you."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_290
    Chuhebai "And I'm always so harsh."
    show chuheyu ce_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_210
    Chuheyu "All right—"
    $ hide_avatar_temporarily()
    "Heyu patted my shoulder."
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_211
    Chuheyu "As I see it, you two are essentially the same person."
    voice CHY_212
    Chuheyu "No need to rush. You're you—the you we all know."
    show chuheyu miyanxiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Heyu gestured toward the pale blue entrance ahead, motioning for me to go first."
    "I let out a soft sigh and walked ahead anyway."
    "And Heyu, like a knight, walked a step behind and to my side, hands behind her back."
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    scene bg shuizuguan onlayer background with dissolve
    play music bgm_chuheyu fadein 1.0
    $ hide_avatar_temporarily()
    "The first exhibition hall was unlit; a green glow drifted and tumbled in the water, again and again brushing the glass and then pulling away."
    "Like someone who can't find their way home."
    $ set_avatar("chuhebai","yansu")
    voice CHB_291
    Chuhebai "Heyu—"
    show chuheyu weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_213
    Chuheyu "Hmm?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_293
    Chuhebai "—You two suddenly asked me to come see this place. There's got to be a reason, right?"
    $ hide_avatar_temporarily()
    "After all, coming to the aquarium might've been the old Hebai's thing, but not mine."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_214
    Chuheyu "There is, actually."
    $ hide_avatar_temporarily()
    "And Heyu admitted it without hesitation."
    show chuheyu ce_miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_215
    Chuheyu "You said you want to continue 【Jingwei Project】."
    voice CHY_216
    Chuheyu "I talked it over with Yulin—long story short, Yulin's in favor, I'm against."
    voice CHY_217
    Chuheyu "So Yulin and I made a deal: neither of us gets a head start—each of us spends half an hour here with you."
    voice CHY_218
    Chuheyu "No matter which of us manages to convince you within that half hour, the result will be reflected in the final vote."
    $ set_avatar("chuhebai","sikao")
    voice CHB_294
    Chuhebai "Half an hour..."
    $ hide_avatar_temporarily()
    "I went to check my watch, but the moment I raised my wrist, Heyu covered it."
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_219
    Chuheyu "If you start watching the clock, this time won't mean a thing."
    voice CHY_220
    Chuheyu "We really steeled ourselves to bring you here, and you may never set foot in this place again."
    voice CHY_221
    Chuheyu "So I hope that, at least during this time, you won't have to bother with petty things like time, personal gain, and infighting."
    hide chuheyu onlayer role with dissolve
    scene CG04_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "As Heyu spoke, the glowing jellyfish—as if curious who Chuheyu was—pressed up to where she was."
    voice CHY_222
    Chuheyu "but about big things like you, me, and how long a lighthouse jellyfish can actually keep glowing—"
    "Mid-sentence, Heyu pointed at the curious glowing jellyfish."
    voice CHY_223
    Chuheyu "Ah, right. Pretty as it is, I wouldn't recommend touching it."
    "Heyu said it with a mysterious expression."
    voice CHY_224
    Chuheyu "Toxic."
    voice CHB_295
    Chuhebai "Like you?"
    voice CHY_225
    Chuheyu "Huh? Am I that toxic?"
    voice CHB_296
    Chuhebai "...I've told you, you're not cut out for romance novels. Too greasy."
    voice CHY_226
    Chuheyu "Is that how it is? I'm a domineering CEO, you know. They say that's what gives me that cute contrast."
    voice CHB_297
    Chuhebai "You've already lost the moment you start thinking that."
    voice CHY_227
    Chuheyu "Huh?"
    voice CHB_298
    Chuhebai "Nowadays the trend is stuff like 'cold weather, Wang's bankrupt' and 'chasing the wife to the crematorium' and whatnot."
    voice CHY_228
    Chuheyu "'Cold weather, Wang's bankrupt'?"
    voice CHB_299
    Chuhebai "It's... the weather's getting cold, so it's time to let the Wangs go under."
    voice CHY_229
    Chuheyu "Got it. The weather's cold, so it's time to let Caterilan—ah, this one's rather big. Can we talk about switching to a different one?"
    voice CHB_300
    Chuhebai "First of all, don't go bankrupting my workplace without asking! I'm quite content there, you know."
    voice CHB_301
    Chuhebai "Second, if you can't pull it off, don't say things like that. That's not contrast—that's breaking character, okay?"
    voice CHY_230
    Chuheyu "I think I get it."
    voice CHB_302
    Chuhebai "People who say that usually don't understand a thing, do they?"
    scene bg shuizuguan onlayer background with dissolve
    "I let out a quiet sigh, and by now the topic of conversation had already wandered a hundred thousand miles away."
    show chuhebai yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_303
    Chuhebai "Chuheyu, what did you just say you wanted to talk about? You, me, and the immortal jellyfish?"
    $ hide_avatar_temporarily()
    "At least, that's what I remember."
    show chuheyu ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_231
    Chuheyu "So Chuhebai wants to talk about me?"
    $ hide_avatar_temporarily()
    "Chuheyu's eyes lit up."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_304
    Chuhebai "Uh... never mind."
    $ hide_avatar_temporarily()
    "I had a feeling a whole bunch of off-the-wall nonsense was about to come out."
    show chuheyu huaixiao onlayer role with dissolve
    $ set_avatar("chuheyu","huaixiao")
    voice CHY_232
    Chuheyu "Then let's talk about Chuhebai?"
    $ hide_avatar_temporarily()
    "The light in those eyes grew even brighter."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_305
    Chuhebai "Stop!"
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_233
    Chuheyu "Then it's the question of how long the immortal jellyfish can live."
    $ hide_avatar_temporarily()
    "Chuheyu's tone was tinged with regret."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_306
    Chuhebai "So how long can it live?"
    $ hide_avatar_temporarily()
    "I quickly pinned the topic down."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_234
    Chuheyu "Forever."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_308
    Chuhebai "...Huh?"
    $ hide_avatar_temporarily()
    "The word was so short I thought I'd misheard it."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_235
    Chuheyu "I said, forever."
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    scene CG04_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Chuheyu said, pressing a hand to the glass, while on the other side was that jellyfish stubbornly refusing to leave."
    voice CHY_236
    Chuheyu "Generally, once jellyfish reach sexual maturity and reproduce, they wither and die."
    voice CHY_237
    Chuheyu "Of course, the immortal jellyfish has that mechanism as well, and can naturally choose to mate with its lover and die."
    voice CHY_238
    Chuheyu "However, when faced with immense survival pressure, when no matter what it can't survive or preserve itself—"
    scene CG04_02 onlayer background with dissolve
    "Chuheyu flicked a finger against the glass, and the jellyfish that had been pressed against it a moment ago darted away as if startled."
    voice CHY_239
    Chuheyu "At that point, the immortal jellyfish has another choice."
    voice CHY_240
    Chuheyu "Go back in time."
    voice CHB_309
    Chuhebai "Go back... in time?"
    $ grant_achievement_once("ACHIEVEMENT_4")
    "For some reason, that phrase gave me a peculiar feeling."
    voice CHB_310
    Chuhebai "How far back?"
    voice CHY_241
    Chuheyu "To the very beginning. Back to when it had just been born."
    scene CG04_03 onlayer background with dissolve
    "It was as if a wind had kicked up on the seafloor; countless white dots swept along with the current to the glass, and Heyu pointed them out again with her eyes."
    voice CHY_242
    Chuheyu "Like this."
    "They really were nothing but pure white, soft dots with no discernible shape. If she hadn't told me, I wouldn't have had a clue what they were."
    voice CHY_243
    Chuheyu "And then, once more, try to mature and grow in that environment, and return to its original form."
    voice CHY_244
    Chuheyu "Or—"
    scene bg shuizuguan onlayer background with dissolve
    $ hide_avatar_temporarily()
    "At that, Heyu looked at me."
    show chuheyu miyanxiao at stand_middle onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_245
    Chuheyu "—become something completely different from the original."
    $ set_avatar("chuhebai","youyu")
    Chuhebai "……"
    voice CHB_311
    Chuhebai "What about its original friends and family? Would it be okay even if it became a completely different jellyfish?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_246
    Chuheyu "At first they must have been sad, but—how should I put it?"
    voice CHY_247
    Chuheyu "If she had to become like this in order to survive, that proves she must have run into some real hardship, right?"
    voice CHY_248
    Chuheyu "Besides, back then the ones who couldn't do anything to help her at all were actually her friends."
    voice CHY_249
    Chuheyu "If we'd done better back then, if we'd made fewer mistakes, if we'd chosen differently—"
    $ hide_avatar_temporarily()
    "At that, Heyu fell silent for a moment, but in the end she shook her head."
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_250
    Chuheyu "—but all the right and wrong choices made us who we are now."
    $ set_avatar("chuhebai","youyu")
    voice CHB_312
    Chuhebai "Are you saying it's okay to just go on living like this, with the identities and personalities we have now?"
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_251
    Chuheyu "It's not a matter of okay or not. You never needed anyone else's permission to make a decision."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_252
    Chuheyu "You made that choice many years ago, and you've been living this way ever since, right?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_313
    Chuhebai "You've got a point..."
    $ hide_avatar_temporarily()
    "When I want to forget, I forget regardless of what anyone around me thinks; when I want to remember, I start putting everyone around me through the wringer again."
    "In a sense—I really am quite a handful."
    show chuheyu ce_miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_253
    Chuheyu "But there's one thing I actually find quite regrettable, too."
    $ set_avatar("chuhebai","jingya")
    voice CHB_314
    Chuhebai "Like what?"
    $ hide_avatar_temporarily()
    "I really do want to make up for something, but I've never been able to."
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_254
    Chuheyu "If only every split came with a backup."
    $ set_avatar("chuhebai","jingya")
    voice CHB_315
    Chuhebai "Huh?"
    $ hide_avatar_temporarily()
    "What is she... saying?"
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_255
    Chuheyu "Think about it—if there were a sickly version of Hebai to have heart-to-heart chats with me, a gentle version of Hebai to give me massages."
    voice CHY_256
    Chuheyu "A sultry version of Hebai to talk romance with me, an artsy version of Hebai playing the piano nearby."
    voice CHY_257
    Chuheyu "And finally, a sharp-tongued version of Hebai right beside me, lovingly whipping me into shape—"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_316
    Chuhebai "Don't you think you should get your head or ears checked and listen to what the hell you're saying?"
    voice CHB_317
    Chuhebai "You... you lousy old sis!"
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_258
    Chuheyu "Right, right, right! That's exactly it!"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_318
    Chuhebai "What is that even supposed to mean...?"
    hide chuheyu onlayer role with dissolve
    play music bgm_youxian fadein 1.0
    $ hide_avatar_temporarily()
    "Before I knew it, Heyu and I had wandered to the passage leading into the next exhibition hall."
    show yulin ce_minzui at stand_left onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    Yulin "……"
    $ hide_avatar_temporarily()
    "Yulin was still wearing those old shoes of hers, her hands clasped in front one moment and tucked behind her the next."
    $ set_avatar("yulin","ce_minzui")
    voice YL_190
    Yulin "Hebai..."
    $ hide_avatar_temporarily()
    "When she saw me, she reached out toward me, but in the end pulled her hand back."
    show chuheyu huaixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","huaixiao")
    voice CHY_259
    Chuheyu "Pfft!"
    $ hide_avatar_temporarily()
    "Heyu had clearly seen the whole thing and even laughed out loud at it."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_260
    Chuheyu "All right! I'll walk this stretch with you. Yulin will take over from here."
    $ hide_avatar_temporarily()
    "Heyu stopped in her tracks and gestured for me to go ahead."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_261
    Chuheyu "No matter what, I'll cast my vote against the 【Jingwei Plan】—but it all comes down to you."
    hide chuheyu onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Is that so?"
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_148
    Diandengren "Think about it—if the two of them both vote the same way, for or against, then even with thirty percent of the vote you can't change anything, right?"
    $ hide_avatar_temporarily()
    "Actually, there was no need to go to such lengths... having someone protect me at a moment like this makes me all jittery."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_149
    Diandengren "Oh, come on! When someone's being nice, just don't overthink it."
    $ set_avatar("yuxin","weixiao")
    voice DDR_150
    Diandengren "Yulin's still waiting for you!"
    $ hide_avatar_temporarily()
    "With that, an invisible force pushed me forward, and I staggered."
    show yulin huangzhang at left_to_middle onlayer role with dissolve
    $ set_avatar("yulin","huangzhang")
    voice YL_191
    Yulin "Are you all right?!"
    play music bgm_yulin fadein 1.0
    $ hide_avatar_temporarily()
    "A reassuring force caught and steadied me just before I hit the ground; when I looked up, Yulin's face was written all over with worry."
    $ set_avatar("yulin","huangzhang")
    voice YL_192
    Yulin "Are you all right? Does anything hurt? Should we head back?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_319
    Chuhebai "No, no, I'm fine. I just—zoned out a bit."
    $ hide_avatar_temporarily()
    "I looked down at my arm. Yulin was pressed right up against me."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_193
    Yulin "Sorry."
    $ hide_avatar_temporarily()
    "Yulin quickly let go, then fussed with her clothes to hide her embarrassment."
    $ set_avatar("yulin","ce_minzui")
    voice YL_194
    Yulin "I didn't... mean it that way."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_320
    Chuhebai "I know, I know."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_195
    Yulin "Mm..."
    $ hide_avatar_temporarily()
    "Then she started fiddling with her clothes again, as if hesitating over something."
    "I'd already thought Yulin was a bit stiff socially, but this vibe... Are you the innocent little flower from a domineering CEO novel?"
    "Think of something to talk about, Chuhebai, think. You can handle Heyu, so why be scared of someone with a personality like Yulin's?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_321
    Chuhebai "Um—"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_196
    Yulin "Fish."
    $ hide_avatar_temporarily()
    "We both spoke at once, and both of us froze for a good while because of it."
    "I motioned for her to go first."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_197
    Yulin "It's just..."
    $ hide_avatar_temporarily()
    "Yulin took a deep breath, and only then did she slowly find the rhythm of her breathing."
    $ set_avatar("yulin","weixiao")
    voice YL_198
    Yulin "Heyu and I agreed that each of us gets thirty minutes to take the other to see our favorite fish."
    voice YL_199
    Yulin "I didn't even know what I liked myself—which fish was special, which was beautiful."
    voice YL_200
    Yulin "So I researched for a long, long time... and what I found in the end was this."
    hide yulin onlayer role with dissolve
    scene CG05_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Yulin pointed to the display window behind her. Even if I couldn't name the fish tumbling in the deep blue, I knew what it was."
    voice CHB_322
    Chuhebai "An ocean sunfish?"
    voice YL_201
    Yulin "Mm. It's also called a moonfish."
    play sound "audio/effect/zhuozi.mp3"
    "Thud!"
    "Right in the middle of our chat, an ocean sunfish bumped into the exhibit case with a muffled thud."
    voice YL_202
    Yulin "Sorry, it's... not very good at swimming."
    voice CHB_323
    Chuhebai "A fish that isn't very good at swimming?"
    "That sounds a little absurd."
    voice YL_203
    Yulin "Mm."
    "Yulin nodded. Worried I wasn't interested, she started speaking faster."
    voice YL_204
    Yulin "But don't be fooled by that—they've survived to this day."
    voice YL_205
    Yulin "An ocean sunfish is only 10 grams when it's young, but as it grows it gradually becomes the three-ton creature it is now."
    voice YL_206
    Yulin "It takes nearly twenty years to get to that point."
    voice YL_207
    Yulin "A fish that isn't even good at swimming lives in the ocean for twenty years, colliding and getting injured over and over."
    voice YL_208
    Yulin "Any accident could have taken its life, but it still grew. Isn't that a miracle?"
    $ grant_achievement_once("ACHIEVEMENT_5")
    voice CHB_324
    Chuhebai "It's a miracle."
    play sound "audio/effect/zhuozi.mp3"
    "Thud!"
    "As my words died away, the ocean sunfish hit the glass again."
    "That ugly-cute face pressed right up against my eyes."
    voice CHB_325
    Chuhebai "If only it were a little better-looking."
    voice YL_209
    Yulin "If that's the case, then it might take a miracle."
    voice YL_210
    Yulin "Luckily, our lives as they are now are actually built from one small miracle after another."
    voice YL_211
    Yulin "Like the fact that I met you, like the fact that you're safe and sound, like the fact that you're here looking at ocean sunfish with me."
    "With that, Yulin stepped up to the glass and reached out a hand, as if to chat with the ocean sunfish."
    voice YL_212
    Yulin "Well? Have you been eating and sleeping properly? Do you get any exercise when you're free?"
    voice YL_213
    Yulin "Regular meals and a balanced routine are how you grow into a heartthrob."
    voice CHB_326
    Chuhebai "Yeah."
    "I might as well follow Yulin's lead and crack a joke—nothing major, but not exactly minor either."
    voice CHB_327
    Chuhebai "Don't copy the big sister beside me—stays up late every night, and she's in her twenties but looks like she's in her thirties."
    voice YL_214
    Yulin "It's fine for a doctor to look older... Ah, but if it bothers you, Hebai—"
    voice CHB_328
    Chuhebai "No, no, I was just kidding."
    scene CG05_03 onlayer background with dissolve
    "But the ocean sunfish didn't care about that. Once it had confirmed that the two people in front of it really weren't food, it swam away in a huff."
    voice YL_215
    Yulin "Ah..."
    "But Yulin immediately looked genuinely let down."
    voice YL_216
    Yulin "You really do think I look older than I am...?"
    voice CHB_329
    Chuhebai "No, no, it's just that it couldn't find anything to eat."
    voice CHB_330
    Chuhebai "Once it's eaten and drunk its fill, it'll go find a spot to bask—the kind where it floats with its belly exposed above the water."
    "At least the ocean sunfish in the videos I've watched were like that—completely carefree, utterly heedless of danger."
    voice YL_217
    Yulin "Like that..."
    "Yulin nodded."
    voice YL_218
    Yulin "As long as you're eating and sleeping properly, that's enough."
    "She really does care about this, huh. She was asking me about it the first time we met."
    "It's just that the topic was so everyday that I was momentarily at a loss for how to answer."
    voice YL_219
    Yulin "Hebai, I still think you should go."
    voice CHB_331
    Chuhebai "Go?"
    "Go where?"
    voice YL_220
    Yulin "Miracles may not come about because of effort, but if you don't try, there's nothing at all."
    "She didn't answer my question; she just kept going along her own line of thought."
    voice YL_221
    Yulin "I don't know if I'm being selfish here, but... I want you to go."
    "At that, we both fell silent."
    "The sunfish surfaced, casting a round shadow on the floor."
    "Yulin happened to be standing right in the center of the shadow."
    voice DDR_151
    Diandengren "She's being selfish."
    "Then, stifled sobs rang out in the empty exhibition hall."
    scene CG05_02 onlayer background with dissolve
    voice YL_222
    Yulin "I'm sorry..."
    "I came up behind her."
    voice YL_223
    Yulin "I've already had so many miracles. I shouldn't be so greedy, but I... I miss her so much... I'm sorry."
    "I wrapped my arms around her and rested my head on her shoulder."
    voice YL_224
    Yulin "I..."
    voice CHB_332
    Chuhebai "It's okay."
    "I stopped Yulin before she could say any more."
    voice CHB_333
    Chuhebai "I understand..."
    voice CHB_334
    Chuhebai "I know I'm not her... but I also know you must have had it rough all these years."
    voice YL_225
    Yulin "Hebai..."
    scene bg bingfang_huiyi onlayer background with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_010
    XiaoChuhebai "You've tried so hard, Yulin. So hard."
    voice CHB_kid_011
    XiaoChuhebai "You can rest. At least with me, you're allowed to."
    scene CG05_02 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice CHB_334_1
    Chuhebai "You've tried so hard, Yulin. So hard."
    voice CHB_334_2
    Chuhebai "You can rest. At least with me, you can."
    scene bg bingfang_huiyi onlayer background with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_012
    XiaoChuhebai "No matter how busy you are, don't forget to eat well and go to bed on time."
    $ set_avatar("yulin","you_beishang")
    voice YL_kid_005
    XiaoYulin "But if I don't try—"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_013
    XiaoChuhebai "Miracles will come. They definitely will."
    voice CHB_kid_014
    XiaoChuhebai "Maybe it's already found its way to you, and you just don't know it yet."
    scene CG05_02 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice CHB_335
    Chuhebai "Yulin."
    "She didn't wipe away her tears, letting them soak my shoulder."
    voice CHB_336
    Chuhebai "Have you really been eating well and going to bed on time lately?"
    voice YL_226
    Yulin "I'm sorry... I'm sorry..."
    "She couldn't get a full sentence out anymore, only apologies over and over."
    voice YL_227
    Yulin "This is... a miracle... but... I'm sorry..."
    voice CHB_337
    Chuhebai "It's okay. It's okay now..."
    "All I could do was smooth Yulin's hair with my hand over and over, hoping it would make up for something."
    "Even though I never knew what that time really meant to her—to them."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg yidongzhihuizhongxin onlayer background with dissolve
    play music bgm_youyu fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "By the time I left the aquarium and got into the car, it was already noon."
    show wujie weixiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_069
    Wujie "Second Miss."
    $ hide_avatar_temporarily()
    "Seeing me get into the car, Wujie finally looked relieved."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_152
    Diandengren "Looks like Heyu, Yulin, and Wujie were all prepared for you to have to go back by ambulance."
    $ hide_avatar_temporarily()
    "Seems that way..."
    $ set_avatar("wujie","weixiao")
    voice WJ_070
    Wujie "Are we going straight back to the hospital? Or...?"
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_338
    Chuhebai "Mm. Back to the hospital."
    $ hide_avatar_temporarily()
    "This aquarium was clearly meant for me—"
    "I only walked around once, and recovered so many memories that should have been mine."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_339
    Chuhebai "When did they start building this aquarium?"
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_071
    Wujie "They started building it five years ago, and it was only just completed this year."
    voice WJ_072
    Wujie "Back when they bought the land and built the aquarium, people on both sides thought it was extravagant and wasteful, and objected."
    voice WJ_073
    Wujie "But in the end, the CEO overruled all the objections—Director Yu helped quite a bit back then, too."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_340
    Chuhebai "I see..."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_153
    Diandengren "So that place is actually more of a tombstone than an aquarium?"
    $ hide_avatar_temporarily()
    "The Lamplighter's voice was a little flippant."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_154
    Diandengren "After all these years, Yulin... still can't hide these little feelings of hers."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_341
    Chuhebai "She's just heartbroken. Don't be too hard on her."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_155
    Diandengren "I'm not being harsh. I'm just... sad."
    $ hide_avatar_temporarily()
    "Sad like Yulin?"
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_074
    Wujie "Second Miss, did you enjoy the aquarium outing?"
    $ hide_avatar_temporarily()
    "Probably because I looked so interested, Wujie struck up a conversation with me."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_342
    Chuhebai "It was okay... I've never been to a place like this before."
    voice CHB_343
    Chuhebai "Like jellyfish that keep resurrecting and sunfish that bring miracles, that sort of thing."
    show wujie jingya onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_075
    Wujie "Jellyfish that keep resurrecting?"
    $ hide_avatar_temporarily()
    "Wujie scratched her head, not understanding what I meant."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_076
    Wujie "Then between those two, which would you prefer, Second Miss?"
    $ hide_avatar_temporarily()
    "Honestly, I like them both."
    "But I can't have both."
    "I must choose—"
    "Like a jellyfish, leave the past behind and start over;"
    "or like an ocean sunfish, hurl myself at fate again and again, waiting for a miracle."

    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    stop music fadeout 1.0
    stop sound
    scene bg qingtian onlayer background with dissolve
menu:
    "选择重生":
        jump xuanzechongsheng
    "选择奇迹":
        jump xuanzeqiji

label xuanzechongsheng:

    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg jichang onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "Not long after, I decided to set out for home anyway."
    "Calling it a journey home might be a little odd, since Catriland was never my home."
    "But just as they said, maybe staying away from everything that might break me was for the best. And so, leaving was my only choice."
    show yulin weixiao at stand_left onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_228
    Yulin "All packed? You didn't leave anything behind, did you?"
    $ hide_avatar_temporarily()
    "At the airport, perhaps out of some deliberate avoidance, only Yulin came to see me off."
    $ set_avatar("yulin","weixiao")
    voice YL_229
    Yulin "And keep an eye on your ticket and passport... Oh, right, the local specialties I had you take along have already been checked in."
    show wujie yansu at stand_right onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_077
    Wujie "Director Yu, don't worry. I'll have someone handle all of it. Second Miss only needs to board."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_230
    Yulin "Ah, right. Yes, that's right..."
    $ hide_avatar_temporarily()
    "Yulin rubbed her head."
    "She desperately searched for a topic to keep the conversation going, but all she could grasp were trivial little things."
    show yulin huangzhang onlayer role with dissolve
    $ set_avatar("yulin","huangzhang")
    voice YL_231
    Yulin "Oh, right, the medicine. You need to bring those—"
    $ hide_avatar_temporarily()
    "She suddenly stopped."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_232
    Yulin "Ah, right, right. You don't need them anymore..."
    $ hide_avatar_temporarily()
    "She looked relieved, and yet as if she'd suddenly lost something."
    show chuhebai weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_344
    Chuhebai "Come on, don't worry so much. I'll send you a postcard when I arrive in Catriland."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_233
    Yulin "All right, all right."
    $ hide_avatar_temporarily()
    "Yulin was still nodding when someone with a feather emblem on their chest came over to Wujie and whispered something to her."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_078
    Wujie "Second Miss, the plane will be taking off soon."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_345
    Chuhebai "All right, then... see you later?"
    $ hide_avatar_temporarily()
    "I said it as though I were just taking a break from work to grab some fries from the snack bar downstairs."
    $ set_avatar("yulin","weixiao")
    voice WJ_079
    Yulin "Mm..."
    $ hide_avatar_temporarily()
    "Yulin nodded and reached out as if for a handshake, but in the end she only raised her hand and waved twice."
    show yulin ce_weixiao onlayer role with dissolve
    $ set_avatar("yulin","ce_weixiao")
    voice YL_234
    Yulin "...See you later."
    $ set_avatar("wujie","weixiao")
    voice WJ_080
    Wujie "Second Miss, this way, please."
    hide yulin onlayer role with dissolve
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    "I followed Wujie through the long corridor, and just as we neared the boarding gate, I suddenly heard a voice."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_015
    XiaoChuhebai "Smooth sailing!"
    $ hide_avatar_temporarily()
    "Turning around, I saw that the empty corridor held only Wujie and me, while the Lamplighter stood at the corridor window, as if watching something."
    $ set_avatar("yuxin","weixiao")
    voice DDR_156
    Diandengren "The bird's about to fly, and she wishes you smooth sailing."
    $ hide_avatar_temporarily()
    "Outside the window, the plane was gilded with a film of gold, like an elegant egret, about to fly toward the setting sun."

    #END1
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene fenzhi onlayer background with dissolve
    $ renpy.pause(134,hard  = True)
    scene black onlayer background
    pause 2.0

    scene fj 17 onlayer background with dissolve

    $ quick_menu = True
    window show
    

    $ hide_avatar_temporarily()
    "Among the many subprojects of 【Ark Project】, 【Red Sea Technology】 is regarded as an indispensable part."
    "As part of the 【Isaac Road】 proposal, 【Red Sea Technology】 aimed to build several fully sealed, self-sustaining shelters on Earth to weather the Great Collapse, then remake the planet once tectonic activity returned to normal."
    "But after the Great Earthquake of Old Rome and a string of subsequent disasters such as volcanic collapses,"
    "Catrilan researchers discovered rock fragments from the Gutenberg discontinuity, and deduced from them that the shelters could not withstand the Great Collapse,"
    "the proposal was rejected, and research into 【Red Sea Technology】 shifted toward self-sustaining applications for deep-space crewed probes,"
    "【Red Sea Technology】 became the design basis for the final Ark habitat module."
    "The Red Sea Research Lab was led by the three luminaries of the Chu family, and Director Chuhebai in particular optimized the development of 【Red Sea Technology】 during the Great Collapse, when supplies were extremely scarce."
    "But after completing the technology development, on the way back from the test site he was attacked by extremists and shot twice,"
    "On his deathbed, he left a dying message no one could ever know—'So that's how it is.' He also left a will entrusting his remains to Director Yulin, who would later head the Jingwei Research Institute, for safekeeping."
    "According to Director Yulin, the last time they met, Chuhebai said only the three words ‘See you later.’"
    $ grant_achievement_once("ACHIEVEMENT_6")
    "—《Apostle Decoded——Those Untold Stories》　Kepler Culture & Entertainment Publishing House"
    stop sound
    stop music
    window hide
    $ quick_menu = False    

    $ mark_ending("ending_a")


    scene bg jiejuyi onlayer background with dissolve
    pause 5.0
    scene bg black onlayer background with dissolve
    pause 3.0



    return

label xuanzeqiji:

    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg yidongzhihuizhongxin onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "A month after I made up my mind, I got into a car heading back to my hometown, and Heyu insisted on accompanying me part of the way."
    "Chuheyu swirled her glass, the amber whiskey refracting the sunlight streaming in through the window."
    show chuheyu kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_262
    Chuheyu "When I took the shares from the old man—and I imagine Yulin did the same—he signed an agreement with me."
    voice CHY_263
    Chuheyu "And the terms of that agreement were that, for as long as we held our shares, we could never set foot in the old home again."
    show chuhebai jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_346
    Chuhebai "This way of doing things is a far cry from the genial old man in my memory."
    show chuheyu ce_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_264
    Chuheyu "You mean it was excessive? I felt the same way back then."
    voice CHY_266
    Chuheyu "But now I understand. It was probably just misplaced anger—at his own helplessness, and at us for not handling it properly."
    voice CHY_267
    Chuheyu "He didn't want us to keep dwelling on the past; he thought we should look forward. It's just that—"
    show chuheyu kuxiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "At that, Heyu gave a wry smile and took a small sip from her glass."
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_268
    Chuheyu "—None of us did. Me, Yulin, and you."
    $ hide_avatar_temporarily()
    "She seemed to blame herself for it, and downed the drink in one go."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_347
    Chuhebai "So what was in the old home that drove him to such lengths?"
    show chuheyu sikao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Heyu didn't answer; she just took a bottle from the bar and filled her glass again, as if lost in thought."
    $ set_avatar("chuhebai","sikao")
    voice CHB_348
    Chuhebai "For example—"
    $ hide_avatar_temporarily()
    "I decided to try naming one or two."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_349
    Chuhebai "【Jingwei Project】?"
    show chuheyu ce_miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_269
    Chuheyu "Pfft!"
    $ hide_avatar_temporarily()
    "Heyu let out a laugh, not even trying to hide it, but the moment she realized how improper that was, she gave a small shake of her head."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_270
    Chuheyu "Sorry, sorry, let me think how to explain... The 【Jingwei Project】 is important, but right now it's nothing."
    $ hide_avatar_temporarily()
    "The amber liquid in her glass swayed gently in time with her head."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_271
    Chuheyu "Especially compared to you, Hebai, it's nothing."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_350
    Chuhebai "Me?"
    $ hide_avatar_temporarily()
    "I was taken aback."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_351
    Chuhebai "Heyu, are you drunk? Maybe you should rest a while."
    show chuheyu ce_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_272
    Chuheyu "Maybe. But you need to understand what you're facing."
    voice CHY_273
    Chuheyu "What you're facing isn't just some data from the 【Jingwei Project】—if anything, if it were only data, that would be fine."
    voice CHY_274
    Chuheyu "You're going to the place you used to live, sleep in the bed you used to sleep in, smell the flowers you used to smell."
    $ hide_avatar_temporarily()
    "At that, Heyu paused, and only after two sips of wine did she continue."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_276
    Chuheyu "Every single detail that time has faded and blurred will come into focus again—and the scars will be torn open too."
    voice CHY_277
    Chuheyu "And after that... like I said, who knows which Chuhebai will come back?"
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_352
    Chuhebai "Didn't you all build an aquarium and ask me to come?"
    show chuheyu ce_beishang onlayer role with dissolve
    $ set_avatar("chuheyu","ce_beishang")
    voice CHY_278
    Chuheyu "Because I don't know about the other memories. At least this part is definitely a happy one—the part I dare show you."
    voice CHY_279
    Chuheyu "But what if the others aren't so happy?"
    show chuheyu yansu onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Heyu's gaze trembled, and whether or not it was the alcohol, her eyes were a little damp."
    $ set_avatar("chuheyu","yansu")
    voice CHY_280
    Chuheyu "We finally managed to sit here like friends, chatting and talking—isn't this nice?"
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_353
    Chuhebai "Heyu..."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_157
    Diandengren "Is she terrified you'll lose your memory again, or afraid you might remember something?"
    $ hide_avatar_temporarily()
    "……"
    "I thought for a moment, took a glass from the counter, and filled it with water."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_354
    Chuhebai "...Though I don't know what I'll see, that's exactly why I came."
    voice CHB_355
    Chuhebai "Whatever I see, I might be shocked, might be sad, might feel all kinds of things—"
    voice CHB_356
    Chuhebai "—but I won't hate you. I won't hate any of you."
    $ hide_avatar_temporarily()
    "I held the glass out to Heyu, and she hesitated."
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_281
    Chuheyu "...You don't remember those things, but you should know the effect they've had on you now."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_357
    Chuhebai "I know the effect they've had on me now, but I know you—and Yulin—even better."
    voice CHB_358
    Chuhebai "I know what you'll do and what you won't, and I know you must have gone through a lot over the years—and punished yourselves plenty, too."
    voice CHB_359
    Chuhebai "In that case, do you think the Hebai you knew would still hold anything against you?"
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_282
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "The car came to a stop. Just ahead lay the boundary of our old home."
    play sound "audio/effect/qiaomen.ogg"
    "Tap, tap!"
    "Sister Wu came up and tapped on the window, then stood off to the side to wait for us."
    "And I raised my glass to Heyu once more."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_360
    Chuhebai "...Then, goodbye?"
    show chuheyu ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_283
    Chuheyu "……"
    play sound "audio/effect/pengbei.mp3"
    $ hide_avatar_temporarily()
    "Ding!"
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_284
    Chuheyu "Goodbye. Say hello to Hebai for me."

    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    $ hide_avatar_temporarily()
    #OP
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    play music bgm_op fadein 1.0
    scene op2 onlayer background with dissolve
    $ renpy.pause(205,hard  = True)
    scene black onlayer background
    pause 2.0

    scene bg haibian onlayer background with dissolve
    play music bgm_anjing fadein 1.0

    $ quick_menu = True
    window show

    $ hide_avatar_temporarily()
    "The way home was shorter than I'd imagined—first trees upon trees, then mountains upon mountains, and finally the sea."
    $ grant_achievement_once("ACHIEVEMENT_7")
    "A boundless, golden sea, as though it drew everything into itself."
    scene bg haibian_huiyi onlayer background with dissolve
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_158
    XiaoDiandengren "Is this Hebai's first time leaving this place?"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_016
    XiaoChuhebai "...Mm."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_159
    XiaoDiandengren "Aw, don't be so tense! I know what it's like to run away from home for the first time—"
    hide yuxin onlayer role with dissolve
    scene bg haibian onlayer background with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_361
    Chuhebai "！！"
    $ hide_avatar_temporarily()
    "Snapped out of the daydream, I looked up again, and the lamp-lighter was standing there alone, gazing at that sea."
    "Compared to her usual, endlessly teasing self, she was now so quiet it frightened me."
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_160
    Diandengren "...Did you see something?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_362
    Chuhebai "I saw you..."
    $ hide_avatar_temporarily()
    "I suddenly realized something."
    $ set_avatar("chuhebai","sikao")
    voice CHB_363
    Chuhebai "No! I shouldn't have known you—back then, I... why?"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_161
    Diandengren "Mm. It starts with this sea."
    $ hide_avatar_temporarily()
    "Faced with my question, the lamp-lighter only gave a small nod—an answer that hardly counted as one."
    hide yuxin onlayer role with dissolve
    scene bg fangmen_huiyi onlayer background with dissolve
    Chulaoyezi "Do you have any idea how many people worried about you when you went missing—how many were punished because of you?!"
    Chulaoyezi "Never mind the others for now—if anything happened to you, did you ever think about what would become of Xiao Wu?"
    Chulaoyezi "You... Honestly, Xiao Wu, you tell her."
    show wujie kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_081
    Wujie "Second Miss... It's all right, Second Miss. As long as you're back safe, that's all that matters."
    show chuhebai you_yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_017
    XiaoChuhebai "I... I just wanted to go out and look around..."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_082
    Wujie "I understand, I understand. Next time, just let me know before you go out."
    voice WJ_083
    Wujie "So... Second Miss, did anything good happen while you were out?"
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_018
    XiaoChuhebai "I... made a new friend."
    $ set_avatar("wujie","weixiao")
    voice WJ_084
    Wujie "Mm-hmm. What's your new friend like? What did you two play?"
    hide chuhebai onlayer role with dissolve
    scene bg fangmen onlayer background with dissolve
    show wujie jingya onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_085
    Wujie "Second Miss?"
    show chuhebai sikao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    Chuhebai "……"
    show wujie huangzhang onlayer role with dissolve
    $ set_avatar("wujie","huangzhang")
    voice WJ_086
    Wujie "Second Miss!"
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_364
    Chuhebai "Ah, sorry... I just suddenly noticed you."
    $ hide_avatar_temporarily()
    "The Wujie in my memories and the Wujie before me overlapped in my vision—the same place, the same door."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_365
    Chuhebai "You seem just like you were back then."
    $ hide_avatar_temporarily()
    "She was still the same."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_087
    Wujie "Is that so? I hope I haven't gotten so old that you find me annoying."
    $ hide_avatar_temporarily()
    "Wujie smiled and crouched down in front of me, just as she had back then."
    $ set_avatar("wujie","weixiao")
    voice WJ_088
    Wujie "Actually, Director Yu warned me this might happen before we set off."
    voice WJ_089
    Wujie "After you returned here, constantly running into familiar people and things can make the past and present blur together."
    voice WJ_090
    Wujie "It's nothing to worry about."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_094
    Wujie "Director Yu said facing things is good, but avoiding them isn't necessarily a bad thing either."
    $ hide_avatar_temporarily()
    "With that, Wujie stood up."
    $ set_avatar("wujie","yansu")
    voice WJ_095
    Wujie "Even though I was briefed before we came, I'd better still go check with the general affairs office again."
    voice WJ_096
    Wujie "If there's anywhere you'd like to go, just tell me in advance and I'll let them know."
    $ hide_avatar_temporarily()
    "At that, Wujie gave a wry smile."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_097
    Wujie "You used to be frail and sickly, so the general affairs office insisted we report in first."
    voice WJ_098
    Wujie "Best not to give them any trouble, if we can help it."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_367
    Chuhebai "I see..."
    $ hide_avatar_temporarily()
    "Looks like I've always been the one causing people trouble."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_368
    Chuhebai "But even so, I don't know where to start investigating. Do you have any ideas about it, Wujie?"
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_099
    Wujie "On that front, Director Yu and the president both put together the relevant materials. I'll place them on your desk tomorrow."
    voice WJ_100
    Wujie "I think they should be helpful to you."
    $ hide_avatar_temporarily()
    "Why am I not even a little surprised..."
    "They were being as careful with me as if I were a child going away from home alone for the first time—even though this time, I was coming home."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_101
    Wujie "After all, your itinerary is a top priority for everyone."
    $ hide_avatar_temporarily()
    "As she spoke, Wujie placed a key in my hand."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_103
    Wujie "For today, just rest. Of course, if you need anything, you can always come downstairs and call me."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_369
    Chuhebai "Mm, thanks. You get some rest too, Wujie."
    $ hide_avatar_temporarily()
    "Wujie nodded, stood up, went over to the car, opened the trunk, and began checking the luggage."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    "Two steps farther up stood the mansion's heavy front door, a faint beam of dusty light seeping through the gap."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_162
    Diandengren "Are you ready?"
    $ hide_avatar_temporarily()
    "The Lamplighter stood leaning against the wall."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_163
    Diandengren "I ask anyway, but I don't think you'd turn back."
    play sound "audio/effect/kaisuo.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    "I slid the key into the lock and turned it."
    "Then, memories came pouring in with the dust—"
    scene bg keting_huiyi onlayer background with dissolve
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_164
    XiaoDiandengren "I came to play with you! Hebai!!"
    hide yuxin onlayer role with dissolve
    scene bg keting onlayer background with dissolve
    $ hide_avatar_temporarily()
    "……"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_370
    Chuhebai "So back when you came to see me, you had to say silly things like that?"
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_165
    Diandengren "Everyone's awkward the first time and comfortable the second, right?"
    $ hide_avatar_temporarily()
    "That really doesn't sound like something someone who's lived in my heart from the very beginning would say."
    $ set_avatar("yuxin","weixiao")
    voice DDR_166
    Diandengren "By the way, coming back to a place you haven't seen in years, doesn't anything come back to you?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_371
    Chuhebai "...No."
    $ set_avatar("chuhebai","youyu")
    voice CHB_372
    Chuhebai "Whatever it is, it still carries the scent of memory."
    $ hide_avatar_temporarily()
    "The badminton birdies and rackets in the corner were what Wujie and I played with back when I had no friends as a kid,"
    "But she was so good that playing with her was no fun at all."
    "A cute little cloth bear doll sat on the desk. Honestly, I wasn't interested in dolls, but it was useful for watching over me while I slept at night."
    $ set_avatar("chuhebai","sikao")
    voice CHB_373
    Chuhebai "But there's one more strange thing."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_167
    Diandengren "What?"
    $ set_avatar("chuhebai","sikao")
    voice CHB_374
    Chuhebai "I keep having memories of you playing badminton with me, and we were probably evenly matched."
    voice CHB_375
    Chuhebai "Can you even hold a racket?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_168
    Diandengren "If the doctor agrees, we could always play a match in the counseling room—but you know him, he's stuffy and serious."
    voice DDR_169
    Diandengren "Remember when you used to pretend that little bear was me?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_376
    Chuhebai "Talking to thin air is just too weird, so having a doll was bound to help."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_170
    Diandengren "What about now?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_377
    Chuhebai "Now I've learned how to coexist with you—or rather, with myself."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Then, guided by muscle memory, I came to a room."
    scene bg fangjian onlayer background with dissolve
    play music bgm_youyu fadein 1.0

    window show
    $ quick_menu = True

    $ set_avatar("chuhebai","jingya")
    voice CHB_378
    Chuhebai "This is... my room?"
    $ hide_avatar_temporarily()
    "For some reason, a whiff of disinfectant wafted under my nose."
    "The room's interior had been made as cozy as possible, but the equipment beside it spoke of a patient who had once lived here."
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_171
    Diandengren "After all, you're the frail, sickly beauty type—anything else catch your eye?"
    $ hide_avatar_temporarily()
    "A familiar piece of equipment sat beside the bed."
    $ set_avatar("chuhebai","jingya")
    voice CHB_379
    Chuhebai "……MT20？"
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_172
    Diandengren "Ah, you noticed too? The two devices aren't exactly identical, but there's definitely some connection."
    $ set_avatar("chuhebai","jingya")
    voice CHB_380
    Chuhebai "MT20最初会研发出来，是因为我？"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_173
    Diandengren "Maybe you're not the only reason, but you're definitely one of them."
    $ hide_avatar_temporarily()
    "A map hung on the wall, charting various air and rail routes; all of them led to only one destination—Katriland."
    $ set_avatar("yuxin","weixiao")
    voice DDR_174
    Diandengren "I can't believe you actually just laid your plan out in the open back then—bold as you please."
    voice DDR_175
    Diandengren "Did you ever think that if you really did escape someday, this map would make tracking you down and dragging you back a matter of minutes?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_381
    Chuhebai "Back then... I didn't mean to hide it from the people around me, either."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_176
    Diandengren "Yeah, yeah—when all was said and done, you'd dragged everyone else into it with you."
    $ hide_avatar_temporarily()
    "There was also a novel on the desk. As I recall, it was about a domineering CEO—looking at it now, it's nothing but the usual 'when it gets cold, the Wang Group goes bankrupt' bit, but I suppose Heyu would have liked it."
    hide yuxin onlayer role with dissolve

    scene bg fangjian_huiyi onlayer background with dissolve
    show chuheyu you_jingya at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_016
    XiaoChuheyu "M-Miss!"
    show chuhebai you_weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_019
    XiaoChuhebai "There's no need to be so formal with me... Do you like this kind of novel?"
    show chuheyu you_ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_017
    XiaoChuheyu "No... actually, it's my first time reading one, but—how should I put it? Mm, I quite like it."

    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    scene bg fangjian onlayer background with dissolve

    $ set_avatar("chuhebai","sikao")
    voice CHB_382
    Chuhebai "...Huh? Why do I feel like strange memories are welling up?"
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_177
    Diandengren "Like what?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_383
    Chuhebai "Like how, at some point, Heyu used to be a servant in the household and would read those domineering CEO novels by the bed in her free time—that sort of thing."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_178
    Diandengren "So you're a woman steeped in sin, huh."
    $ set_avatar("chuhebai","jingya")
    voice CHB_384
    Chuhebai "So... it's my fault?"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_179
    Diandengren "Who else's?"
    voice DDR_180
    Diandengren "You don't mind if I just lie down on your bed, do you?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_385
    Chuhebai "...Do you really have to ask?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_181
    Diandengren "We're back in your old home, so I figured you might want to reunite with your bed after all this time—so I'll just help myself, shall I?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_386
    Chuhebai "Please—"
    hide yuxin onlayer role with dissolve
    show sd_09 at sd onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_182
    Diandengren "Wah—"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_183
    Diandengren "Ah, the doctor just told me that if you're ready, you should go see her."
    $ set_avatar("chuhebai","jingya")
    voice CHB_387
    Chuhebai "Now? Already?"
    $ set_avatar("yuxin","duzui")
    voice DDR_184
    Diandengren "...No, I mean, why don't you rest first? We can always talk about it tomorrow."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_388
    Chuhebai "Mm, you're right. Then... good night?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_185
    Diandengren "Mm, see you in a bit."
    hide sd_09 onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    window show
    $ quick_menu = True
    $ set_avatar("yuxin","weixiao")
    voice DDR_186
    XiaoDiandengren "Oh! Look, a snack shop!"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_187
    XiaoDiandengren "Come on, come on—pick whatever you like."
    voice DDR_188
    XiaoDiandengren "Let's split it! Half for you, half for me, best friends forever~"
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    play music "audio/effect/ErMing.mp3"
    pause 3.0
    stop music
    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yisheng fadein 1.0

    show yuxin ce_huangzhang at stand_middle onlayer role with dissolve
    window show
    $ quick_menu = True
    
    $ set_avatar("yuxin","ce_huangzhang")
    voice DDR_189
    Diandengren "Are you okay? Did something just happen?"
    show chuhebai sikao at stand_right onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_389
    Chuhebai "I... I don't know..."
    show yuxin huangzhang onlayer role with dissolve
    $ set_avatar("yuxin","huangzhang")
    voice DDR_190
    Diandengren "Why don't you rest for a bit first? You've probably had a bit too much contact with strange things today, so you're more drained than usual."
    play sound "audio/effect/kaimensheng.mp3"
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_191
    Diandengren "Doctor, you're late!"
    show yisheng yisheng at stand_left onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_071
    Yisheng "I know. I was busy with something just now. Now please hurry back to your seat and sit down."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_192
    Diandengren "Ugh, people with authority have it easy—you can get away with being late just by saying you were 'busy with something'."
    $ set_avatar("yisheng","yisheng")
    voice Doc_072
    Yisheng "Strictly speaking, Hebai came into contact with some things she shouldn't have today, and it's affected her psychologically."
    voice Doc_073
    Yisheng "I imagine you have some idea about this, Diandengren?"
    show yuxin ce_huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_193
    Diandengren "Well now, why would that be??? Ahahaha."
    $ set_avatar("yisheng","yisheng")
    voice Doc_074
    Yisheng "Naturally, I'm not going to press the issue—at least, not right now."
    voice Doc_075
    Yisheng "Just eat your chips and stop interrupting."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_194
    Diandengren "Okay, boss—"
    hide yuxin onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_076
    Yisheng "Now, Hebai."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_390
    Chuhebai "I'm here."
    $ set_avatar("yisheng","yisheng")
    voice Doc_077
    Yisheng "You remember what I said before, right? Some things you couldn't see because it was actually better for you not to."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_391
    Chuhebai "Yes, I remember."
    $ set_avatar("yisheng","yisheng")
    voice Doc_078
    Yisheng "But you saw 'those things' anyway, didn't you?"
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_392
    Chuhebai "I... That's right."
    $ set_avatar("yisheng","yisheng")
    voice Doc_079
    Yisheng "How did it feel?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_393
    Chuhebai "I... I don't know."
    voice CHB_394
    Chuhebai "I just think... if I could see a little more... then maybe there'd be more I could get back."
    $ set_avatar("yisheng","yisheng")
    voice Doc_080
    Yisheng "But you know, recovering memories isn't necessarily a good thing. Some things, you could have chosen not to face."
    $ set_avatar("chuhebai","youyu")
    voice CHB_395
    Chuhebai "Yes, but I think... I should be the one to make the final choice, and I'll take responsibility for whatever ending comes of it."
    $ set_avatar("yisheng","yisheng")
    voice Doc_081
    Yisheng "That's natural, but the problem is... do you understand what that responsibility means?"
    show chuhebai huangzhang onlayer role with dissolve
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_396
    Chuhebai "I..."
    $ set_avatar("yisheng","yisheng")
    voice Doc_082
    Yisheng "Worst case, your inner world completely collapses, and you'll never be able to tell reality from dreams."
    voice Doc_083
    Yisheng "And in the best case... the friend you trust—Diandengren—might vanish forever just like that."
    $ set_avatar("yuxin","ce_jingya")
    voice DDR_195
    Diandengren "Wait, Doctor, you—"
    $ set_avatar("yisheng","yisheng")
    voice Doc_084
    Yisheng "Shut up! Diandengren is part of your inner world too—you're not going to deny that, are you, Hebai?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_397
    Chuhebai "I... can't deny it."
    $ set_avatar("yisheng","yisheng")
    voice Doc_085
    Yisheng "I won't stop you, and I won't ask you to give me an answer right now or anything."
    voice Doc_086
    Yisheng "But I still need to urge you—whatever you do next, think twice before you act. Understand?"
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_398
    Chuhebai "Understood."
    $ set_avatar("yisheng","yisheng")
    voice Doc_087
    Yisheng "I've said this to you so many times I've grown tired of it myself, but..."
    $ hide_avatar_temporarily()
    "The doctor shifted into a slightly more relaxed posture."
    $ set_avatar("yisheng","yisheng")
    voice Doc_088
    Yisheng "Since you came back here, you've seen the Yulin and Heyu from before, right?"
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_399
    Chuhebai "Doctor, are you trying to say—"
    $ set_avatar("yisheng","yisheng")
    voice Doc_089
    Yisheng "No. I can't say a thing."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_196
    Diandengren "Pff—riddler."
    $ hide_avatar_temporarily()
    "The doctor smiled wryly, as if conceding Diandengren's point."
    $ set_avatar("yisheng","yisheng")
    voice Doc_090
    Yisheng "After all, I'm not Diandengren. I'm just a psychologist—anything beyond that isn't mine to say or do."
    voice Doc_091
    Yisheng "But sometimes, other people are mirrors—they let you see yourself more clearly."
    voice Doc_092
    Yisheng "I play that mirror, and Yulin and Heyu will too."
    voice Doc_093
    Yisheng "And I think you've noticed something too."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_400
    Chuhebai "What?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_094
    Yisheng "Your being able to leave here is itself a small miracle of fate, and it's the result of countless people helping you."
    voice Doc_095
    Yisheng "But in the end, you still made the choice to return to this place."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    Chuhebai "……"
    play sound "audio/effect/zuozhong.mp3"
    $ hide_avatar_temporarily()
    "Ding! Ding! Ding!"
    $ set_avatar("chuhebai","youyu")
    voice CHB_401
    Chuhebai "Thank you for telling me all this, Doctor."
    $ set_avatar("yisheng","yisheng")
    voice Doc_096
    Yisheng "I didn't do anything you need to thank me for."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_402
    Chuhebai "Even so, I still want to thank you."
    voice CHB_403
    Chuhebai "Thank you for all the advice... and for being there. Thank you, all this time."
    hide chuhebai onlayer role with dissolve
    hide yisheng onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene fj 18 onlayer background with dissolve
    play music bgm_qingsong fadein 1.0
    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "When I woke up the next morning, cookies and hot milk tea were already set out on the table by the window."
    "Beside them was a leather folder."
    $ set_avatar("yuxin","weixiao")
    voice DDR_196_1
    Diandengren "Looks like this is what they prepared for you—why not open it?"
    $ hide_avatar_temporarily()
    "A very classy folder, with just two thin sheets of paper inside."
    "One was a yellowed résumé, the photo on it looking like Heyu as a child;"
    "The other sheet had an address on it—the destination was a cemetery."
    $ set_avatar("yuxin","ce_jingya")
    voice DDR_196_2
    Diandengren "Oh ho ho, now this is something... Heyu pulled out something from the very bottom of her trunk, and Yulin too."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_404
    Chuhebai "Since you know what this is, why don't you give me a suggestion?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_196_3
    Diandengren "Then let's take them one at a time. We've come this far; there's no order to worry about anymore."
    scene fj 19 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Name: Chu Heyu  Age: 17"
    "Family: Father — Chu Xining  Notes: Fugitive wanted for embezzlement; still no trace of him to this day."
    "Department: General Affairs / Reception  Notes: Personally requested by Miss Chuhebai to look after her day to day."
    $ set_avatar("yuxin","weixiao")
    voice DDR_197
    Diandengren "The CEO is riding high now, of course, with everyone at her beck and call—but it wasn't like that before."
    voice DDR_198
    Diandengren "Her father was Old Master Chu's nephew. Unlike your parents, who were obsessed with research, he had a real head for business."
    voice DDR_199
    Diandengren "Within the group, he was widely tipped to succeed as CEO, and Old Master Chu favored him, entrusting him with an important post."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_200
    Diandengren "What a pity... what a pity."
    voice DDR_201
    Diandengren "But when the group was at its weakest, he embezzled over ten million from the company and fled with the money. To this day, no trace of him."
    voice DDR_202
    Diandengren "After the scandal broke, her mother soon couldn't bear the pressure and left the Chu family, leaving her all alone at home."
    voice DDR_203
    Diandengren "After that, Old Master Chu adopted her as his own daughter. That's where her title of 'Young Miss' came from."
    $ set_avatar("chuhebai","jingya")
    voice CHB_405
    Chuhebai "You remember all this?"
    $ hide_avatar_temporarily()
    "If this is true, it's the Chu family's most unspeakable secret—so how did Diandengren find out?"
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_204
    Diandengren "No."
    $ hide_avatar_temporarily()
    "Diandengren seemed to be reflecting on something, smiling softly."
    $ set_avatar("yuxin","weixiao")
    voice DDR_205
    Diandengren "You're the one who remembers."

    scene bg fangjian_huiyi onlayer background with dissolve
    play music bgm_huiyi fadein 1.0
    $ hide_avatar_temporarily()
    Nvpu "How could they let that girl near Miss Chuhebai? Doesn't the chairman know what her father did?"
    Nvpu "What is she doing here? Is this any place for her? She never should have—"
    play sound "audio/effect/suiboli.mp3"
    "Crash!"
    show wujie jingya at stand_right onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_104
    Wujie "Miss? Miss! Are you all right? Did you cut your hand?"
    show chuhebai you_miyanxiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_020
    XiaoChuhebai "I'm fine. I just heard someone muttering foul things in my ear, and my hand slipped."
    voice CHB_kid_021
    XiaoChuhebai "I remember asking only Sister Wu to come to me. What are the others doing here?"
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_105
    Wujie "They're from General Affairs... I'm sorry. I'll send them back right away."
    voice WJ_106
    Wujie "Then... I'll leave Miss Heyu here with you for now. If you need anything, just ring the bell, Miss."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_022
    XiaoChuhebai "Mm."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_107
    Wujie "Then... Miss Heyu—Heyu, don't just stand there. Say hello to Miss Chuhebai!"
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_018
    XiaoChuheyu "...Hello, Miss."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_108
    Wujie "Come on, speak up—Miss won't eat you. Now, you two chat; I'll go downstairs and check on the kitchen."
    hide wujie onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Click."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_019
    XiaoChuheyu "……"
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_023
    XiaoChuhebai "Come here... come to my bedside."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_020
    XiaoChuheyu "Yes."
    hide chuhebai onlayer role with dissolve
    show sd_10 at sd onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_024
    XiaoChuhebai "Mm... *cough* Sorry. I'm not in very good health, as I'm sure you've heard, Heyu."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_021
    XiaoChuheyu "Would you like some water, Miss? I'll go get you—"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_025
    XiaoChuhebai "It's fine... no need. Come closer. I just wanted to... talk with you."
    voice CHB_kid_026
    XiaoChuhebai "I've always known I had an older sister, but I never knew what she looked like or how she was doing."
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_022
    XiaoChuheyu "Miss..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_027
    XiaoChuhebai "You're my older sister. When we're alone, you can call me Hebai."

    hide sd_10 onlayer role with dissolve
    scene bg fangjian onlayer background with dissolve
    play music bgm_qingsong fadein 1.0

    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve

    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_206
    Diandengren "See? Heyu was cute back then, wasn't she?"
    $ set_avatar("chuhebai","jingya")
    voice CHB_406
    Chuhebai "She wasn't much of a talker?"
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_207
    Diandengren "You know her background, after all."
    $ hide_avatar_temporarily()
    "The Lamplighter shrugs."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_208
    Diandengren "You heard her too. Even after you personally named her your attendant, there's still a whole group of people bold enough to complain right to your face."
    $ set_avatar("chuhebai","sikao")
    Chuhebai "……"
    $ set_avatar("yuxin","weixiao")
    voice DDR_209
    Diandengren "What did you remember this time?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_407
    Chuhebai "The day I got back from Catriland, everyone had nothing but criticism for me too."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_210
    Diandengren "After all, times have changed and the tables have turned."
    voice DDR_211
    Diandengren "She's CEO of the Chu Group, and during her years at the helm, overseas market share more than doubled—everyone made a fortune."
    voice DDR_212
    Diandengren "And you're the supposedly sickly second young lady, never seen in public—and when you are, it's as a major shareholder."
    voice DDR_213
    Diandengren "So in everyone's eyes, you're the one standing in the way of everyone making money."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_408
    Chuhebai "That's a bit harsh."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_214
    Diandengren "The Chu Group is just a collection of people, and you know all too well how harsh people can be to anyone who might threaten their interests."
    voice DDR_215
    Diandengren "This definitely goes beyond simple discrimination or a personal grudge—it's meant to drive her mad, or drive her to her death."
    voice DDR_216
    Diandengren "And only that best serves the interests of most people—let's go."
    $ set_avatar("chuhebai","jingya")
    voice CHB_409
    Chuhebai "Leave?"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_217
    Diandengren "Lovely weather today, isn't it?"

    hide yuxin onlayer role with dissolve
    scene bg keting_huiyi onlayer background with dissolve
    play music bgm_huiyi fadein 1.0
    $ hide_avatar_temporarily()
    Yongren "Just what kind of nerve do you have, still daring to show your face in this house??"
    show chuheyu you_yansu at stand_middle onlayer role with dissolve
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_022_1
    XiaoChuheyu "Sorry, Miss asked me to bring the book over..."
    $ hide_avatar_temporarily()
    Yongren "I'll take the book. The likes of you in the same space as the young miss—even the air you breathe is too dirty for her."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_023
    XiaoChuheyu "But Miss said—"
    $ hide_avatar_temporarily()
    Yongren "Lovely weather today, isn't it?"
    Yongren "So nice that anyone would want to go out and bask in the sun. But who can guarantee they won't accidentally fall while they're at it?"
    $ set_avatar("wujie","yansu")
    voice WJ_109
    Wujie "What do you think you're doing in front of the young miss?!"
    $ hide_avatar_temporarily()
    Yongren "I... Sorry, she just bumped into me..."
    Yongren "I'm sorry..."
    hide chuheyu onlayer role with dissolve
    show sd_11 at sd onlayer role with dissolve
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_024
    XiaoChuheyu "Miss..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_028
    XiaoChuhebai "I've told you... Sister, you don't have to bow to me."
    voice CHB_kid_029
    XiaoChuhebai "Even so, you may have your reasons for not wanting to draw too much attention. In that case, I won't insist."
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_025
    XiaoChuheyu "Thank you... Miss... What's this brooch?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_030
    XiaoChuhebai "You can take it off once you're back, but please keep it with you at all times."
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_026
    XiaoChuheyu "It's too valuable. I can't—"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_031
    XiaoChuhebai "It's not valuable. There's an alarm system built into it; as long as it's with you, I'll know where you are and what's happening."
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_027
    XiaoChuheyu "I... don't need it. It's something only the young miss needs."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_032
    XiaoChuhebai "You may not be me, but to me, you are me."
    voice CHB_kid_033
    XiaoChuhebai "From your perspective, I'm surrounded by attendants now, with a hundred answering my every call. After I die, there will surely be grand pomp as well."
    voice CHB_kid_034
    XiaoChuhebai "But in the end, the clamor fades into stillness, and the memories and keepsakes of me in this world will vanish, will be erased."
    voice CHB_kid_035
    XiaoChuhebai "You are my keepsake of this world; from now on, you are my extension into it."
    voice CHB_kid_036
    XiaoChuhebai "What is mine will one day be yours."

    hide sd_11 at sd onlayer role with dissolve
    scene bg keting onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    show yuxin sikao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","sikao")
    voice DDR_218
    Diandengren "But in Heyu's eyes back then, she probably hated you, didn't she?"
    voice DDR_219
    Diandengren "Hated you for knowing what would happen and still keeping her by your side."
    voice DDR_220
    Diandengren "There are some things you can understand, but she wasn't mature enough back then to understand them."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_221
    Diandengren "Even so, among her peers she was already quite precocious."

    hide yuxin onlayer role with dissolve
    scene bg keting_huiyi onlayer background with dissolve
    $ hide_avatar_temporarily()
    Yongren "Miss, this question actually tests the history of the French Revolution—the French Revolution that began in 1789... Miss?"
    "……"
    Yongren "Miss?"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_037
    XiaoChuhebai "Ah... Sorry, I'm a little sleepy. Where were we?"
    $ hide_avatar_temporarily()
    Yongren "Miss... Even if you don't like the humanities, there's still necessary knowledge you have to learn..."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_038
    XiaoChuhebai "Haa... ah..."
    $ hide_avatar_temporarily()
    Yongren "I'll go get you a cup of tea to help you stay awake, Miss. Please continue for now."
    show sd_12 at sd onlayer role with dissolve
    play music bgm_chuheyu fadein 1.0
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_039
    XiaoChuhebai "Mm-hmm."
    voice CHB_kid_040
    XiaoChuhebai "……"
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_028
    XiaoChuheyu "……"
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_041
    XiaoChuhebai "...Sister?"
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_029
    XiaoChuheyu "Miss... I... shouldn't be speaking to you."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_042
    XiaoChuhebai "You're my sister. Even if you're a servant, you're the personal attendant I handpicked."
    voice CHB_kid_043
    XiaoChuhebai "You looked like you wanted to say something just now."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_030
    XiaoChuheyu "I... I was thinking, if you tried to memorize this part directly, you might actually retain less."
    voice CHY_KID_031
    XiaoChuheyu "If you're interested, Miss, you could look into the relevant background figures—Louis XVI and his queen, for example."
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_044
    XiaoChuhebai "Anything interesting?"
    $ set_avatar("chuheyu","you_ce_sikao")
    voice CHY_KID_032
    XiaoChuheyu "‘If the people can't afford bread, why don't they eat cake?’ That's something Queen Marie said."
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_045
    XiaoChuhebai "Huh? What kind of life must she have led to say something like that?"
    $ set_avatar("chuheyu","you_ce_sikao")
    voice CHY_KID_033
    XiaoChuheyu "That means starting with Austria. You know Austria, right? The country with mountains, cheese, and concerts."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_046
    XiaoChuhebai "Cheese? Have you been there before, Heyu? Did you look into it?"
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_034
    XiaoChuheyu "Yes... I traveled abroad with my parents back then, and thought it might make good writing material, so I jotted it down—"

    hide sd_12 onlayer role with dissolve
    scene bg keting onlayer background with dissolve

    $ set_avatar("chuhebai","sikao")
    voice CHB_410
    Chuhebai "It doesn't feel like a particularly bad memory."
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_222
    Diandengren "Really... You felt that way back then, too."
    $ set_avatar("chuhebai","jingya")
    voice CHB_411
    Chuhebai "What's so bad about it?"
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_223
    Diandengren "Nothing..."
    $ hide_avatar_temporarily()
    "The lamplighter strode to a corner of the living room and stood there with a rather stiff posture."
    show yuxin ce_sikao onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_224
    Diandengren "For you, it isn't."
    $ hide_avatar_temporarily()
    "In an instant, her shadow and Heyu's overlapped."

    scene bg keting_huiyi onlayer background with dissolve
    hide yuxin onlayer role with dissolve
    show chuheyu you_ce_sikao at stand_middle onlayer role with dissolve

    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_047
    XiaoChuhebai "Heyu, Heyu, I looked up a bunch of things based on what you said and found out how Austrians make cheese—"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_048
    XiaoChuhebai "Heyu... your face..."
    show chuheyu you_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_035
    XiaoChuheyu "Miss..."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_049
    XiaoChuhebai "Who did this?! Give me a name, and I'll go find her right now!"
    show chuheyu you_ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_036
    XiaoChuheyu "It's nothing, Miss."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_050
    XiaoChuhebai "But who could do this to you... who would dare do this to you—"
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_037
    XiaoChuheyu "I did it to myself by accident, Miss."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_051
    XiaoChuhebai "But—"
    show chuheyu you_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_038
    XiaoChuheyu "It's nothing."

    hide chuheyu onlayer role with dissolve
    scene bg keting onlayer background with dissolve
    play music bgm_yuxin fadein 1.0

    $ set_avatar("chuhebai","tanqi")
    voice CHB_412
    Chuhebai "...I get it. That's why I haven't had a single friend here in all these years."
    voice CHB_413
    Chuhebai "At this rate, the people my age here will end up hating me, won't they?"
    show yuxin huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_225
    Diandengren "There are, there are! For example, I've always loved you~"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_413_1
    Chuhebai "You..."
    $ hide_avatar_temporarily()
    "Diandengren looked at me with a smug little grin, and all I could do was let out a soft sigh."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_226
    Diandengren "Aren't I amazing~?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_414
    Chuhebai "If you say so."
    $ set_avatar("chuhebai","sikao")
    voice CHB_415
    Chuhebai "It's just... there has to be a catalyst, right?"
    voice CHB_416
    Chuhebai "No matter how I look at it, she and I are only going to drift further apart, aren't we?"
    show yuxin ce_sikao onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_227
    Diandengren "……"
    $ set_avatar("chuhebai","jingya")
    voice CHB_417
    Chuhebai "Diandengren?"
    hide yuxin onlayer role with dissolve
    scene fj 20 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "She walked to the window at the end of the hallway and placed a hand on it."
    "The sun was shining just right, casting her shadow so large it was impossible to ignore."
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_228
    Diandengren "……"
    $ set_avatar("yuxin","weixiao")
    voice DDR_229
    Diandengren "It's nothing."
    voice DDR_230
    Diandengren "I was just thinking... people only see things most deeply and clearly when it's already beyond saving."
    voice DDR_231
    Diandengren "And before that, we always let misunderstandings grow bigger and bigger."
    $ hide_avatar_temporarily()
    "Diandengren said as she pulled the window open. Outside, the weather was perfect."
    $ set_avatar("chuhebai","jingya")
    voice CHB_418
    Chuhebai "Diandengren, what are you doing— Huh??"
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Then I watched in shock as Diandengren jumped out, and I rushed to the window."
    $ set_avatar("chuhebai","jingya")
    voice CHB_419
    Chuhebai "Wait—are you okay? This is..."
    $ hide_avatar_temporarily()
    "That's when I realized the windowsill here was actually less than half a meter above the ground."
    "And down below, Diandengren held out her arms as if to catch me."
    $ set_avatar("yuxin","weixiao")
    voice DDR_232
    Diandengren "Wanna go on an adventure together?"
    $ hide_avatar_temporarily()
    "At that, she suddenly seemed to remember something and pulled her hand back."
    $ set_avatar("yuxin","duzui")
    voice DDR_233
    Diandengren "Ah, right—if you jumped down, I couldn't catch you either. But you can handle jumping down on your own now, can't you, Hebai?"
    scene bg fangmen_huiyi onlayer background with dissolve
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_234
    XiaoDiandengren "Let's go on an adventure together!"
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_052
    XiaoChuhebai "But... it's so high..."
    $ set_avatar("yuxin","weixiao")
    voice DDR_235
    XiaoDiandengren "It's okay, I'll make sure to catch you."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_053
    XiaoChuhebai "But..."
    $ set_avatar("yuxin","weixiao")
    voice DDR_236
    XiaoDiandengren "Come on!"

    hide yuxin onlayer role with dissolve
    scene bg fangmen onlayer background with dissolve
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve

    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_237
    Diandengren "I have to say, if the general affairs people saw you like this, they'd definitely get another scare."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_420
    Chuhebai "I think you had me do this on purpose just to offend them."
    $ hide_avatar_temporarily()
    "I took the leap and landed on the ground."
    "Diandengren shook her head."
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_238
    Diandengren "I just think this is normal, that's all."
    voice DDR_239
    Diandengren "When people want to touch the sky, they jump. When they're happy, they laugh. When they're sad, they cry. When they're lonely, they want to make friends."
    show yuxin nanguo onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_240
    Diandengren "And when they're in pain..."
    $ hide_avatar_temporarily()
    "Diandengren paused ever so slightly."
    $ set_avatar("yuxin","nanguo")
    voice DDR_241
    Diandengren "These are all perfectly normal things... and I hate having normal things like these made out to be something with an ulterior motive."
    $ set_avatar("chuhebai","youyu")
    voice CHB_421
    Chuhebai "I see..."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_242
    Diandengren "Let's go."
    $ hide_avatar_temporarily()
    "Diandengren held out a hand to me."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_243
    Diandengren "I'll show you where Heyu lived before she went to university."
    hide yuxin onlayer role with dissolve
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "It wasn't far, actually. We pushed through a few clumps of grass and found ourselves in front of a small window."
    $ set_avatar("chuhebai","jingya")
    voice CHB_422
    Chuhebai "This is it?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_244
    Diandengren "Mm."
    voice DDR_245
    Diandengren "It was the servant's room, converted from a storage room, with a door straight into the living room—after all, in name she was still your personal attendant."
    voice DDR_246
    Diandengren "If I remember correctly, Heyu's window is broken and won't lock, so you can just climb right in."
    $ set_avatar("chuhebai","jingya")
    voice CHB_423
    Chuhebai "Go in?"
    $ hide_avatar_temporarily()
    "I stared at the window for a second—it didn't look like a way in at all."

    scene bg xiaofangjian_huiyi onlayer background with dissolve
    play music bgm_chuheyu fadein 1.0
    show chuheyu you_jingya at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_039
    XiaoChuheyu "Who is it... M-Miss!"
    show chuhebai you_weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_054
    XiaoChuhebai "I've told you already: in private, you can call me Hebai, not Miss."
    show chuheyu you_ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_040
    XiaoChuheyu "But..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_055
    XiaoChuhebai "You and I have the same blood running through us—even our names differ by only one character."
    voice CHB_kid_056
    XiaoChuhebai "You're my older sister, my family, one of the few peers I have, and my way of touching the world."
    voice CHB_kid_057
    XiaoChuhebai "You're my mirror in this world. In other words, you are me."
    voice CHB_kid_058
    XiaoChuhebai "If you're gone, I think I'd be gone too."
    show chuheyu you_sikao onlayer role with dissolve
    $ set_avatar("chuheyu","you_sikao")
    voice CHY_KID_041
    XiaoChuheyu "But... you're the young lady... and I'm..."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_059
    XiaoChuhebai "Just bad luck, that's all."
    voice CHB_kid_060
    XiaoChuhebai "Though... I'm the one who got the bad luck, too, I guess."

    hide chuheyu onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg xiaofangjian onlayer background with dissolve

    $ set_avatar("chuhebai","nanbeng")
    voice CHB_424
    Chuhebai "Was I really that much of a 'mysterious type' back then?"
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_247
    Diandengren "After all, 'the second young lady is our light.'"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_425
    Chuhebai "Can you all just be normal, please... Oh, right, including the old me."
    $ hide_avatar_temporarily()
    "I let out a sigh and looked around the room."
    "The room was simply furnished: a bed, a table, a wardrobe, and nothing more."
    "On the table sat a stack of books and a small box."

    scene bg xiaofangjian_huiyi onlayer background with dissolve
    show chuheyu you_ce_jingya at stand_right onlayer role with dissolve

    $ set_avatar("chuheyu","you_ce_jingya")
    voice CHY_KID_042
    XiaoChuheyu "...Miss?"
    $ hide_avatar_temporarily()
    "When I walked into the room, she was staring blankly at a medal."
    "She was startled for a moment, but quickly collected herself, stood up, and bowed to me."
    show chuheyu you_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_043
    XiaoChuheyu "You came to see me... what is it?"
    show chuhebai you_weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_061
    XiaoChuhebai "Sit down. And I've told you so many times: when we're together, you should call me Hebai."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_044
    XiaoChuheyu "……"
    voice CHY_KID_045
    XiaoChuheyu "You know why I can't call you that."
    $ hide_avatar_temporarily()
    "After all, the consequences of being found out would be dire."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_062
    XiaoChuhebai "All right, I won't push it. What were you looking at just now?"
    show chuheyu you_jingya onlayer role with dissolve
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_046
    XiaoChuheyu "The medal... Ah, it's nothing. It's all in the past."
    show chuheyu you_ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_yansu")
    voice CHY_KID_047
    XiaoChuheyu "Right now, the most important thing is serving you, Miss."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    XiaoChuhebai "……"
    voice CHB_kid_063
    XiaoChuhebai "...Here."
    show chuheyu you_jingya onlayer role with dissolve
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_048
    XiaoChuheyu "This is... a bank card... I don't dare take it, I don't dare."
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_064
    XiaoChuhebai "But you're studying for the entrance exams, planning to go to university, right? You need money for books, don't you? I saw the study guides in the corner."
    voice CHB_kid_065
    XiaoChuhebai "I asked around. Maybe you didn't notice, but Sister Wu has been setting aside your salary."
    voice CHB_kid_066
    XiaoChuhebai "This money is yours to use however you want. Even if the old man came, he couldn't stop you."
    voice CHB_kid_067
    XiaoChuhebai "You hate this place, don't you? You've been trying to find a way out, haven't you?"
    voice CHB_kid_068
    XiaoChuhebai "I think if you get in and the school's decent, Grandpa probably won't give you a hard time."
    voice CHB_kid_069
    XiaoChuhebai "Your uncle and his wife owe a debt to the Chu family, but you're a Chu descendant too. Grandpa won't be too hard on you."
    voice CHB_kid_070
    XiaoChuhebai "Then you can leave this rotting mire and go anywhere you want. What do you say?"
    show chuheyu you_ce_sikao onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_sikao")
    voice CHY_KID_049
    XiaoChuheyu "This..."
    $ hide_avatar_temporarily()
    "Heyu stared at the card in a daze for a long moment, then finally looked up at me and called my name for the first time."
    show chuheyu you_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_050
    XiaoChuheyu "Then Hebai, you... what will you do?"
    show chuhebai you_jingya onlayer role with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_071
    XiaoChuhebai "Me?"
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_051
    XiaoChuheyu "Mm."
    voice CHY_KID_052
    XiaoChuheyu "Don't you hate this place?"
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_072
    XiaoChuhebai "...It's not about whether I hate it."
    voice CHB_kid_073
    XiaoChuhebai "I'm a tree root rotting in the soil, a sunflower in a basement that never sees the sun, and a dandelion that landed on concrete and withered before it could take root."
    voice CHB_kid_074
    XiaoChuhebai "Of course, maybe that's exactly why I want to touch someone with wings a little more when I see them."
    show chuheyu you_ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_kuxiao")
    voice CHY_KID_053
    XiaoChuheyu "No, I'm not talking about that. I mean you—what about you?"
    voice CHY_KID_054
    XiaoChuheyu "What will become of you, Hebai?"
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_075
    XiaoChuhebai "I'll grow, and grow, and end up as a little grave mound on the hillside."
    voice CHB_kid_076
    XiaoChuhebai "When that day really comes, if you still have time to fly back, please tell me what stories you've lived through."
    voice CHB_kid_077
    XiaoChuhebai "By then, I'll come listen to your stories again—stories that grew out of your feathers."

    hide chuheyu onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg xiaofangjian onlayer background with dissolve
    play music bgm_qingsong fadein 1.0

    $ set_avatar("chuhebai","nanbeng")
    voice CHB_426
    Chuhebai "Aaaaaaaaaaaah, did I really say something that embarrassing?!!!"
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_248
    Diandengren "It's fine, it's fine. You were right at that melodramatic, edgy age back then."
    voice DDR_249
    Diandengren "And back then, your condition was no different from being handed a death sentence."
    voice DDR_250
    Diandengren "The only difference might've been whether it happened sooner or later."
    $ set_avatar("chuhebai","jingya")
    voice CHB_427
    Chuhebai "But I'm still here?"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_251
    Diandengren "Yeah. You're still here."
    $ hide_avatar_temporarily()
    "With that, the Lamplighter gave a faint, nostalgic smile."
    $ set_avatar("yuxin","weixiao")
    voice DDR_252
    Diandengren "That alone is enough."
    voice DDR_253
    Diandengren "In that sense, just as Yulin said, life really is a process of encountering miracles."
    voice DDR_254
    Diandengren "The miracles we'll encounter, one after another—we gather them up, and in the end they become who we are now."
    $ set_avatar("chuhebai","sikao")
    voice CHB_428
    Chuhebai "But... if I remember correctly, Heyu ended up going to the Chu family's medical school, right?"
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_255
    Diandengren "Mm."
    $ set_avatar("chuhebai","sikao")
    voice CHB_429
    Chuhebai "Why? She really did like writing, though."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_256
    Diandengren "Yeah..."
    play sound "audio/effect/ErMing.mp3"
    $ hide_avatar_temporarily()
    "Zzzt——"
    "For some reason, the moment I asked, the scene before my eyes suddenly slipped a little out of alignment."
    "It was as if an invisible current swept through the air, space gently warping in its wake, and somehow a faint, rusty-sweet tang welled up in my nose."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_257
    Diandengren "I think it's because everyone loves you."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_430
    Chuhebai "Just because of love?"
    $ hide_avatar_temporarily()
    "At that, I could see the Lamplighter's movements falter."
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_258
    Diandengren "Hebai..."
    $ hide_avatar_temporarily()
    "Her voice carried a faint nasal note."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_259
    Diandengren "Just knowing it's love is enough."
    $ set_avatar("wujie","yansu")
    voice WJ_110
    Wujie "Second Miss!! Lunch is ready!! Second Miss!!"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_260
    Diandengren "Come on, Sister Wu is calling you. Don't make the people who care about you worry."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "With that, the Lamplighter vanished at the far end of the room, and the whole room was bare and empty again."
    "Only the light filtering in through the window, laced with dust, still wandered through the room, unable to disperse for the longest time."
    "…………"
    play music bgm_anjing fadein 1.0
    $ set_avatar("wujie","huangzhang")
    voice WJ_111
    Wujie "Second Miss? If you're in there, answer me."
    play sound "audio/effect/kaimensheng.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    scene bg keting onlayer background with dissolve
    show wujie jingya at stand_right onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_112
    Wujie "Second Miss... Ah..."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_431
    Chuhebai "What's wrong? Surprised I came out of this place?"
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_113
    Wujie "After all, that was Heyu... the President's room."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_432
    Chuhebai "I'm a little curious, though. Did you deliberately preserve this room, or was it redecorated afterward?"
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_114
    Wujie "After you left, Second Miss... the President left as well. Everyone did."
    voice WJ_115
    Wujie "The house has only been cleaned and maintained on a regular schedule. Nothing else has been done to it."
    voice WJ_116
    Wujie "According to the President, this place is a tomb of the past."
    voice WJ_117
    Wujie "People only come back here when they want to remember something, to seek their own answer."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_433
    Chuhebai "I suppose so..."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_118
    Wujie "I imagine being in there just now brought back a lot for you, Second Miss. I know it isn't my place to say anything about it."
    voice WJ_119
    Wujie "But... the President wasn't much older than you back then, Second Miss. Please forgive her for what she said and did."
    show chuhebai sikao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Forgive..."
    "Was there any need to bring up that word just now?"
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_120
    Wujie "I see..."
    $ hide_avatar_temporarily()
    "Sister Wu noticed my confusion too, and only gave a wistful little smile."
    $ set_avatar("wujie","weixiao")
    voice WJ_121
    Wujie "It's nothing. Come have lunch. Today's lunch, per the President's instructions, includes a creamy cheese soup made with Austrian goat cheese."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_434
    Chuhebai "Austrian goat cheese..."
    $ set_avatar("wujie","weixiao")
    voice WJ_122
    Wujie "Mm. The President said you'd be sure to like it."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_435
    Chuhebai "I wasn't much of a fan of the taste back in Catriland, though. Cheese is such pungent, stinky stuff."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_436
    Chuhebai "...But how should I put it?"
    $ hide_avatar_temporarily()
    "I said with a smile."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_437
    Chuhebai "It's not bad to try something different once in a while."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg xiaofangjian onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "I should have been getting ready to rest after the meal, but for some reason, I found myself back in that little room."
    "Because I simply couldn't stop thinking about that pile of books on the table."
    "There was something out of place and chaotic about them—as though they were fated to be a mistake."
    "Old study guides, covered in wear and tear, even marked by water damage—and yet they had still been carefully preserved."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_438
    Chuhebai "By the looks of it, she didn't have it easy either..."
    $ hide_avatar_temporarily()
    "The application form had been crumpled into a ball; on it were Heyu's name, her scores, and the school she'd applied to."
    "Her liberal arts score was 690—high enough that even Imperial University wouldn't have been surprising. The strange part was that the application had never been sent."
    scene bg xiaofangjian_huiyi onlayer background with dissolve
    show chuhebai you_yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_078
    XiaoChuhebai "Heyu?"
    show chuheyu you_ce_kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_kuxiao")
    voice CHY_KID_055
    XiaoChuheyu "……"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_079
    XiaoChuhebai "Sis."
    $ set_avatar("chuheyu","you_ce_kuxiao")
    voice CHY_KID_056
    XiaoChuheyu "...Miss."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_080
    XiaoChuhebai "Not that, right...?"
    $ hide_avatar_temporarily()
    "I pointed to the plate on the table, where the stewed noodles I'd had delivered sat."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_081
    XiaoChuhebai "Why didn't you eat what I sent over?"
    show chuheyu you_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","you_yansu")
    XiaoChuheyu "……"
    voice CHY_KID_058
    XiaoChuheyu "That's for the young mistress to eat, not for a lowly servant like me to touch."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_082
    XiaoChuhebai "Sister."
    $ set_avatar("chuheyu","you_yansu")
    voice CHY_KID_059
    XiaoChuheyu "Miss?"
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_083
    XiaoChuhebai "Is it caution, or are you sulking at me? Then I'm ordering you to eat."
    voice CHB_kid_084
    XiaoChuhebai "If Sister Wu isn't mistaken, you haven't had so much as a drop of water or a grain of rice in three days."
    $ set_avatar("chuheyu","you_yansu")
    XiaoChuheyu "……"
    show chuheyu you_ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_kuxiao")
    voice CHY_KID_061
    XiaoChuheyu "...Yes."
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    scene fj 21 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "She let out a choked sound, then began putting food into her mouth."
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_085
    XiaoChuhebai "This exam proved your ability, and the result we're looking at now is one nobody wanted."
    voice CHB_kid_086
    XiaoChuhebai "I know, I know, I'm trying to think of something on my end too."
    voice CHB_kid_087
    XiaoChuhebai "I'll try begging Grandpa again, ask him—"
    $ set_avatar("chuheyu","you_ce_beishang")
    voice CHY_KID_062
    XiaoChuheyu "Ask him what?"
    $ hide_avatar_temporarily()
    "She suddenly spoke up, cutting me off."
    $ set_avatar("chuheyu","you_ce_beishang")
    voice CHY_KID_063
    XiaoChuheyu "You keep telling me that kind of thing, over and over—that you can fly, that you'll fly out, that I should wait a little longer and have hope again."
    voice CHY_KID_064
    XiaoChuheyu "But how could that be! What miracle could possibly come from this godforsaken place? How could it?"
    voice CHY_KID_065
    XiaoChuheyu "I tried, didn't I! But what could I do? I didn't even have a ticket to get in—I never had a chance."
    voice CHY_KID_066
    XiaoChuheyu "But it shouldn't be like this. Why did it turn out like this... Why should it be this way... I was clearly the best..."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_088
    XiaoChuhebai "Calm down, Heyu, calm down, eat first."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_067
    XiaoChuheyu "But—"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_089
    XiaoChuhebai "Eat first."
    $ hide_avatar_temporarily()
    "Heyu's expression twitched, then she picked up the spoon again."
    "She swallowed one spoonful after another. Even though it was food the chef had painstakingly prepared, she ate it as if she were swallowing rubber."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_091
    XiaoChuhebai "She started elementary school at six, then skipped grade after grade, and started middle school at ten."
    voice CHB_kid_092
    XiaoChuhebai "From middle school on, you were called a prodigy, and everyone thought you had a brilliant future ahead of you."
    play sound "audio/effect/zhuozi.mp3"
    scene bg xiaofangjian_huiyi onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Bang!"
    show chuheyu you_beishang at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_068
    XiaoChuheyu "Are you mocking me?"
    show chuhebai you_weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_096
    XiaoChuhebai "—You hate me, don't you? Hate me for taking everything from you."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_069
    XiaoChuheyu "You were the only one who knew I was studying for the exam. How do I know it wasn't you who did it? How do I know it wasn't you—"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_097
    XiaoChuhebai "No, I just mean—I'm trying to understand who you are, and at the same time, whether you could trust me, even a little."
    voice CHB_kid_098
    XiaoChuhebai "I'm not the kind of person who'd do something like that—can you trust me on just that?"
    show chuheyu you_ce_beishang onlayer role with dissolve
    $ set_avatar("chuheyu","you_ce_beishang")
    XiaoChuheyu "……"
    $ hide_avatar_temporarily()
    "Heyu's spoon stopped moving, and I took it from her hand and swallowed the food on it."
    "Her gaze was still pinned to that unsent application form."
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_099
    XiaoChuhebai "You should understand: only you and I are on the same side."
    voice CHB_kid_100
    XiaoChuhebai "Sis, I think you've got a clearer head about this than I do."

    hide chuheyu onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg huanghun onlayer background with dissolve

    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_261
    Diandengren "You, who were never expected to become the heir, are now the heir; she, who was the heir, now isn't."
    voice DDR_262
    Diandengren "You're sickly, while she's riddled with scandals."
    $ set_avatar("yuxin","weixiao")
    voice DDR_263
    Diandengren "The old master is still here, but he's getting on in years, and all the factions beneath him are surely stirring."
    $ set_avatar("chuhebai","yansu")
    voice CHB_439
    Chuhebai "Are you there?"
    $ hide_avatar_temporarily()
    "When I turned around, the Lamplighter was already leaning against the wall, and the sky outside the window was a deep red."
    "So red it didn't seem like anything that existed in this world."
    $ set_avatar("yuxin","weixiao")
    voice DDR_264
    Diandengren "How could I ever leave you all alone?"
    voice DDR_265
    Diandengren "Since the heir hasn't been settled, whichever one you bet on carries its own risk."
    voice DDR_266
    Diandengren "Both the faction that wanted you dead and the faction that wanted Heyu dead were real at the time."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_267
    Diandengren "In that sense, only when you'd eaten the food and Heyu had eaten it too could we guarantee no one had poisoned it."
    $ set_avatar("chuhebai","sikao")
    voice CHB_440
    Chuhebai "I understand the reasoning, but have you ever considered another possibility?"
    voice CHB_441
    Chuhebai "What if, one of us really did die just like that?"
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_268
    Diandengren "……"
    voice DDR_269
    Diandengren "……‘Take heart, Crown Prince, though you are often ill.’"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_442
    Chuhebai "When did you first learn all this?"
    $ set_avatar("yuxin","nanguo")
    voice DDR_270
    Diandengren "From the very beginning you knew. From the very beginning, that's what you were."
    voice DDR_271
    Diandengren "As an heir raised amid the Chu clan's turbulent years, your survival was never an easy feat."
    voice DDR_272
    Diandengren "Back then you weren't the second young miss—you were the real heir."
    voice DDR_273
    Diandengren "Even confined to a sickbed, you still commanded the authority befitting your station."

    scene CG06 onlayer background with dissolve
    play music bgm_huiyi fadein 1.0
    $ hide_avatar_temporarily()
    voice CHB_kid_101
    XiaoChuhebai "Cough! Cough, cough, cough! Cough, cough!"
    voice WJ_123
    Wujie "Miss, are you all right? Shall I call a doctor?!"
    voice CHB_kid_102
    XiaoChuhebai "No. At least not now—not this time."
    voice CHB_kid_103
    XiaoChuhebai "These matters... if... if they aren't settled... Heyu and I will both be in danger."
    voice CHB_kid_104
    XiaoChuhebai "The thing I asked you to commission—commission a detective to look into—how's that going? Also, you can contact Catriland... mention my name."
    voice WJ_124
    Wujie "The private detective says there's no trace of your uncle's movements. At least, he's not in the country."
    voice WJ_125
    Wujie "Catriland..."
    voice WJ_126
    Wujie "……"
    voice CHB_kid_105
    XiaoChuhebai "Sister Wu?"
    voice WJ_127
    Wujie "It's nothing. Over at Catriland, they hope you'll wait a little longer. The word may not come that quickly."
    voice CHB_kid_106
    XiaoChuhebai "If the application being intercepted over in Heyu—cough, cough, cough—was the Heyu faction's way of cutting off her escape route, then they must have a backup ready."
    voice CHB_kid_106_1
    XiaoChuhebai "The most likely target is me. As long as I'm gone, that problem goes away."
    voice CHB_kid_107
    XiaoChuhebai "But if I die..."
    voice WJ_128
    Wujie "Don't you say that."
    voice CHB_kid_108
    XiaoChuhebai "But Sister Wu, you know it too—I was supposed to die. The doctors all said I should have died two years ago, and at this rate I won't even make it to adulthood—"
    voice WJ_129
    Wujie "Don't you say that!"
    "Sister Wu held me tight."
    voice WJ_130
    Wujie "I came into the Chu household at sixteen... I... watched you grow from a tiny little thing into who you are now."
    voice WJ_131
    Wujie "I didn't stay all these years just to watch you die. I'm not... I..."
    voice WJ_132
    Wujie "The Chu Medical Center is already built, and the medical school too. They'll find a way."
    voice WJ_133
    Wujie "You'll live to 18, and to 20, and 30. When I pass away, you'll come see me, okay?"
    voice CHB_kid_109
    XiaoChuhebai "Ah, no... Sister Wu, I didn't mean it that way. Fine, let me put it another way."
    voice CHB_kid_110
    XiaoChuhebai "If something happens to me and I'm temporarily unconscious, go to Heyu."
    voice WJ_134
    Wujie "Why?"
    voice CHB_kid_110_1
    XiaoChuhebai "Help her."
    voice WJ_135
    Wujie "But... she's just a child... I don't think there's anything we can do yet—"
    voice CHB_kid_111
    XiaoChuhebai "That's why you need to help her."
    voice WJ_136
    Wujie "Miss... Miss?"
    voice CHB_kid_112
    XiaoChuhebai "You should have told me... about my parents' deaths... you should have told me."
    voice CHB_kid_113
    XiaoChuhebai "You should know you can't hide it from me."
    voice WJ_137
    Wujie "Miss, I... I'm sorry."
    voice CHB_kid_114
    XiaoChuhebai "There's nothing to apologize for... I've only seen them a handful of times since I was born."
    voice CHB_kid_115
    XiaoChuhebai "All I knew was that they were always in Folonia; all I knew was that they were busy with projects no one else understood—projects tied to the fate of humanity."
    voice CHB_kid_116
    XiaoChuhebai "All I knew was that you couldn't even make a phone call there—and even when you did, you could hear artillery and gunfire in the background."
    voice CHB_kid_117
    XiaoChuhebai "All I knew was that they'd send two postcards now and then, asking if I'd eaten enough, asking if I was happy."
    voice CHB_kid_118
    XiaoChuhebai "Other than that... other than that..."
    voice WJ_138
    Wujie "My fault... I'm sorry, it's my fault."
    voice CHB_kid_119
    XiaoChuhebai "No, it's my fault."
    voice CHB_kid_120
    XiaoChuhebai "How could I not have thought of it? Why didn't I think of it?"
    voice CHB_kid_121
    XiaoChuhebai "Even if I died, my parents would still be alive. They might have another child—a new heir."
    voice CHB_kid_122
    XiaoChuhebai "The other side had started making its move. I should have warned them. I..."
    voice CHB_kid_123
    XiaoChuhebai "Sister Wu. Can I go see my parents?"
    voice WJ_139
    Wujie "But, Miss, that place—"
    voice CHB_kid_124
    XiaoChuhebai "I know... Just take me somewhere I can see the sea."
    voice CHB_kid_125
    XiaoChuhebai "Just let me see the horizon, that's all. Just the two of us."
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    scene bg haibianyewan_huiyi onlayer background with dissolve
    play music bgm_youyu fadein 1.0
    window show
    $ quick_menu = True

    $ set_avatar("wujie","huangzhang")
    voice WJ_140
    Wujie "Miss... run... run..."
    $ hide_avatar_temporarily()
    "Sister Wu collapsed to the ground, blood gushing from her abdomen, but she still clung desperately to the foot of the person in front of her."
    $ set_avatar("wujie","huangzhang")
    voice WJ_141
    Wujie "Run..."
    scene fj 22 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "And the person in front of Sister Wu, holding a knife in both hands, was clearly facing me—yet was shaking with fear."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_126
    XiaoChuhebai "Sis..."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_071
    XiaoChuheyu "This is mine!!"
    $ hide_avatar_temporarily()
    "The blade's glint reflected the moonlight, and that moonlight came from the moon above her head—so round it was unnerving."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_072
    XiaoChuheyu "This should all have been mine... all of it is..."
    $ hide_avatar_temporarily()
    "At that, she suddenly looked at me."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_073
    XiaoChuheyu "Yes, it's all because of you!! All because of you!!"
    voice CHY_KID_074
    XiaoChuheyu "If you weren't here, how could I have ended up like this... how could I ever have become like this!!"
    voice CHY_KID_075
    XiaoChuheyu "I... I'm only taking back what's mine!"
    $ hide_avatar_temporarily()
    "Heyu, someone must have said something to you to drive you to this."
    "I know. I don't blame you. At least for now, I don't blame you."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_127
    XiaoChuhebai "Sis, even if you don't take it, all of this is yours."
    voice CHB_kid_128
    XiaoChuhebai "Look at me... someone who needs a cane just to step outside, someone who probably won't even live to see tomorrow."
    voice CHB_kid_129
    XiaoChuhebai "After I'm gone, it's all yours. Do you understand?"
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_076
    XiaoChuheyu "You don't understand a thing!!!"
    $ hide_avatar_temporarily()
    "The tip of the blade trembled, but I was only afraid she'd hurt herself."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_077
    XiaoChuheyu "I've worked so hard!!"
    voice CHY_KID_078
    XiaoChuheyu "I'm the healthiest one, I'm the smartest one! I'm the one who can learn anything!!"
    voice CHY_KID_079
    XiaoChuheyu "I should've had a bright future. I should be the CEO of Chu Group, I—"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_130
    XiaoChuhebai "You should be a writer. A novelist."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_080
    XiaoChuheyu "Me...? Huh?"
    $ hide_avatar_temporarily()
    "Heyu froze for a moment."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_131
    XiaoChuhebai "You should have a little farm in the Alps, with a little cabin on it."
    voice CHB_kid_132
    XiaoChuhebai "When inspiration strikes, write novels; when it doesn't, do a little farm work—milk the goats and turn the milk into cheese."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_081
    XiaoChuheyu "No... I..."
    $ hide_avatar_temporarily()
    "A confused look flickered in her eyes, then she shook her head."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_082
    XiaoChuheyu "That's not right. I'm the heir to Chu Group. Chu Group... should be mine."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_133
    XiaoChuhebai "It should've been that way..."
    $ hide_avatar_temporarily()
    "I let out a soft sigh."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_135
    XiaoChuhebai "As the former heir, let me give you some advice: wipe the fingerprints off the knife later and throw it into the sea."
    $ set_avatar("wujie","huangzhang")
    voice WJ_142
    Wujie "Miss...?"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_136
    XiaoChuhebai "Wu was attacked by thugs while protecting me outside, and Heyu ended up walking in on it."
    $ set_avatar("wujie","huangzhang")
    voice WJ_143
    Wujie "Miss!"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_137
    XiaoChuhebai "And do you know what you should do with me now?"
    $ hide_avatar_temporarily()
    "I ignored Wu's almost pleading gaze and looked at Heyu."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_083
    XiaoChuheyu "I... kill you?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_138
    XiaoChuhebai "No... that would leave fingerprints, and there'd be signs of a struggle on me."
    $ hide_avatar_temporarily()
    "I shook my head and let out a soft sigh."
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_139
    XiaoChuhebai "My parents just died, I'm grief-stricken, and I drown myself in the sea—that's the script we want."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_084
    XiaoChuheyu "Your parents just...?"
    $ hide_avatar_temporarily()
    "She seemed to realize something."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_085
    XiaoChuheyu "Oh... I'm sorry... I never realized—"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_140
    XiaoChuhebai "It's fine."
    scene fj 23 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "I took off my shoes and socks and laid them out one by one."
    "Then I turned around,"
    "and walked toward the sea."
    $ set_avatar("wujie","beishang")
    voice WJ_144
    Wujie "Miss..."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_141
    XiaoChuhebai "Understand?"
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_086
    XiaoChuheyu "I... I don't know... why?"
    $ hide_avatar_temporarily()
    "In the end, all she could arrive at was confusion."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_142
    XiaoChuhebai "There's no reason. I'm just tired... Though even if I put it that way, you probably still won't understand."
    voice CHB_kid_143
    XiaoChuhebai "After I was born, I was diagnosed with a heart condition at three, and from then on the only places I went were home, school, and the hospital."
    voice CHB_kid_144
    XiaoChuhebai "My parents were away year-round, my grandfather was busy running the company, and the servants around me changed again and again. Only Sister Wu stayed by my side."
    voice CHB_kid_145
    XiaoChuhebai "As the company expanded, those around me treated me well or badly by turns. The world is cold, and like a fish in water, only I know how chill it runs."
    voice CHB_kid_146
    XiaoChuhebai "Even after I was chosen as heir, all I faced was more eyes on me and more lessons tied to the company."
    voice CHB_kid_147
    XiaoChuhebai "I was someone who'd been handed a death sentence. All I wanted was to see what lay far away, but even that chance was denied me."
    voice CHB_kid_148
    XiaoChuhebai "All I could do was stay tied to that chair, keep reading their expressions, and keep playing the part of a proper heir."
    voice CHB_kid_149
    XiaoChuhebai "And you were the other possibility I saw for my life."
    voice CHB_kid_150
    XiaoChuhebai "The upbringing I'd absorbed by osmosis told me the safest thing was to get rid of you."
    voice CHB_kid_151
    XiaoChuhebai "But I didn't want to. As long as you were there, I wasn't so lonely,"
    voice CHB_kid_152
    XiaoChuhebai "As long as you were there, someone could see the faraway places for me and stretch my life a little further."
    voice CHB_kid_153
    XiaoChuhebai "I still want to hear you tell me more, more, more stories about faraway places. But you—"
    $ hide_avatar_temporarily()
    "At that, I could only smile bitterly."
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_154
    XiaoChuhebai "I'm sorry. I just wanted you not to feel too lonely from now on... I was afraid you'd feel too alone."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_087
    XiaoChuheyu "You... Hebai..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_155
    XiaoChuhebai "That's everything about me..."
    voice CHB_kid_156
    XiaoChuhebai "Be kind to yourself, don't let others fool you so often, and think three times before you act."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_157
    XiaoChuhebai "Then... goodbye? Sister?"
    $ set_avatar("wujie","beishang")
    voice WJ_145
    Wujie "Miss!"
    scene bg yueliang onlayer background with dissolve
    $ hide_avatar_temporarily()
    "I smiled and walked into the late-autumn sea. The moonlight was bright, and the water was surprisingly gentle. Where would it take me?"
    "Anywhere is fine. As long as it's a faraway place I've never reached."
    "But in the instant the sea swallowed me, I faintly heard Heyu's cry."
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_088
    XiaoChuheyu "Hebai!!!!"
    $ hide_avatar_temporarily()
    "All that remained on the surface of the water was the white moonlight."

    #chuheyuxian
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene chuheyuxian onlayer background with dissolve
    $ renpy.pause(113,hard  = True)
    scene black onlayer background
    pause 2.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    Yisheng2 "At present, Miss Chu Hebai's physical condition looks good."
    $ grant_achievement_once("ACHIEVEMENT_8")
    "When I came to again, I vaguely heard Sister Wu talking with some people about something."
    $ set_avatar("wujie","huangzhang")
    voice WJ_146
    Wujie "Do we need to take her to the hospital?"
    $ hide_avatar_temporarily()
    Yisheng2 "Neither traditional methods nor the latest tests have shown any physical abnormalities."
    Yisheng2 "To us, it looks as though she simply fell asleep all of a sudden. There's nothing else wrong with her."
    Yisheng2 "In a case like this, there's little the equipment can do. What she needs is the company of people she knows well."
    scene bg fangjian onlayer background with dissolve
    "As my vision gradually cleared, I saw that the people in front of me were Sister Wu and a doctor in a white coat."
    play music bgm_yayi fadein 1.0
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_443
    Chuhebai "Sister Wu..."
    $ hide_avatar_temporarily()
    "Seeing that I was awake, the doctor simply nodded toward Sister Wu."
    Yisheng2 "Well... if anything happens, we'll leave someone here on duty."
    "Then the doctor left the room."
    $ set_avatar("chuhebai","youyu")
    voice CHB_444
    Chuhebai "Water..."
    show wujie huangzhang at stand_right onlayer role with dissolve
    $ set_avatar("wujie","huangzhang")
    voice WJ_147
    Wujie "Oh! Water!"
    $ hide_avatar_temporarily()
    "She hurriedly picked up the glass from the bedside and held it out to me."
    "I only took two sips."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_445
    Chuhebai "Cough!! Cough, cough, cough, cough, cough!!"
    $ set_avatar("wujie","huangzhang")
    voice WJ_148
    Wujie "Hebai??! Are you okay? If you can't catch your breath, tug my sleeve—"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_446
    Chuhebai "I'm fine... I... I'm fine."
    $ hide_avatar_temporarily()
    "I drew in several sharp breaths before I could breathe properly again."
    "But the smell of sea salt still lingered in my nose, and that same moonlight was still before my eyes."
    show chuhebai beishang onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_447
    Chuhebai "I... had a dream... a dream... I dreamed..."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_149
    Wujie "Okay, okay, take it slow... take your time, there's no rush."
    $ hide_avatar_temporarily()
    "Sister Wu sat down beside the bed, gently soothing me as she pulled a few tissues from the bedside table."
    show chuhebai huangzhang onlayer role with dissolve
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_448
    Chuhebai "No!!"
    voice CHB_449
    Chuhebai "You don't understand!"
    voice CHB_450
    Chuhebai "Heyu was trying to kill me, she—"
    $ hide_avatar_temporarily()
    "I suddenly realized something."
    "At that moment, my hand was pressed against Sister Wu's lower abdomen, and even through her clothes I could clearly feel the texture of a knife scar."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_451
    Chuhebai "This isn't a dream..."
    $ hide_avatar_temporarily()
    "After realizing all this, I suddenly lost my strength again."
    show chuhebai beishang onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_451_1
    Chuhebai "This isn't a dream..."
    $ set_avatar("wujie","minzui")
    voice WJ_150
    Wujie "In the past... something did happen."
    $ hide_avatar_temporarily()
    "Seeing the state I was in, Sister Wu more or less understood what had happened, and she was weighing her words."
    show wujie beishang onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_151
    Wujie "But in the end, it was Heyu... the CEO herself who gave us first aid, and she was the one who called the ambulance."
    voice WJ_152
    Wujie "That incident left her feeling guilty for the rest of her life."
    voice WJ_153
    Wujie "Before she left, the CEO told me..."
    voice WJ_154_1
    Wujie "If you ever remembered this, Second Young Miss, you could call her anytime to demand answers."
    voice WJ_154_2
    Wujie "She'll answer whenever you call."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_155
    Wujie "Should we call her?"
    $ hide_avatar_temporarily()
    "At the same time, before I knew it, the Lamplighter was standing beside me."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_274
    Diandengren "Of course, in other words, by letting you come here, she was already prepared for you not to forgive her."
    voice DDR_275
    Diandengren "At a time like this, what does our big bad Chuhebai plan to do?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    Chuhebai "……"
    voice CHB_452
    Chuhebai "Let's... just leave it at that for now."
    $ hide_avatar_temporarily()
    "In any case, all of that is in the past. Even if I called her now, I'd only be arguing with a phantom of the past. That's all."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_156
    Wujie "Understood."
    $ hide_avatar_temporarily()
    "Sister Wu nodded."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_157
    Wujie "So will you rest first today, or do you still have somewhere to be?"
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_453
    Chuhebai "Now that I've decided to come back, there's no backing out halfway."
    $ hide_avatar_temporarily()
    "Something flickered across Sister Wu's face, as if she wanted to stop me, but she quickly composed herself."
    $ set_avatar("wujie","yansu")
    voice WJ_158
    Wujie "Understood. Once you've confirmed where you're going, Second Young Miss, feel free to text me anytime."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    "With that, she stood up and left the room."
    "That seemed to leave us with only one choice."
    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 3.0

    scene bg fangjian onlayer background with dissolve

    window show
    $ quick_menu = True
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_276
    Diandengren "……"
    $ set_avatar("chuhebai","sikao")
    voice CHB_454
    Chuhebai "From the look on your face, did you remember something?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_277
    Diandengren "Visiting a grave first thing in the morning isn't really your style."
    $ hide_avatar_temporarily()
    "Rarely did the Lamplighter say something she didn't mean."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_455
    Chuhebai "But we're not going there to visit a grave. Come on, I'll let Sister Wu know."
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg muyuan onlayer background with dissolve
    play music bgm_youyu fadein 1.0
    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "The cemetery was on a small hillside by the sea."
    "Green grass, pristine white headstones and steps, and indigo forget-me-nots on the steps swaying gently in the wind."
    "I checked the note against the name on the headstone three times."
    $ set_avatar("chuhebai","jingya")
    voice CHB_456
    Chuhebai "Chu... He... Bai?"
    $ hide_avatar_temporarily()
    "The lettering hasn't been gilded yet, but it has waited here for many years."
    $ set_avatar("chuhebai","sikao") 
    voice CHB_457
    Chuhebai "No, this is..."
    $ hide_avatar_temporarily()
    "I turned around to look for the Lamplighter."
    scene bg muyuan_huiyi onlayer background with dissolve
    show yulin you_yansu at stand_middle onlayer role with dissolve
    $ hide_avatar_temporarily()
    "But she was hugging a stuffed bear with a patch over one eye, and for the first time, she didn't say anything."
    "She had somehow ended up cradling a stuffed bear, and with that patch over its eye, it looked heartbreaking from every angle."
    "After we stared at each other for a long while, she finally squeezed out one word."
    hide yulin onlayer role with dissolve
    show sd_13 at sd onlayer role with dissolve
    $ set_avatar("yulin","you_sikao")
    voice YL_kid_006
    XiaoYulin "You?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_158
    XiaoChuhebai "Me?"
    $ set_avatar("yulin","you_jingya")
    voice YL_kid_007
    XiaoYulin "！！！"
    $ hide_avatar_temporarily()
    "She gave a frightened shudder, and just then Sis Wu happened by; she instantly hid behind Sis Wu."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_008
    XiaoYulin "...There's... someone I don't know."
    $ hide_avatar_temporarily()
    "It was a young Sis Wu... so the Lamplighter must be young Yulin."
    $ set_avatar("wujie","weixiao")
    voice WJ_159
    Wujie "She's not a stranger. She's Grandpa Chu's kid—Chuhebai. Remember?"
    $ hide_avatar_temporarily()
    "Yulin nodded at first, but then her eyes suddenly went wide."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_009
    XiaoYulin "On the headstone—"
    $ hide_avatar_temporarily()
    "She wanted to say it, but she noticed Sis Wu's expression."
    "Sis Wu simply shook her head at her slowly, then crouched down in front of Yulin."
    $ set_avatar("wujie","weixiao")
    voice WJ_160
    Wujie "The old master says he wants to see you. Please come with me."
    $ set_avatar("yulin","you_ce_sikao")
    voice YL_kid_010
    XiaoYulin "……"
    voice YL_kid_011
    XiaoYulin "Mm."
    $ hide_avatar_temporarily()
    "Yulin took a couple of steps after Sis Wu, but then seemed to think of something."
    $ set_avatar("yulin","you_ce_weixiao")
    voice YL_kid_012
    XiaoYulin "Then... goodbye?"
    $ hide_avatar_temporarily()
    "Then she took the little teddy bear's paw in her hand and waved it at me."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_159
    XiaoChuhebai "Goodbye..."
    hide sd_13 onlayer role with dissolve
    $ hide_avatar_temporarily()
    "I didn't know what to say in reply, so I could only stand there blankly and watch the two of them disappear around the cemetery corner."
    scene bg muyuan onlayer background with dissolve
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_278
    Diandengren "Honestly, I never really got to see my own grave before. I'm a little curious—what was it like, seeing your own?"
    $ hide_avatar_temporarily()
    "Suddenly, a head popped out from behind the headstone."
    $ set_avatar("chuhebai","sikao")
    voice CHB_458
    Chuhebai "……"
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_279
    Diandengren "Huh? Did I scare you? Don't go quiet on me—or I'll tell a joke to break the ice."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_280
    Diandengren "There's one human and one ghost here now. Guess which one an outsider would think is the ghost?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_459
    Chuhebai "...I just suddenly thought you looked quite pretty."
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_281
    Diandengren "Huh? Really, really? Did you suddenly notice my charm again?"
    $ hide_avatar_temporarily()
    "I sighed softly."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_460
    Chuhebai "...Pity you had to open that mouth of yours."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_282
    Diandengren "Keep being stubborn—you like me, you know."
    $ hide_avatar_temporarily()
    "As she spoke, she crouched down before that little grave mound."
    "The blue forget-me-nots still swayed in the wind, as if whispering something to the breeze."
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_283
    Diandengren "Otherwise, you wouldn't still be... even now..."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "At that, the lamplighter cut herself off."
    show wujie jingya at stand_right onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_161
    Wujie "Second Miss?"
    $ hide_avatar_temporarily()
    "Sister Wu had just parked the car and come to find me, but—"
    show wujie huangzhang onlayer role with dissolve
    $ set_avatar("wujie","huangzhang")
    voice WJ_162
    Wujie "Second Mi—"
    $ hide_avatar_temporarily()
    "When she saw where I was, Sister Wu's voice wavered, but quickly steadied."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_163
    Wujie "Second Miss, what are you doing?"
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_461
    Chuhebai "Sweeping my own grave."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_164
    Wujie "This..."
    $ hide_avatar_temporarily()
    "You could tell Sister Wu was ill at ease."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_462
    Chuhebai "It's fine, just joking."
    $ hide_avatar_temporarily()
    "Now that I think about it, ever since I came back, the way I speak has really been getting more and more tasteless."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_463
    Chuhebai "This tombstone... looks like it's been standing here a long time."
    $ set_avatar("wujie","kuxiao")
    voice WJ_165
    Wujie "Yes..."
    $ hide_avatar_temporarily()
    "As she spoke, Sister Wu loosened her collar, sweat seeming to trickle down her temples."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_284
    Diandengren "Before the Heyu line lost power, Hebai was merely the second young lady who, by all accounts, was frail and sickly, her days numbered."
    $ hide_avatar_temporarily()
    "And the lamplighter, watching from the side, spoke up."
    $ set_avatar("yuxin","sikao")
    voice DDR_285
    Diandengren "With all the internal infighting, plus reports of the second young lady's critical condition coming in now and then, preparing a grave ahead of time was only reasonable."
    $ set_avatar("yuxin","weixiao")
    voice DDR_286
    Diandengren "Such words shouldn't come from Sister Wu. And even if she doesn't say them, you should already understand."
    $ hide_avatar_temporarily()
    "Yes, I understand it all. But—"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_464
    Chuhebai "Then what about these flowers?"
    $ hide_avatar_temporarily()
    "I pointed at the forget-me-nots in front of the tombstone."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_465
    Chuhebai "So who arranged these flowers?"
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_166
    Wujie "These..."
    $ hide_avatar_temporarily()
    "Sister Wu cast a fleeting glance at the grave and pressed her lips together."
    $ set_avatar("wujie","minzui")
    voice WJ_167
    Wujie "It's..."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_466
    Chuhebai "Yes?"
    $ set_avatar("wujie","minzui")
    voice WJ_168
    Wujie "...President Yu arranged them."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_467
    Chuhebai "Yu Lin?"
    $ hide_avatar_temporarily()
    "I was a little taken aback."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_287
    Diandengren "And Heyu, too—everyone in the General Affairs Office here... even Sister Wu herself."
    $ hide_avatar_temporarily()
    "The Lamplighter, meanwhile, looked at us with a sly smirk."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_288
    Diandengren "This is the Chu family cemetery. There's no way they could have done it without Heyu's say-so, and Sister Wu must have tacitly approved as well."
    voice DDR_289
    Diandengren "Or it could be a signal from the General Affairs people to you. After all, they're the real Second Young Lady faction."
    voice DDR_290
    Diandengren "Back then, they were the ones who tried every way they could to keep you safe, and after the Heyu family incident, they were the ones who wanted to put you in charge."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_291
    Diandengren "And in the end, after you lost your memory, you were the one who effectively lost control of the company—they're just nostalgic for the good old days."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    Chuhebai "……"
    voice CHB_468
    Chuhebai "Sister Wu."
    $ hide_avatar_temporarily()
    "No one can verify that ancient history anymore; all I can do is keep moving forward."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_169
    Wujie "Second Young Lady?"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_469
    Chuhebai "When you arrived just now, you seemed to have something you wanted to tell me."
    $ set_avatar("wujie","yansu")
    voice WJ_170
    Wujie "Something... Oh!"
    $ hide_avatar_temporarily()
    "Sister Wu suddenly came to her senses."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_171
    Wujie "Yu... Vice President Yu's tombstone isn't here, it's over there."
    $ hide_avatar_temporarily()
    "Sister Wu gestured with her hand toward a spot not far away, inviting me to follow. "
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_470
    Chuhebai "Vice President?"
    $ set_avatar("wujie","minzui")
    voice WJ_172
    Wujie "Yes. President Yu's father, Vice President Yu Zhi."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    "I looked toward the place Sister Wu was pointing—the very direction I had just seen her leave with young Yu Lin."
    "And before I knew it, Sister Wu was already standing there, so I had no choice but to walk over."
    scene fj 24 onlayer background with dissolve
    play music bgm_yulin fadein 1.0

    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_160
    XiaoChuhebai "Sister Wu?"
    $ set_avatar("wujie","minzui")
    voice WJ_173
    Wujie "……"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_161
    XiaoChuhebai "Sister Wu?"
    $ hide_avatar_temporarily()
    "I tugged on her sleeve, and only then did Sister Wu turn around."
    $ set_avatar("wujie","minzui")
    voice WJ_174
    Wujie "Miss, for now... let's give them some space."
    $ hide_avatar_temporarily()
    "Before my eyes, Old Master Chu crouched down in front of Yu Lin and said something."
    "Yu Lin nodded."
    "He said something else."
    "Yu Lin nodded again."
    "Finally, I saw the old man clutch her sleeve, gripping it tightly."
    "After a long moment, the old man thumped his head a couple of times, then stood up and patted her on the shoulder."
    "He walked over to us, stopping in front of Sister Wu."
    scene bg muyuan_huiyi onlayer background with dissolve
    Chulaoyezi "I heard from Xiao Yu that she has no other family left."
    $ set_avatar("wujie","kuxiao")
    voice WJ_175
    Wujie "Yes... that's right."
    voice WJ_176
    Wujie "Mrs. Yu died during a difficult delivery of her second child, and Vice President Yu... he passed away a few days ago."
    $ hide_avatar_temporarily()
    Chulaoyezi "Then where will she live now? How will she get by?"
    $ set_avatar("wujie","minzui")
    voice WJ_177
    Wujie "She... has always lived with her younger sister, just the two of them on their own."
    $ hide_avatar_temporarily()
    Chulaoyezi "On their own?"
    "The old man's voice faltered, then he gave a vigorous nod."
    Chulaoyezi "Right, I just spoke with her—she lives on her own."
    "He glanced at me."
    Chulaoyezi "Just like our Hebai."
    Chulaoyezi "And then what? Who's going to raise this child?"
    $ set_avatar("wujie","kuxiao")
    voice WJ_178
    Wujie "The general affairs office says several of Vice President Yu's old comrades-in-arms want to adopt her, and also—"
    $ hide_avatar_temporarily()
    Chulaoyezi "Do you know what this child means?"
    $ set_avatar("wujie","yansu")
    voice WJ_179
    Wujie "I'm sorry."
    $ hide_avatar_temporarily()
    "The old man cut Sister Wu off, and she quickly fell silent."
    Chulaoyezi "They opened fire at the airport—the airport!! And this child was there too!"
    Chulaoyezi "Now she can't even speak, can't even..."
    "Old Master Chu breathed deeply for a moment before his breathing steadied again."
    Chulaoyezi "...No, I lost my composure."
    "The old man shook his head gently."
    Chulaoyezi "Take her to the big house. When her sister comes back from boarding school, do the same for her."
    Chulaoyezi "I know it's not entirely peaceful there either, but it's the farthest from the strife, and for now, the safest place."
    scene bg muyuan onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_292
    Diandengren "Are you thinking that Yu Lin is a little silly?"
    voice DDR_293
    Diandengren "Or are you thinking she was right under your nose and you had no idea?"
    show chuhebai yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    Chuhebai "……"
    voice CHB_472
    Chuhebai "...Sister Wu, Yu Lin was forbidden from coming to this place, wasn't she?"
    show wujie minzui at stand_right onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_180
    Wujie "Except on the annual death anniversary."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_473
    Chuhebai "Has she ever thought about moving her father's grave?"
    $ hide_avatar_temporarily()
    "At that, something seemed to flicker in Sister Wu's eyes."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_181
    Wujie "...If you were an outsider, I'd say no comment."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_474
    Chuhebai "What if I'm asking you privately? It's just you and me here."
    $ hide_avatar_temporarily()
    "At most, one more lamplighter."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_182
    Wujie "President Yu said she thought it was fine for Dad to stay somewhere he couldn't see the company."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_475
    Chuhebai "A place where he can't see the company..."
    $ hide_avatar_temporarily()
    "Looks like quite a bit happened... No, I should say far too much happened."
    "And from the look of it—"
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_183
    Wujie "Second Miss?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_476
    Chuhebai "Ah, no... It's nothing. I was just thinking about something."
    voice CHB_477
    Chuhebai "This cemetery, these graves—they hold my parents, my grandfather... and everyone connected to the Chu family, right?"
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Sunlight broke through the clouds and the canopy, scattering golden flecks over the graves; everything seemed so white and peaceful."
    $ set_avatar("wujie","yansu")
    voice WJ_184
    Wujie "Chu Group wasn't built overnight... Its rise to wealth was driven by ideals, but stained with blood as well."
    voice WJ_185
    Wujie "Especially in the fight for overseas business—ten years ago, Chu Group was a byword for ruthlessness."
    voice WJ_186
    Wujie "The peace you see before you is the result of years of struggle, and these graves are the inevitable cost."
    $ set_avatar("wujie","minzui")
    voice WJ_187
    Wujie "And those costs..."
    $ set_avatar("wujie","yansu")
    voice WJ_189
    Wujie "...Forgive me. Maybe I shouldn't have spoken about the Chu family that way."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_478
    Chuhebai "It's fine. I wanted to know."
    $ hide_avatar_temporarily()
    "The lamplighter saw Sister Wu blink, then said what she couldn't bring herself to say."
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_294
    Diandengren "And those costs came not only from outside—some even came from within."
    voice DDR_295
    Diandengren "From that perspective, for Chu Group to be as stable as it is today, Heyu and Yu Lin must both have done a great deal."
    $ set_avatar("chuhebai","yansu")
    voice CHB_479
    Chuhebai "...Sister Wu."
    $ set_avatar("wujie","yansu")
    voice WJ_190
    Wujie "I'm here."
    $ set_avatar("chuhebai","sikao")
    voice CHB_480
    Chuhebai "What do you think Yu Lin wanted to tell me by bringing me here?"
    voice CHB_481
    Chuhebai "That I was supposed to be dead, and that there are even more dead buried here... Ah, sorry."
    $ hide_avatar_temporarily()
    "I tapped my head, reminding myself not to get too carried away."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_482
    Chuhebai "Our first meeting being at a funeral... That doesn't sound very pleasant, does it?"
    $ set_avatar("wujie","kuxiao")
    voice WJ_191
    Wujie "I have no right to answer for President Yu, but if pressed..."
    $ hide_avatar_temporarily()
    "Sister Wu thought for a moment, then let out a soft sigh."
    $ set_avatar("wujie","minzui")
    voice WJ_192
    Wujie "She used to bring up those days to me from time to time, and after you came back, she mentioned them even more often."
    voice WJ_193
    Wujie "She said, 'That day the sunlight fell like white sand; she was buried before her own gravestone, as if trying to bury herself.'"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_483
    Chuhebai "Bury herself..."
    $ set_avatar("wujie","yansu")
    voice WJ_194
    Wujie "Actually—"
    $ hide_avatar_temporarily()
    "You could tell Sister Wu hesitated for a moment."
    $ set_avatar("wujie","yansu")
    voice WJ_195
    Wujie "President Yu also mentioned that if you're uncomfortable, just say the word and we can have the grave relocated—"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_484
    Chuhebai "No, that won't be necessary."
    scene bg muyuan onlayer background with dissolve
    $ hide_avatar_temporarily()
    "I glanced at my own gravestone; the forget-me-nots whispered in the breeze."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_485
    Chuhebai "If people still come here to lay flowers, then at least something worth fondly remembering lies buried here."
    show wujie weixiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_196
    Wujie "I see..."
    $ hide_avatar_temporarily()
    "Sister Wu let out a quiet breath of relief."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_486
    Chuhebai "I remember my parents' graves are here too."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_197
    Wujie "Oh! Yes, they're here. Please follow me."
    voice WJ_198
    Wujie "Right over there, by the sea—the sunniest spot."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_487
    Chuhebai "The sunniest spot?"
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_199
    Wujie "Yes. Old Master Chu said your father was the one in the family who loved the sea and sunshine most."
    voice WJ_200
    Wujie "And here, the sunlight always carries the scent of sea salt."
    hide chuhebai onlayer role with dissolve
    hide wujie onlayer role with dissolve
    scene bg haibian_huiyi onlayer background with dissolve
    $ hide_avatar_temporarily()
    Chufu "See it, Hebai? Across the sea lies the world."
    Chufu "Where the sun rises—that's where Daddy works."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_162
    XiaoChuhebai "That place... so far away... I can't leave here..."
    $ hide_avatar_temporarily()
    Chufu "It's not far, Hebai, not far... Someday, you'll find the whole world spreading its wings for you."
    Chufu "No one remains a caged bird forever."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg fangmen onlayer background with dissolve
    window show
    $ quick_menu = True
    
    $ set_avatar("wujie","weixiao")
    voice WJ_201
    Wujie "If you need me for anything later, just use the house's internal line—I'm on call twenty-four hours a day."
    $ hide_avatar_temporarily()
    "After the cemetery, Sister Wu drove us back to the old family home."
    $ set_avatar("wujie","weixiao")
    voice WJ_202
    Wujie "Dinner will be brought at six. If there's anything you'd like, I'll let the household staff know to prepare it."
    $ set_avatar("chuhebai","yansu")
    voice CHB_488
    Chuhebai "Thank you."
    $ hide_avatar_temporarily()
    "When I turned around, the room was already filled with reflections of days gone by."
    scene bg keting_huiyi onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    show wujie yansu at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_203
    Wujie "From now on, your room is upstairs on the second floor, the second door on the left. The servants will help you with your luggage—"
    $ hide_avatar_temporarily()
    "When she saw me appear, Sister Wu's voice stopped short."
    $ set_avatar("wujie","yansu")
    voice WJ_204
    Wujie "Miss? You're out? Sorry—was it too noisy?"
    show chuhebai you_weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_163
    XiaoChuhebai "No."
    $ hide_avatar_temporarily()
    "I stepped aside to let the servants carrying the luggage pass, then headed down the stairs from the second floor."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_164
    XiaoChuhebai "You said a guest was coming, didn't you? How could I not be curious when I heard something?"
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_205
    Wujie "This is Miss Chuhebai, the owner of the house. And this is Miss Yulin, our new lodger."
    $ hide_avatar_temporarily()
    "After Sister Wu finished the brief introductions, she stepped aside."
    hide wujie onlayer role with dissolve
    show yulin you_ce_huangzhang at stand_right onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Behind her was the girl I'd seen that day—the one clutching a little teddy bear."
    "She gazed at me for a long while, then finally lifted the little bear."
    $ set_avatar("yulin","you_ce_huangzhang")
    voice YL_kid_013
    XiaoYulin "We've... met."
    $ hide_avatar_temporarily()
    "The little bear waved at me with its paw."
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_165
    XiaoChuhebai "We said 'goodbye,' and we really did see each other again."
    $ hide_avatar_temporarily()
    Yongren "Xiao Wu!"
    "While we were still chatting, a voice from upstairs cut in."
    Yongren "There are too many dolls and books brought over from Vice Dean Yu's place. We don't know where to put them. Could you come up and take a look?"
    Yongren "Maybe we should pick out a few to keep."
    $ set_avatar("wujie","yansu")
    voice WJ_206
    Wujie "All right, I'll be right there—Miss Yulin?"
    hide yulin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Before she could finish, Yulin shot up the stairs and disappeared down the second-floor hallway."
    hide chuhebai onlayer role with dissolve
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg keting onlayer background
    pause 2.0
    window show
    $ quick_menu = True
    $ set_avatar("chuhebai","yansu")
    Chuhebai "……"
    voice CHB_489
    Chuhebai "...Lamplighter?"
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_296
    Diandengren "I'm here."
    $ hide_avatar_temporarily()
    "The Lamplighter poked her head out from the second floor."
    "She leaned against the banister, as relaxed as if she were enjoying an afternoon nap."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_297
    Diandengren "Come on up. I've got more to show you."
    $ hide_avatar_temporarily()
    "Go upstairs, take two paces to the left, and you'll be at Yulin's room."
    "I stepped forward, ready to open the door, but then—"
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_298
    Diandengren "...Hebai."
    $ set_avatar("chuhebai","jingya")
    voice CHB_489_1
    Chuhebai "Hmm?"
    $ hide_avatar_temporarily()
    "—The Lamplighter spoke up suddenly."
    show yuxin nanguo onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_299
    Diandengren "I suddenly feel like maybe we shouldn't open this door after all?"
    $ hide_avatar_temporarily()
    "Now that's strange."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_490
    Chuhebai "I thought you were the one who feared nothing at all."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_491
    Chuhebai "Deep down, you know this is Yulin's wish too."
    $ set_avatar("yuxin","nanguo")
    voice DDR_300
    Diandengren "Yeah... it's Old Yu's idea..."
    $ hide_avatar_temporarily()
    "The Lamplighter fell silent, as if waiting for me to make my next move."
    hide yuxin onlayer role with dissolve
    play sound "audio/effect/kaimensheng.mp3"
    "So I just opened the door, and then—"
    play music bgm_huiyi fadein 1.0
    scene bg yulinfangjian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Stuffed animals—stuffed animals piled up like a mountain—formed a little tower on an absurdly huge bed."
    "In the middle of the tower was a little nest ringed by pillows, comic books, and novels; beside it were a computer and a game controller on the desk."
    $ set_avatar("chuhebai","jingya")
    voice CHB_492
    Chuhebai "This is—"
    scene bg yulinfangjian_huiyi onlayer background with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_166
    XiaoChuhebai "...And this one is?"
    show sd_14 at sd onlayer role with dissolve
    $ set_avatar("yulin","you_weixiao")
    voice YL_kid_014
    XiaoYulin "This one's Angry Bear. He always looks mad—so mad he'll even leave his friends and go off to sulk by himself."
    voice YL_kid_015
    XiaoYulin "But in the end, he always comes back to his friends, brings them something tasty, and helps them through the tough times."
    voice YL_kid_016
    XiaoYulin "Just like Daddy..."
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_167
    XiaoChuhebai "Your daddy?"
    $ set_avatar("yulin","you_ce_weixiao")
    voice YL_kid_017
    XiaoYulin "Mm... every time he comes back, he brings me a stuffed animal."
    voice YL_kid_018
    XiaoYulin "Daddy says every stuffed animal is a friend he found when he first set out. They set out together, travel, and come back to me."
    voice YL_kid_019
    XiaoYulin "When he's away, these stuffed animals keep us company in his place and tell us stories."
    $ set_avatar("yulin","you_weixiao")
    voice YL_kid_020
    XiaoYulin "These stuffed animals... are all him... He'll come back..."
    hide sd_14 onlayer role with dissolve
    scene bg yulinfangjian onlayer background with dissolve
    $ set_avatar("chuhebai","youyu")
    Chuhebai "……"
    voice CHB_493
    Chuhebai "Back then, had she not accepted reality yet? Did she still think her father was sure to come back?"
    show yuxin ce_nanguo at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_301
    Diandengren "No. She knew."
    $ set_avatar("chuhebai","jingya")
    voice CHB_494
    Chuhebai "Knew?"
    $ hide_avatar_temporarily()
    "I looked at the Lamplighter; all I could see was her shoulders trembling slightly."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_302
    Diandengren "She was just being willful."
    voice DDR_303
    Diandengren "She believed that if she held out long enough, if she wanted it badly enough, the outcome she wanted would come true."
    voice DDR_304
    Diandengren "She was like that before, and she's a little better now... but she's only gotten better at pretending."
    hide yuxin onlayer role with dissolve
    scene bg yulinfangjian_huiyi onlayer background with dissolve
    show chuhebai you_jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_168
    XiaoChuhebai "“CEO, CEO, Fall in Love with Me”?"
    show yulin you_yansu at stand_right onlayer role with dissolve
    $ set_avatar("yulin","you_yansu")
    voice YL_kid_021
    XiaoYulin "Mm-hm! Have you read this book? Which character do you like?"
    show chuhebai you_nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","you_nanbeng")
    voice CHB_kid_169
    XiaoChuhebai "Ah, no, this is the first time I've seen that title."
    show yulin you_weixiao onlayer role with dissolve
    $ set_avatar("yulin","you_weixiao")
    voice YL_kid_023_01
    XiaoYulin "This book's super popular—you really don't know it, Hebai? Search for anything online and you'll see ads for it."
    voice YL_kid_023_02
    XiaoYulin "The kids in my class have been talking about it lately, too. Did nobody in your class ever mention it?"
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_172
    XiaoChuhebai "I..."
    XiaoChuhebai "……"
    voice CHB_kid_173
    XiaoChuhebai "...I do go to school, but I don't really have any friends."
    voice CHB_kid_174
    XiaoChuhebai "I'm only able to go to school for less than a third of each semester. Most of the rest of the time, the doctors say I'm not fit to attend."
    voice CHB_kid_175
    XiaoChuhebai "And during that time, all I could do was undergo all sorts of treatments and checkups... and read the books in the house."
    show yulin you_yansu onlayer role with dissolve
    $ set_avatar("yulin","you_yansu")
    voice YL_kid_025
    XiaoYulin "Th-this, this is..."
    voice YL_kid_026
    XiaoYulin "...No—why don't I just lend you this book? I'm telling you, it's absolutely worth a read."
    hide chuhebai onlayer role with dissolve
    hide yulin onlayer role with dissolve
    scene bg yulinfangjian onlayer background with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_495
    Chuhebai "In the end, I barely read any of it myself—but Heyu got completely hooked... Is that how it was?"
    show yuxin ce_sikao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_305
    Diandengren "Maybe. Otherwise I have no idea where exactly Heyu's baffling fixation on the 'domineering CEO' persona came from."
    voice DDR_306
    Diandengren "But when it comes down to it... forcing that book on you was just her way of masking her own unease."
    $ set_avatar("chuhebai","jingya")
    voice CHB_496
    Chuhebai "Covering up?"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_307
    Diandengren "Wouldn't a normal person, hearing you say all that, ask what you're sick with and how your health is?"
    voice DDR_308
    Diandengren "But she didn't ask a single thing. She just stayed lost in her own world."
    hide yuxin onlayer role with dissolve
    scene bg yulinfangjian_huiyi onlayer background with dissolve
    show chuhebai you_jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_176
    XiaoChuhebai "This... the mark on this cake—your birthday's in a week?"
    show yulin you_ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("yulin","you_ce_weixiao")
    voice YL_kid_027
    XiaoYulin "That's right."
    show chuhebai you_sikao onlayer role with dissolve
    $ set_avatar("chuhebai","you_sikao")
    voice CHB_kid_177
    XiaoChuhebai "So how are you planning to celebrate your birthday? "
    voice CHB_kid_178
    XiaoChuhebai "Sister Wu definitely won't miss this. She'll probably prepare a huge cake, but you must have something you want yourself, right?"
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_179
    XiaoChuhebai "I was thinking we could decorate for your birthday party together, then pick out a present together. What do you think?"
    show yulin you_ce_sikao onlayer role with dissolve
    $ set_avatar("yulin","you_ce_sikao")
    voice YL_kid_028
    XiaoYulin "I want another doll... but it's okay, Mom and Dad will get me one."
    show yulin you_ce_weixiao onlayer role with dissolve
    $ set_avatar("yulin","you_ce_weixiao")
    voice YL_kid_029
    XiaoYulin "They'll drive to the aquarium entrance and wait for me there."
    voice YL_kid_030
    XiaoYulin "We'll go in and spend the whole day looking around, and finally we'll even have a meal together at the mall."
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_180
    XiaoChuhebai "But..."
    show yulin you_weixiao onlayer role with dissolve
    $ set_avatar("yulin","you_weixiao")
    voice YL_kid_031
    XiaoYulin "Mom and Dad will come back. They won't miss any of it."
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_182
    XiaoChuhebai "...Mm."

    hide yulin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg yulinfangjian onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    show yuxin ce_nanguo at stand_middle onlayer role with dissolve

    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_309
    Diandengren "Actually, when you think about it, you've had it pretty hard too."
    voice DDR_310
    Diandengren "To begin with, you live in a big mansion no normal person should have to live in, and you have to cope with nothing but abnormal people like these."
    voice DDR_311
    Diandengren "She was just overcome with grief and didn't step outside. That's all."
    voice DDR_312
    Diandengren "She never stepped outside at all."
    voice DDR_313
    Diandengren "The world was crumbling, ships were capsizing, and she just kept clutching one thing after another, refusing to let go, until she sank to the bottom of the sea."
    show yuxin nanguo onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_314
    Diandengren "Now do you see why I told you there was no need for you to open this door?"
    voice DDR_315
    Diandengren "Behind this door, all you'll find is a pitiful wreck. That's all."
    voice DDR_316
    Diandengren "Back then, you opened this door again and again, trying to save that broken soul."
    voice DDR_317
    Diandengren "Again and again."
    voice DDR_318
    Diandengren "Again and again."
    voice DDR_319
    Diandengren "You tried so many times, and she still hasn't improved one bit."
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_320
    Diandengren "I think any normal person would be left with some emotional scars after going through all that."
    voice DDR_321
    Diandengren "I'll say it again: she isn't grieving. She's just drowning in a fantasy she can't escape."
    voice DDR_322
    Diandengren "She lets that fantasy consume everyone around her, and only when it's too late does she regret it—only then does she come to hate her own cowardice."
    $ set_avatar("chuhebai","youyu")
    voice CHB_497
    Chuhebai "Lamplighter..."
    Chuhebai "……"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_498
    Chuhebai "It might just be my imagination, but you've always cared more about Yu Lin—and been harsher to her, too."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_323
    Diandengren "Is that so?"
    $ hide_avatar_temporarily()
    "Hearing that, I saw the Lamplighter's shoulders twitch again."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_324
    Diandengren "Maybe I just can't stand someone with the same face as me doing something so incredibly stupid."
    $ hide_avatar_temporarily()
    "That sounds reasonable enough, but I still felt the Lamplighter was hiding something."
    $ set_avatar("wujie","weixiao")
    voice WJ_207
    Wujie "Second Miss! Dinner time~"
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg keting onlayer background with dissolve
    play music bgm_youxian fadein 1.0
    show wujie weixiao at stand_right onlayer role with dissolve

    window show
    $ quick_menu = True
    $ set_avatar("wujie","weixiao")
    voice WJ_208
    Wujie "Tonight's dinner is grilled eel that Ms. Yu had the kitchen prepare, along with a few side dishes."
    $ hide_avatar_temporarily()
    "Sister Wu was downstairs laying out the plates. When she saw me come down, she pulled out a chair."
    $ set_avatar("wujie","weixiao")
    voice WJ_209
    Wujie "She also told me that you had a lot of dietary restrictions while you were recuperating, so there were quite a few things you never got to try. The seafood here is fresh—perfect for trying a few more kinds."
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_499
    Chuhebai "I did eat fried fish until I was sick of it in Catriland, but it's been a while since I've had any of this."
    $ hide_avatar_temporarily()
    "I paused there."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_500
    Chuhebai "...Sister Wu, there's something I want to ask you."
    voice CHB_501
    Chuhebai "You've probably seen Yu Lin's old room—seen... those dolls, right?"
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_210
    Wujie "A little over-the-top, aren't they?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_502
    Chuhebai "...Mm."
    $ hide_avatar_temporarily()
    "Sister Wu nodded and picked up the kettle to pour water into the cup."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_211
    Wujie "Ms. Yu said it was so that whenever she looked at her own bed, she'd feel like someone was waiting for her."
    voice WJ_212
    Wujie "I think she's just afraid of being alone."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_503
    Chuhebai "Afraid of being alone..."
    $ hide_avatar_temporarily()
    "Hearing that, I suddenly felt a strange unease, but I couldn't put it into words."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_213
    Wujie "Miss."
    $ hide_avatar_temporarily()
    "Sister Wu seemed to sense how I was feeling."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_214
    Wujie "Even though no one ever asked you to, you did it anyway."
    voice WJ_215
    Wujie "You should be proud of yourself."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_325
    Diandengren "Proud, huh..."
    $ hide_avatar_temporarily()
    "The Lamplighter gave a wry smile off to the side."
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_326
    Diandengren "Now you're making it sound like I was in the wrong."
    $ set_avatar("wujie","weixiao")
    voice WJ_216
    Wujie "Let's eat first."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_504
    Chuhebai "Mm."
    $ hide_avatar_temporarily()
    "I dug out a piece of eel and popped it into my mouth."
    "Sweet and soft, it was a taste I'd never known in Catriland."
    "A flavor unique to this place."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_505
    Chuhebai "...Oh, right, Wujie, there's an aquarium back home?"
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_217
    Wujie "There is... It used to be downtown, but when they built a mall downtown, they moved it next to the hospital... Do you want to go?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_506
    Chuhebai "The old one's already been torn down..."
    voice CHB_507
    Chuhebai "No, it's nothing. I was just asking."

    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    scene bg yulinfangjian_huiyi onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "After I finished eating, I went back into the room."
    $ set_avatar("yulin","you_weixiao")
    voice YL_kid_014
    XiaoYulin "This is Angry Bear. He always looks so angry—he even gets so mad he'll leave his friends and sulk all by himself."
    voice YL_kid_015
    XiaoYulin "But in the end, he always goes back to his friends, brings them something tasty, and helps them through tough times."
    voice YL_kid_016
    XiaoYulin "Just like Daddy..."
    scene bg yulinfangjian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Angry Bear..."
    "He was still lying right where you couldn't miss him on the bed, as if he were thinking about something."
    "Yulin didn't take him with her; she left him here."
    show bg yulinfangjian_huiyi onlayer background with dissolve
    $ set_avatar("yulin","you_ce_sikao")
    voice YL_kid_028
    XiaoYulin "I want another plushie... but it's okay. Mommy and Daddy will get me one."
    $ set_avatar("yulin","you_ce_weixiao")
    voice YL_kid_029
    XiaoYulin "They'll ride to the aquarium entrance and wait for me there."
    voice YL_kid_030
    XiaoYulin "We'll go in and spend the whole day wandering around, and finally we'll even eat together at the mall."
    scene bg yulinfangjian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "It was like instinct—I picked up the sad bear and unzipped the zipper on his back."
    "Inside was a ticket stub, tucked away."
    $ set_avatar("chuhebai","jingya")
    voice CHB_508
    Chuhebai "Train ticket... Bailuzhou... to Bailuzhou North?"
    scene CG07 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "By the time I looked up, I was already standing at the street corner."
    "People came and went, the streetlights swayed, and the girl in front of me, hugging a little bear, sat waiting beneath the sign of the already-closed aquarium."
    "The incandescent light slanted down from overhead, cutting her off from the outside and leaving the two in separate worlds."
    voice CHB_kid_183
    XiaoChuhebai "Yulin."
    "And I... that Hebai I had never met, stepped into that world."
    voice CHB_kid_184
    XiaoChuhebai "Want to go find your daddy?"
    "I held up the ticket."
    voice CHB_kid_185
    XiaoChuhebai "I'll take you there."
    "I successfully stepped into her world."
    voice YL_kid_032
    XiaoYulin "……"
    voice YL_kid_033
    XiaoYulin "...You lied to me."
    voice YL_kid_034
    XiaoYulin "This ticket only goes as far as Bailuzhou North. My daddy... he's somewhere far, far away."
    voice CHB_kid_186
    XiaoChuhebai "I ran away too, and I didn't have much cash on me when I left home."
    voice YL_kid_035
    XiaoYulin "Then we still can't go anywhere, can we?"
    voice CHB_kid_187
    XiaoChuhebai "But!"
    "I held the ticket up in front of Yulin."
    voice CHB_kid_188
    XiaoChuhebai "As long as we have this ticket, we can get into the station and get on the train."
    voice YL_kid_036
    XiaoYulin "Then what?"
    voice CHB_kid_189
    XiaoChuhebai "We'll go as far as we can, until we find your daddy."
    voice YL_kid_037
    XiaoYulin "Such a reckless plan..."
    voice CHB_kid_190
    XiaoChuhebai "Or you could just come home with me."
    voice CHB_kid_191
    XiaoChuhebai "If you wait here, your daddy won't come, no matter how long you wait. And I believe in action more than imagination."
    "As I said that, I placed the ticket in Yulin's hand."
    voice CHB_kid_192
    XiaoChuhebai "Go, or don't go. Your choice."
    "At that point, the scene before my eyes froze."
    scene bg yulinfangjian onlayer background with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_509
    Chuhebai "...The Lamplighter?"
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_327
    Diandengren "You could've just eaten and gotten some rest. Instead, you're still being so stubborn."
    voice DDR_328
    Diandengren "And now you should understand what I meant, right? She understands everything."
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_329
    Diandengren "She keeps fooling herself like that, and she doesn't even have the courage to prove it."
    voice DDR_330
    Diandengren "She puts on a pitiful act, hoping someone will take pity on her."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_510
    Chuhebai "No, that's not what I'm curious about."
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_331
    Diandengren "Then what are you curious about?"
    $ hide_avatar_temporarily()
    "I thought it over, and ended up voicing my doubts."
    $ set_avatar("chuhebai","sikao")
    voice CHB_511
    Chuhebai "It seems I'm... not so unfamiliar with the outside world after all."
    show yuxin ce_jingya onlayer role with dissolve
    $ set_avatar("yuxin","ce_jingya")
    voice DDR_332
    Diandengren "Unfamiliar?"
    $ hide_avatar_temporarily()
    "The Lamplighter looked at me."
    $ set_avatar("chuhebai","sikao")
    voice CHB_512
    Chuhebai "In theory, because I was weak and sickly and all, my family would never let me step outside the mansion—"
    $ hide_avatar_temporarily()
    "At that, I shook my head."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_513
    Chuhebai "I may be exaggerating a little, but at least I definitely couldn't get out of Bailuzhou."
    show yuxin sikao onlayer role with dissolve
    $ set_avatar("yuxin","sikao")
    voice DDR_333
    Diandengren "After all, you really are a proper young lady."
    $ set_avatar("chuhebai","sikao")
    voice CHB_514
    Chuhebai "So, here's the question."
    voice CHB_515
    Chuhebai "How did I know that taking a train meant buying a ticket—how to buy one, where to buy one, and how to work out the direction and route?"
    voice CHB_516
    Chuhebai "And I even knew how to print out the ticket—even details like how you can board first and buy the ticket afterward."
    $ hide_avatar_temporarily()
    "At that point, I took a deep breath."
    $ set_avatar("chuhebai","yansu")
    voice CHB_517
    Chuhebai "How did I know?"
    show yuxin ce_huangzhang onlayer role with dissolve
    $ set_avatar("yuxin","ce_huangzhang")
    voice DDR_334
    Diandengren "Maybe—"
    $ hide_avatar_temporarily()
    "The Lamplighter looked at me, something flickering in his eyes."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_335
    Diandengren "Did you look it up yourself? You've always been proactive, and besides, you had plenty of time to waste on the computer."
    voice DDR_336
    Diandengren "That was what you'd always wanted back then—to escape this lifeless place."
    $ set_avatar("chuhebai","yansu")
    voice CHB_518
    Chuhebai "But the details... Like I said, that whole string of actions involved far too many everyday details."
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_337
    Diandengren "Now, if you went abroad on your own and had a computer, you could look it all up yourself—no need to overthink it."
    $ set_avatar("chuhebai","yansu")
    voice CHB_519
    Chuhebai "No, that's me now. But me back then... Do you know what it means to never set foot outside?"
    voice CHB_520
    Chuhebai "I was in a state where I didn't even have common sense, you understand? I'm someone with common sense now, but back then I couldn't have been!"
    voice CHB_521
    Chuhebai "Back then, I didn't know what a turnstile was on the subway, didn't know what money was when buying things, and if I got hungry I'd—"
    scene bg yulinfangjian_huiyi onlayer background
    play music bgm_yuxin
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_338
    Diandengren "If you're hungry, would you like to try this?"
    voice DDR_339
    Diandengren "Dumplings I brought from home—my sister made them. She's a dummy, but she's amazing at making dumplings!"
    hide yuxin onlayer role
    scene bg yulinfangjian onlayer background
    $ set_avatar("chuhebai","huangzhang")
    Chuhebai "……"
    voice CHB_522
    Chuhebai "Lampl... Lamplighter."
    $ hide_avatar_temporarily()
    "The Lamplighter stood up, his back to me."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_523
    Chuhebai "You... do you have a sister?"
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    Diandengren "……"
    voice DDR_341
    Diandengren "Don't say silly things like that."
    voice DDR_342
    Diandengren "You're not the only one with that wish."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "The Lamplighter said, then walked forward and vanished into the darkness beyond the door."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_524
    Chuhebai "Lamplighter!"
    play sound "audio/effect/kaimensheng.mp3"
    $ hide_avatar_temporarily()
    "I pulled open the door too."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_525
    Chuhebai "Lampl—"
    scene bg white onlayer background
    play sound "audio/effect/huoche.mp3"
    $ hide_avatar_temporarily()
    "Boom!!"
    "As I pulled the door open, the first thing I heard was the screech of brakes."
    "A blinding light, and violent shaking."
    scene bg huochexiang_huiyi onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    show yulin you_jingya at stand_right onlayer role with dissolve
    $ set_avatar("yulin","you_jingya")
    voice YL_kid_038
    XiaoYulin "Hebai? You're back?!"
    $ hide_avatar_temporarily()
    "This is... a train? We're on a train?"
    $ set_avatar("yulin","you_jingya")
    voice YL_kid_039
    XiaoYulin "Did you find something to eat?"
    show chuhebai you_miyanxiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_193
    XiaoChuhebai "Mm. We were right to save our money and buy food instead of tickets."
    $ hide_avatar_temporarily()
    "As I spoke, I counted the items in the plastic bag."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_194
    XiaoChuhebai "These are saltines, this is chocolate, and these are cola and sugar water."
    show yulin you_minzui onlayer role with dissolve
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_040
    XiaoYulin "Is there... anything hot?"
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_195
    XiaoChuhebai "The boiler room is near the crew quarters, so we can fetch hot water ourselves—though it'd be easy to draw attention."
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_041
    XiaoYulin "But it's all sweet or salty stuff..."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_196
    XiaoChuhebai "Sweet stuff replenishes energy, salty stuff replenishes salt."
    $ hide_avatar_temporarily()
    "I gave a wry smile at that."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_197
    XiaoChuhebai "The human body is actually more miraculous than you or I imagine."
    voice CHB_kid_198
    XiaoChuhebai "On one hand, I was told I had to undergo treatment every three days just to stay alive—and even then, I wouldn't live past five years."
    voice CHB_kid_199
    XiaoChuhebai "On the other hand, as long as a person regularly takes in sugar, water, and various trace elements, they can maintain their vital signs for a long time."
    voice CHB_kid_200
    XiaoChuhebai "We're running away from home right now. Running away—you know what I mean?"
    voice CHB_kid_201
    XiaoChuhebai "It might be a little uncomfortable, but if we want to get as far away as possible... this is the only way for now."
    show yulin you_ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","you_ce_yansu")
    voice YL_kid_042
    XiaoYulin "Hebai..."
    $ hide_avatar_temporarily()
    "Yulin thought for a moment, then took a bite of a cracker."
    $ set_avatar("yulin","you_ce_yansu")
    voice YL_kid_043
    XiaoYulin "Why would you go this far... why would you..."
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_202
    XiaoChuhebai "Not me—you. You're the one who decided to go this far."
    show yulin you_ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","you_ce_minzui")
    voice YL_kid_044
    XiaoYulin "But..."
    $ hide_avatar_temporarily()
    "Yulin froze."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_203
    XiaoChuhebai "Even though I'd long been prepared to go far away, the one who made the final decision was you."
    voice CHB_kid_204
    XiaoChuhebai "If we want to stop, all you have to do is go to the attendant, give your name and phone number, and Sister Wu and the others will come pick us up right away."
    voice CHB_kid_205
    XiaoChuhebai "Should we do that?"
    show yulin you_minzui onlayer role with dissolve
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_045
    XiaoYulin "I..."
    voice YL_kid_046
    XiaoYulin "……"
    $ hide_avatar_temporarily()
    "Yulin seemed to want to say something, but in the end she looked down."
    hide chuhebai onlayer role with dissolve
    hide yulin onlayer role with dissolve
    play sound "audio/effect/huoche.mp3"
    $ hide_avatar_temporarily()
    "Screech!"
    scene bg yewan onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The train drew out a long, lingering note as it entered the tunnel, and the whole carriage went dark, then lit up again."
    "By now it was the dead of night. Starlight spilled across the carriage, coating the ends of Yulin's hair in a quicksilver sheen."
    scene CG08_01 onlayer background with dissolve
    voice YL_kid_047
    XiaoYulin "You're picking on me."
    voice CHB_kid_206
    XiaoChuhebai "...Picking on you?"
    "Tears glistened at the corners of her eyes."
    voice YL_kid_048
    XiaoYulin "You're always picking on me... always saying strange things."
    voice YL_kid_049
    XiaoYulin "If only... if you'd just said nothing. If only... if you'd just left me alone."
    XiaoChuhebai "……"
    "Hearing that, I was a little taken aback."
    voice CHB_kid_207
    XiaoChuhebai "I can't."
    "But in the end, I shook my head."
    voice CHB_kid_208
    XiaoChuhebai "Because you clearly looked so lonely."
    voice YL_kid_050
    XiaoYulin "If you don't like it, just don't look."
    voice YL_kid_051
    XiaoYulin "There are so many lonely people in the world... I'm not the loneliest one."
    voice YL_kid_052
    XiaoYulin "Or is it that you can't stand it when someone's lonely? If so, you're pretty lonely yourself."
    voice CHB_kid_209
    XiaoChuhebai "The world, huh..."
    scene bg yueliang onlayer background with dissolve
    "I watched the scenery streak past outside the window, then looked up at the moon in the sky."
    "It hung high in the sky, lighting up everyone."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_210
    XiaoChuhebai "...I thought only the moon over Bailuzhou was blue."
    $ set_avatar("yulin","you_ce_jingya")
    voice YL_kid_053
    XiaoYulin "Hebai?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_211
    XiaoChuhebai "It's nothing. I was just wondering how big this world really is."
    voice CHB_kid_212
    XiaoChuhebai "As for me, until now I'd never once left Bailuzhou."
    $ hide_avatar_temporarily()
    "At that, I gave a wistful smile."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_213
    XiaoChuhebai "I couldn't even leave that house most of the time."
    voice CHB_kid_214
    XiaoChuhebai "And that was my world."
    voice CHB_kid_215
    XiaoChuhebai "I knew I was dying, and they knew, and they knew that I knew."
    voice CHB_kid_216
    XiaoChuhebai "But whenever I tried to talk about death, they'd always look at me with such sad, sad expressions."
    voice CHB_kid_217
    XiaoChuhebai "And then they'd ask me, 'It's cold out—do you want another layer?' or 'Do you want some sesame rice balls? They're really sweet.'"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_218
    XiaoChuhebai "But I don't want to talk about sesame rice balls... I just want to talk about death."
    voice CHB_kid_219
    XiaoChuhebai "Just then, you came, stood before my gravestone, and walked into my world."
    $ set_avatar("yulin","you_beishang")
    voice YL_kid_054
    XiaoYulin "I... death... isn't good..."
    $ hide_avatar_temporarily()
    "Yulin looked a little at a loss."
    scene CG08_01 onlayer background with dissolve
    voice CHB_kid_220
    XiaoChuhebai "It isn't good... but it's inevitable."
    voice CHB_kid_221
    XiaoChuhebai "And before it arrives, only my world keeps me company."
    voice CHB_kid_222
    XiaoChuhebai "Yes, there are ten thousand, a hundred thousand, a million, ten million, hundreds of millions of lonely people in this world—but I can't see a single one."
    voice CHB_kid_223
    XiaoChuhebai "Only you are in my world."
    voice CHB_kid_224
    XiaoChuhebai "Only you are my world."
    voice YL_kid_055
    XiaoYulin "Hebai..."
    voice CHB_kid_225
    XiaoChuhebai "I know what's in my world. I want to know what my world is thinking."
    voice CHB_kid_226
    XiaoChuhebai "Only then, after I die and go to another world, can I say with a clear conscience that I have no regrets in this world."
    voice CHB_kid_227
    XiaoChuhebai "All there is is nostalgia. Only nostalgia remains."
    scene bg yueliang onlayer background with dissolve
    "The moon scattered its sorrow impartially across the earth, and I was speeding across that same earth by train."
    "How beautiful..."
    "I just kept watching the sky, telling my own story."
    "Like a polar bear holed up in a refrigerator, packing its bags while talking about its upcoming trip to the moon."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_228
    XiaoChuhebai "And your little sister too—"
    play sound "audio/effect/kaisuo.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    "Before the words had even settled, the world was as if someone had flipped the switch—the view outside the window froze in an instant."
    $ set_avatar("chuhebai","jingya")
    voice CHB_526
    Chuhebai "...Lamplighter?"
    scene bg huochexiang onlayer background with dissolve
    play music bgm_yuxin fadein 1.0
    $ hide_avatar_temporarily()
    "I immediately realized who it was, turned around, and there was the Lamplighter, standing at the far end of the car with her hands behind her back, watching me."
    "Once she noticed me looking, she came swaying all the way through the car."
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_343
    Diandengren "You know, I've never liked Yulin."
    voice DDR_344
    Diandengren "But sometimes, you're even harder for me to figure out."
    voice DDR_345
    Diandengren "Back then, you felt more insubstantial than mysterious."
    voice DDR_346
    Diandengren "Like you might vanish at any moment. That insubstantiality is frightening—genuinely frightening."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_347
    Diandengren "You treat life and death far too lightly, Hebai. Really far too lightly."
    voice DDR_348
    Diandengren "Even now, it's the same."
    $ set_avatar("chuhebai","sikao")
    voice CHB_527
    Chuhebai "You mean choosing to come back?"
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_349
    Diandengren "I mean your reason for coming back—you knew what might happen, and still chose to return."
    $ hide_avatar_temporarily()
    "At that, the Lamplighter paused."
    show yuxin ce_jingya onlayer role with dissolve
    $ set_avatar("yuxin","ce_jingya")
    voice DDR_350
    Diandengren "You're not expecting something good to still happen after you know everything, are you?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_528
    Chuhebai "Or you could just tell me what I was like before?"
    $ hide_avatar_temporarily()
    "I suddenly had a strange thought."
    $ set_avatar("chuhebai","sikao")
    voice CHB_529
    Chuhebai "If you'd just laid the facts out in front of me, maybe I wouldn't have had to go to all this trouble."
    show yuxin sikao onlayer role with dissolve
    $ set_avatar("yuxin","sikao")
    voice DDR_351
    Diandengren "……"
    $ hide_avatar_temporarily()
    "At those words, a subtle flicker crossed the Lamplighter's face."
    show yuxin ce_nanguo onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_352
    Diandengren "Hebai... she was the kindest person I've ever met, and the one who tugged at my heartstrings the most."
    voice DDR_353
    Diandengren "She was like a late-summer sunset—all that splendor and brightness was a grand farewell."
    $ hide_avatar_temporarily()
    "As she spoke, the Lamplighter tilted her head, as if turning something over in her mind."
    show yuxin ce_sikao onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_354
    Diandengren "You'll stay by my side, won't you?"
    $ hide_avatar_temporarily()
    "Her tone held more inquiry and probing than unease."
    "And probing itself was a sign of uncertainty."
    $ set_avatar("chuhebai","jingya")
    voice CHB_530
    Chuhebai "Why ask that?"
    $ hide_avatar_temporarily()
    "I suddenly felt uneasy."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_531
    Chuhebai "You said you'd light up the darkness for me."
    show yuxin nanguo onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_355
    Diandengren "Yes—provided you still need me."
    $ hide_avatar_temporarily()
    "The Lamplighter gave a wry smile and raised her hand."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_532
    Chuhebai "What are you doing—"
    play sound "audio/effect/ShanBaZhang.mp3"
    $ hide_avatar_temporarily()
    "Snap!"
    $ hide_avatar_temporarily()
    "She brought her palms together, and the scene before my eyes instantly began to warp."
    hide yuxin onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_356
    Diandengren "—Keep witnessing this dream."
    play sound "audio/effect/huoche.mp3"
    $ hide_avatar_temporarily()
    "Zzzt!"
    scene bg black onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Before the words had even faded, the world plunged into darkness as though we'd entered a tunnel."
    pause 2.0
    play sound "audio/effect/huoche.mp3"
    $ hide_avatar_temporarily()
    "Zzzt!"
    scene CG08_01 onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    "And when the world lit up again with a rumble, the sky regained its fresh, youthful blue."
    voice YL_kid_056
    XiaoYulin "Daddy..."
    "With a soft breath, I felt the weight on my shoulder again."
    "Yulin had just woken up leaning on my shoulder, and she lifted her head, tears still glimmering at the corners of her eyes."
    "And she looked up for quite a while before it dawned on her."
    voice YL_kid_057
    XiaoYulin "...Hebai?"
    voice CHB_kid_229
    XiaoChuhebai "Did you dream about Uncle Yu?"
    voice YL_kid_058
    XiaoYulin "Mm..."
    "Yulin hesitated, then nodded."
    voice YL_kid_059
    XiaoYulin "Back before Daddy became the vice dean, we'd... take train trips every now and then."
    voice CHB_kid_230
    XiaoChuhebai "Like now?"
    voice YL_kid_060
    XiaoYulin "Yes... and no..."
    "Yulin and I looked out the window together."
    voice YL_kid_061
    XiaoYulin "Back then, the train had soft seats and beds, and if we got hungry, we could go to the dining car for something tasty."
    voice YL_kid_062
    XiaoYulin "Even if we woke up in the middle of the night, there were tons and tons of treats—cookies and cake, chips and chocolate."
    "At that, Yulin lowered her head and was lost in thought for a moment."
    voice YL_kid_063
    XiaoYulin "Where... are we going?"
    voice CHB_kid_231
    XiaoChuhebai "If you mean purely in geographical terms, this train is headed north."
    voice CHB_kid_232
    XiaoChuhebai "If we head far enough north, we'll reach the newly built industrial park."
    voice YL_kid_064
    XiaoYulin "And then?"
    voice CHB_kid_233
    XiaoChuhebai "Then, if we're lucky, we might be able to find your father."
    voice YL_kid_065
    XiaoYulin "……"
    voice YL_kid_066
    XiaoYulin "...Maybe?"
    "Yulin looked a little incredulous."
    voice CHB_kid_234
    XiaoChuhebai "If we can't find Uncle Yu, you won't come out?"
    voice CHB_kid_235
    XiaoChuhebai "Even though tonight's moon is so beautiful?"
    voice YL_kid_067
    XiaoYulin "I..."
    "Yulin seemed to want to stress something, but after opening her mouth, she calmed down again."
    voice YL_kid_068
    XiaoYulin "I... that's not it, at least... that's not the reason."
    voice CHB_kid_236
    XiaoChuhebai "Reasons, huh..."
    voice CHB_kid_237
    XiaoChuhebai "There are so many things we don't do—not because we don't like them, but because there's no reason."
    voice CHB_kid_238
    XiaoChuhebai "In that respect, we're all trapped by reasons."
    voice YL_kid_069
    XiaoYulin "But if I can't see Daddy, shouldn't I be sad?"
    voice YL_kid_070
    XiaoYulin "You... are leaving soon, aren't you sad?"
    voice CHB_kid_239
    XiaoChuhebai "Sad, yeah."
    "I finished, then paused for a moment."
    voice CHB_kid_240
    XiaoChuhebai "But it can't be helped."
    "Yulin lowered her head."
    voice CHB_kid_241
    XiaoChuhebai "But we can still sit on the train like this and look at that blue moon together."
    voice YL_kid_071
    XiaoYulin "Is that enough?"
    "Yulin was still a little hesitant."
    voice CHB_kid_242
    XiaoChuhebai "That's enough, then."
    "My voice sounded unusually calm."
    play sound "audio/effect/huoche.mp3"
    "Screech!"
    scene bg black onlayer background with dissolve
    "With a violent jolt, the world plunged into darkness again."
    "And when the world lit up again, I was leaning against the windowsill."
    scene CG08_02 onlayer background with dissolve
    voice YL_kid_072
    XiaoYulin "Is this... really okay?"
    "Yulin was pressing an ice pop against my head, her face tight with worry. From the corner of my eye, I could tell it was the cheapest mung-bean kind—the five-mao-a-stick sort."
    voice CHB_kid_243
    XiaoChuhebai "A little better... Cough, cough. Sorry, did I... scare you?"
    voice YL_kid_073
    XiaoYulin "Are you really all right?"
    voice YL_kid_074
    XiaoYulin "I'll borrow a phone and call Sister Wu... Let's go to the hospital and get you treated..."
    voice CHB_kid_244
    XiaoChuhebai "The hospital... Cough. Of all places... it's the one I hate most..."
    voice CHB_kid_245
    XiaoChuhebai "And... you... only now... started caring... about... me...?"
    voice CHB_kid_246
    XiaoChuhebai "You could've... just left me alone..."
    voice YL_kid_075
    XiaoYulin "Hebai!"
    voice CHB_kid_247
    XiaoChuhebai "It's fine... it's fine. Just kidding."
    voice CHB_kid_248
    XiaoChuhebai "I just wanted... to pay you back... in your own coin."
    voice YL_kid_076
    XiaoYulin "Is now the time to say that?! Your forehead... is so hot."
    voice CHB_kid_249
    XiaoChuhebai "It's just... an old problem of mine."
    voice CHB_kid_250
    XiaoChuhebai "By daybreak... I'll be fine."
    voice YL_kid_077
    XiaoYulin "Really?"
    voice CHB_kid_251
    XiaoChuhebai "At least... I believe it'll turn out that way..."
    play sound "audio/effect/huoche.mp3"
    "Screech!"
    scene bg black onlayer background with dissolve
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_078
    XiaoYulin "Hebai!! Hebai!!"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_252
    XiaoChuhebai "Has... daybreak come?"
    $ hide_avatar_temporarily()
    "All I could feel was how heavy my head was."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_079
    XiaoYulin "It's not dawn yet... but... your lips are so pale."
    voice YL_kid_080
    XiaoYulin "Just now, I called and called, but I couldn't wake you, so I... told the train attendant."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_253
    XiaoChuhebai "You told them...?"
    $ hide_avatar_temporarily()
    "There was an inexplicable note of disappointment in my voice."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_254
    XiaoChuhebai "It was such a good dream... with a train bento... and... more snacks than I could eat."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_081
    XiaoYulin "Now's not the time to think about that. Now... I... right now, you're what matters most."
    voice YL_kid_082
    XiaoYulin "The attendant said they've already contacted the Chu family, and Sister Wu said she'll come pick you up."
    voice YL_kid_083
    XiaoYulin "Until then, if you need anything, just tell me. I... I don't know what to do, but you do."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_255
    XiaoChuhebai "Mm..."
    voice CHB_kid_256
    XiaoChuhebai "Where's our... next stop?"
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_084
    XiaoYulin "The next stop? Moon Hill."
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_257
    XiaoChuhebai "That's the farthest yet... but there's still two hundred kilometers to go..."
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_085
    XiaoYulin "Two hundred kilometers...?"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_258
    XiaoChuhebai "Maybe I can see your dad without even going those two hundred kilometers."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_086
    XiaoYulin "Hebai!!!"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_259
    XiaoChuhebai "I was j-joking. Cough. Cough, cough... I've always wanted to crack... a joke like that."
    voice CHB_kid_260
    XiaoChuhebai "Now... is when it's funniest."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_087
    XiaoYulin "Is now really the time for that?!?!"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_261
    XiaoChuhebai "Yulin..."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_088
    XiaoYulin "Please don't keep saying that, okay?! Please don't scare me like that, okay?! You..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_262
    XiaoChuhebai "No... I just wanted to ask if you'd take me outside to sit for a bit."
    voice CHB_kid_263
    XiaoChuhebai "If... cough, cough... if I'm not mistaken, outside there should be wide stretches of grass and a sea breeze."
    voice CHB_kid_264
    XiaoChuhebai "Can you... take me outside?"
    $ set_avatar("yulin","you_ce_minzui")
    voice YL_kid_089
    XiaoYulin "But the wind's really strong..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_265
    XiaoChuhebai "It won't blow me away."
    scene bg huochexiang_huiyi onlayer background with dissolve
    $ hide_avatar_temporarily()
    "With that, I smiled and tried to stand up."
    show yulin you_ce_minzui at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","you_ce_minzui")
    voice YL_kid_090
    XiaoYulin "Hebai?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_266
    XiaoChuhebai "I'm fine, I'm fine..."
    $ hide_avatar_temporarily()
    "I swayed, but in the end I managed to steady myself."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_267
    XiaoChuhebai "I've tried it many times. It won't... blow me away..."
    voice CHB_kid_268
    XiaoChuhebai "I'm tougher... than you all... imagine."
    voice CHB_kid_269
    XiaoChuhebai "Let's go out together."
    show yulin you_minzui onlayer role with dissolve
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_091
    XiaoYulin "But..."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_270
    XiaoChuhebai "Do you want to see Uncle Yu?"
    $ hide_avatar_temporarily()
    "As she said it, Yulin's voice noticeably wavered."
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_271
    XiaoChuhebai "Even so... we won't get to see him anyway..."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_272
    XiaoChuhebai "But do you want... the journey to see him—cough, cough—to end right here in the train car?"
    voice CHB_kid_273
    XiaoChuhebai "Even if we can't see him..."
    $ hide_avatar_temporarily()
    "I said, smiling."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_274
    XiaoChuhebai "But at least we can still have the moon."
    show yulin you_beishang onlayer role with dissolve
    $ set_avatar("yulin","you_beishang")
    voice YL_kid_092
    XiaoYulin "I have no idea what you're talking about..."
    play music "audio/effect/huoche.mp3"
    $ hide_avatar_temporarily()
    "Screech!"
    hide yulin onlayer role with dissolve
    "The train came to a stop with a tremendous racket, and the wind outside the window carried the scent of green grass."
    scene fj 25 onlayer background with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_275
    XiaoChuhebai "If you don't understand... that's fine too. I just sometimes feel..."
    voice CHB_kid_276
    XiaoChuhebai "We can't... choose what we lose... but we can choose... what we want to hold on to."
    $ hide_avatar_temporarily()
    "As I spoke, I held out my hand to Yulin."
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_277
    XiaoChuhebai "Will you come with me?"
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_093
    XiaoYulin "Mm..."
    scene fj 26 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Yulin hesitated a little, but she nodded and took the hand I held out."
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene CG09 onlayer background with dissolve
    play music bgm_huiyi fadein 1.0
    window show
    $ quick_menu = True
    "The world outside was a world of green grass and moonlight."
    "And I sat on the grass, chatting idly with Yulin."
    voice YL_kid_094
    XiaoYulin "Are you really... okay?"
    "Maybe it's the grass, the sea breeze, and the moon? I feel better and better—even better than before."
    voice CHB_kid_278
    XiaoChuhebai "Sister Wu knows what I'm thinking."
    voice CHB_kid_279
    XiaoChuhebai "In this world now, there are only two people. Only you and me."
    "At that, I let out a soft sigh."
    voice CHB_kid_280
    XiaoChuhebai "Lin, after all this, can you tell me why you came to this place?"
    voice YL_kid_095
    XiaoYulin "Me? I just let you pull me along... and... before I knew it... I agreed..."
    voice CHB_kid_281
    XiaoChuhebai "Do you really think... I can take you to see Uncle Yu?"
    "My words sounded like I was mocking myself."
    voice CHB_kid_282
    XiaoChuhebai "With this half-dead body of mine?"
    voice CHB_kid_283
    XiaoChuhebai "Or are you expecting something else?"
    voice YL_kid_096
    XiaoYulin "I... I don't know..."
    voice CHB_kid_284
    XiaoChuhebai "Then don't come with me... silly girl..."
    "As I said it, I leaned my head on Yulin's shoulder to let my already overburdened neck rest a while."
    voice CHB_kid_285
    XiaoChuhebai "There are probably more people who'd trick you in Uncle Yu's name than stars we can see."
    voice CHB_kid_286
    XiaoChuhebai "And most of them... are people like me, with less-than-pure motives."
    voice YL_kid_097
    XiaoYulin "Then what about you?"
    "Yulin, who had been at a loss the whole time, finally spoke up."
    voice YL_kid_098
    XiaoYulin "Why are you doing this?"
    voice CHB_kid_287
    XiaoChuhebai "Because I want to go on a trip with you."
    voice YL_kid_099
    XiaoYulin "A trip? Like this?"
    voice CHB_kid_288
    XiaoChuhebai "Anywhere's fine, anywhere at all, as long as it's as far away as possible."
    voice CHB_kid_289
    XiaoChuhebai "Wherever we go... we'll see new sights and make new memories. "
    voice YL_kid_100
    XiaoYulin "Memories... are they really that important to you?"
    voice CHB_kid_290
    XiaoChuhebai "Memories are more important than anything."
    "I stressed it."
    "My head was hot, the moon was cold, and Yulin was beside me."
    voice CHB_kid_291
    XiaoChuhebai "Just like when you miss Uncle Yu, you remember the boxed lunches and snacks on the train."
    voice CHB_kid_292
    XiaoChuhebai "Some people, some things—in the end, you can't hold on to a single one."
    voice CHB_kid_293
    XiaoChuhebai "But in the end, they become memories—in the end, memories are all that remain."
    voice CHB_kid_294
    XiaoChuhebai "And only memories, years later, will cross the dust and sunlight to touch your cheek and warm you."
    voice CHB_kid_295
    XiaoChuhebai "In that sense, Uncle Yu was a good dad."
    voice CHB_kid_296
    XiaoChuhebai "Even if he's gone, he left those warm memories with you, so you still have something to lean on through the long years."
    voice CHB_kid_297
    XiaoChuhebai "Even if he's gone, you can spend the rest of your life revisiting that memory again and again, sharing it with others."
    voice YL_kid_101
    XiaoYulin "But I miss him—I want to see him..."
    voice CHB_kid_298
    XiaoChuhebai "You'll see him in the end. Even if not on this trip, there'll be a next time, and one after that."
    voice CHB_kid_299
    XiaoChuhebai "When you meet him, do you want to tell him that you'll have so many, many memories to share with him?"
    voice CHB_kid_300
    XiaoChuhebai "Tell him you saw the ocean and the blue moon, and at last felt the green wind blowing across the endless sea of grass."
    voice CHB_kid_301
    XiaoChuhebai "Or do you want to tell him that I was just sitting around in my room, thinking only of you, right up until now?"
    voice YL_kid_102
    XiaoYulin "……"
    voice YL_kid_103
    XiaoYulin "...Hebai."
    "At that, Yulin's voice trembled a little."
    voice CHB_kid_302
    XiaoChuhebai "Mm."
    "I just felt my eyelids growing heavier, starting to droop despite myself."
    voice YL_kid_104
    XiaoYulin "You said just now—that you came out with me to make memories too?"
    voice CHB_kid_302
    XiaoChuhebai "Mm."
    "Now, even speaking was starting to take effort."
    voice CHB_kid_303
    XiaoChuhebai "I think... it should... be a beautiful memory, right?"
    voice YL_kid_105
    XiaoYulin "No, I mean... you... will you leave too?"
    XiaoChuhebai "……"
    voice CHB_kid_304
    XiaoChuhebai "It's nothing."
    "I could only manage a bitter smile."
    voice CHB_kid_305
    XiaoChuhebai "It's just... the bird has flown out of her cage, that's all."
    play music "audio/effect/ErMing.mp3"
    "Buzz buzz buzz!"
    "The ground trembled slightly, but the sound in my ears grew fainter and fainter."
    scene bg black onlayer background with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_306
    XiaoChuhebai "We... one day... will meet again..."
    voice CHB_kid_307
    XiaoChuhebai "Even if... it's... on the moon."
    $ set_avatar("yulin","you_huangzhang")
    voice YL_kid_106
    XiaoYulin "Hebai!!?!! Hebai!!"
    stop music
    $ hide_avatar_temporarily()
    "At last, the sounds of the outside world slowly sank into silence."
    $ set_avatar("yulin","you_beishang")
    voice YL_kid_107
    XiaoYulin "Sister Wu, Hebai, she—"
    $ hide_avatar_temporarily()
    "After that, I couldn't hear anything clearly anymore."

    #于琳线
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene yulinxian onlayer background with dissolve
    $ renpy.pause(104,hard  = True)
    scene black onlayer background
    pause 2.0
    play music bgm_yisheng fadein 1.0
    $ quick_menu = True
    window show

    $ set_avatar("yuxin","you_duzui")
    voice DDR_357
    Diandengren "So I warned her, you know. You know what she's like."
    $ hide_avatar_temporarily()
    "When consciousness returned, I found myself wrapped in that sandalwood scent once more."
    $ grant_achievement_once("ACHIEVEMENT_9")
    $ set_avatar("yuxin","duzui")
    voice DDR_358
    Diandengren "No matter how I warned her, she'd either take a step forward, or hesitate and then take one anyway."
    $ hide_avatar_temporarily()
    "I could dimly hear people arguing."
    $ set_avatar("yisheng","yisheng")
    voice Doc_098
    Yisheng "Then let's change tactics. Threaten her."
    voice Doc_099
    Yisheng "No, it's not really a threat. If her physical condition keeps going like this, what happened back then could happen again at any moment."
    $ hide_avatar_temporarily()
    "I wanted to say something, but there was no strength left in my body."
    "All I could do was keep listening to the two of them."
    $ set_avatar("yuxin","sikao")
    voice DDR_359
    Diandengren "I think the threat you gave before was already enough... at least, I can't see any way to up the ante."
    voice DDR_360
    Diandengren "Otherwise, we could try a different angle?"
    voice DDR_361
    Diandengren "If she needs the truth, then we give her a truth?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_100
    Yisheng "Will that work? Both Old Yu's and Heyu's plans failed."
    $ set_avatar("yuxin","duzui")
    voice DDR_362
    Diandengren "The two of them really were a bit too shallow, honestly. It's fine—next I'll try showing her those things."
    $ set_avatar("yisheng","yisheng")
    voice Doc_101
    Yisheng "How is that any different from just telling her the whole truth?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_363
    Diandengren "It's different... At least, until the final moment, everything is beautiful."
    voice DDR_364
    Diandengren "After all..."
    $ hide_avatar_temporarily()
    "The Lamplighter seemed to shoot me a glance, then stood up and leaned close to the doctor's ear."
    "I don't know if it was exhaustion, but a great wave of drowsiness washed over me and I slipped into a dream."
    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    play sound "audio/effect/chibinggan.mp3"
    "Crack."
    "I heard a faint, crisp sound inside the dream."
    "It was so faint, almost inaudible, yet, like some kind of spell, it tore a huge rift in reality."
    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yisheng fadein 1.0
    "When I came to my senses, I was back in the counseling room inside the dream."
    "But the counseling room was empty now—no Lamplighter, no therapist."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_533
    Chuhebai "Is anyone there??"
    $ hide_avatar_temporarily()
    "No one answered."
    play sound "audio/effect/huoyan.ogg" loop
    "Crackle."
    $ hide_avatar_temporarily()
    "Only the fire in the hearth still burned, its flames patiently licking the red bricks—"
    $ set_avatar("chuhebai","jingya")
    voice CHB_534
    Chuhebai "...Huh?"
    voice CHB_535
    Chuhebai "...Brick wall??"
    play sound "audio/effect/miehuo.mp3"
    $ hide_avatar_temporarily()
    "I hurriedly fetched a drink from the Lamplighter's table and splashed it over the fire."
    scene fj 27 onlayer background with dissolve
    "The red flames receded, revealing a faintly visible bluish-white iron door behind them."
    "And the doorknob, burned to charcoal."
    play sound "audio/effect/kaimensheng.mp3"
    "Crack!"
    "Something in the dream had cracked. The sound was faint, but reality split open along with it."
    scene bg bingfang_huiyi onlayer background with dissolve
    "The door opened at the sound. Behind it lay the hospital—"
    "Mottled walls, flickering incandescent bulbs, public-health posters."
    "Strange, yet familiar."
    "I was born here, and I died here."
    show yuxin weixiao at stand_middle onlayer role with dissolve
    play music bgm_yuxin fadein 1.0
    $ set_avatar("yuxin","weixiao")
    voice DDR_365
    Diandengren "He went back to the fox."
    voice DDR_366
    Diandengren "'Goodbye,' said the little prince."
    voice DDR_367
    Diandengren "'Goodbye,' the fox said."
    voice DDR_368
    Diandengren "Here is my secret. It's very simple: only with the heart can one see clearly. What is essential is invisible to the eye."
    $ hide_avatar_temporarily()
    "I... or someone who looked very much like me, was lying in bed at that moment."
    "The Lamplighter... or someone who looked very much like him, was sitting at the bedside, leafing through the book in his hands."
    $ set_avatar("yuxin","weixiao")
    voice DDR_369
    Diandengren "'What is essential is invisible to the eye.' The little prince repeated the words so he could keep them in his heart. "
    $ hide_avatar_temporarily()
    "Hearing my footsteps, she snapped the book shut and then looked at me."
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_370
    Diandengren "Do you still remember me?"
    $ hide_avatar_temporarily()
    "Her voice was so faint, yet in my ears it landed like a thunderclap."
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_536
    Chuhebai "I..."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_371
    Diandengren "Do you still remember me?"
    $ hide_avatar_temporarily()
    "I tried to speak, but no words came out."
    hide yuxin onlayer role with dissolve
    pause 2.0
    scene bg qingtian onlayer background with dissolve
    pause 2.0
    scene bg bingfang_huiyi onlayer background with dissolve
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_372
    Diandengren "How're you feeling today? Wanna go out and play?"
    voice DDR_373
    Diandengren "How about we just tell some fairy tales today?"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_308
    XiaoChuhebai "No, fairy tales and such... I've heard enough. I'm long past the age for fairy tales."
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_309
    XiaoChuhebai "I want you to keep telling me what the outside world is like."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_374
    Diandengren "You know how it is—annoying grown-ups don't want to—"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_310
    XiaoChuhebai "Do you care?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_375
    Diandengren "...Today, we'll continue the story of the Little Prince."
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_311
    XiaoChuhebai "...Fine."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_376
    Diandengren "But today, it's the story of the Little Prince hopping aboard a high-speed train and traveling far away."
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_312
    XiaoChuhebai "You..."
    show yuxin ce_huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_377
    Diandengren "Not interested?"
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_313
    XiaoChuhebai "Do tell me every detail!"
    $ hide_avatar_temporarily()
    hide yuxin onlayer role with dissolve
    pause 2.0
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "When I came back to myself in the hospital room, the place where someone had been sitting was already empty."
    "All that remained there was a book, with the words “Little Prince” on the cover."
    "And when I opened it, I found its contents had long since been gutted."
    "But..."
    "There were no fairy tales in its pages—only maps, routes, scenery along the way, and travel tips packed in thick and fast."
    "On the last page was a single line—"
    "“Create a fairy tale of our own.”"
    "And it was signed—"
    $ set_avatar("chuhebai","beishang")
    voice CHB_537
    Chuhebai "...Yu Xin."
    play music "audio/effect/ErMing.mp3" fadein 1.0
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    
    stop sound
    scene bg black onlayer background
    pause 3.0
    stop music
    pause 2.0
    
    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "When I opened my eyes again, the ceiling was terrifyingly familiar."
    "The outline of the lampshade, the shape of the mold stains, the angle at which the window light fell—"
    "I'd never been here—and yet I remembered every bit of it."
    "I remember now. But why was I here?"
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_538
    Chuhebai "I... I..."
    show wujie huangzhang at stand_right onlayer role with dissolve
    $ set_avatar("wujie","huangzhang")
    voice WJ_218
    Wujie "Second Miss!!"
    $ hide_avatar_temporarily()
    "My hand was suddenly gripped tight."
    "When I looked up, Sister Wu was watching me in alarm; the moment she saw I was awake, she looked ready to burst into tears."
    show wujie beishang onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_219
    Wujie "Thank goodness..."
    $ hide_avatar_temporarily()
    "She hugged me tightly."
    "Only now did I notice the difference: by then I was already covered in all kinds of patches."
    "Nearby, the bulky medical equipment watched us in silence, giving off a steady hum,"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_539
    Chuhebai "我还以为……MT20就足够了。"
    $ hide_avatar_temporarily()
    "Watching the ECG trace pulse, I tried to say something to ease the tension."
    show wujie huangzhang onlayer role with dissolve
    $ set_avatar("wujie","huangzhang")
    voice WJ_220
    Wujie "Second Miss!"
    voice WJ_221
    Wujie "Do you have any idea how long your heart stopped just now?! Three minutes!! A full three minutes!!!"
    $ hide_avatar_temporarily()
    "I couldn't make out anything Sister Wu said after that."
    "There was something wrong with my heart... That really was... quite the incident."
    "It wouldn't be an exaggeration to say I'd brushed against the gates of hell."
    "Normally, that endless chatterbox would've popped up by now and nagged my ear off, but—"
    show wujie beishang onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_222
    Wujie "Director Yu is on her way right now. Please rest assured, she'll definitely—"
    $ hide_avatar_temporarily()
    "But what stood out more than death in my mind was the silence."
    "My mind had never been so quiet, and my heart had never been so quiet either."
    "No matter how I strained to feel anything, all I could register was the machine's noise, Sister Wu's tearful voice, and the beating of my own heart."
    play sound "audio/effect/xintiao.mp3"
    "Thump. Thump."
    "The Lamplighter said nothing. Neither did the therapist. They were gone."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_540
    Chuhebai "Sorry, I'm a little sleepy. I'll just rest my eyes for a bit."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg black onlayer background with dissolve
    $ hide_avatar_temporarily()
    "I said as much, then closed my eyes."
    window hide
    $ quick_menu = False
    pause 2.0
    nvl clear
    $ quick_menu = True
    Kongbai_s "After that, I spent one dreamless day and night after another."
    Kongbai_s "Whether I opened my eyes or closed them, I could no longer see that world."
    Kongbai_s "That world with the scent of rosin, a stove, a leather sofa, a game console, soda, and snacks."
    Kongbai_s "During that time, Sister Wu came by."
    voice WJ_223
    Wujie_s "Second Miss, the weather's nice today. Would you like to go out for a stroll?"
    voice CHB_541
    Chuhebai_s "Sorry, I'm a bit tired today."
    nvl clear
    voice WJ_224
    Wujie_s "But—"
    voice CHB_542
    Chuhebai_s "It's fine. I'm just... genuinely a bit tired."
    Kongbai_s "Yulin came by."
    voice YL_235
    Yulin_s "Hebai, did something happen?"
    voice YL_236
    Yulin_s "You... can talk to me about it."
    voice CHB_543
    Chuhebai_s "Nothing."
    nvl clear
    voice YL_239
    Yulin_s "But you haven't left your room for a week, and most of the time you don't even get out of bed."
    voice YL_240
    Yulin_s "As your attending physician, I won't call this 'nothing.'"
    Chuhebai_s "……"
    voice YL_241
    Yulin_s "... I'll stay here a while longer. If you have any questions, come find me anytime."
    Kongbai_s "Even Heyu had someone move a TV into the room."
    nvl clear
    voice CHY_285
    Chuheyu_s "hello，这里是鹤羽，听得见吗？"
    voice CHY_286
    Chuheyu_s "I heard your heart stopped for three minutes—thank goodness they brought you back."
    voice CHY_287
    Chuheyu_s "You nearly died—got any thoughts you want to share with me?"
    Kongbai_s "The people on TV were chattering away, while I just stared blankly at the ceiling."
    Kongbai_s "I don't know how long I lay there. Time was like modeling clay, stretched and cut into pieces at random."
    Kongbai_s "After I finally knew for certain that I would never dream again, and never see the room from my dreams again, I woke up."
    Kongbai_s "The weather was perfect that day. I opened the window, and below was the very flower bed I'd seen in my dreams."
    nvl hide
    nvl clear
    scene bg gongyuan_huiyi onlayer background with dissolve
    window show
    $ set_avatar("wujie","jingya")
    voice WJ_225
    Wujie "This is... a retro-style Polaroid camera! Where did Miss Heyu dig up such a gem?"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_089
    XiaoChuheyu "By chance, pure chance—I came across it. Sister Wu, take this and snap a picture of Yulin and me, okay?"
    $ set_avatar("yulin","you_ce_buman")
    voice YL_kid_108
    XiaoYulin "Huh? I'm not photogenic."
    $ hide_avatar_temporarily()
    "Suddenly I remembered why I had this memory: ten years ago, I'd watched the whole thing from the sidelines."
    show yuxin ce_duzui at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_378
    Yuxin "Do you want to come along and take pictures with us too?"
    show chuhebai you_youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_314
    XiaoChuhebai "I think... I'd better not."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_379
    Yuxin "Why? You're so photogenic."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_315
    XiaoChuhebai "Don't tease me."
    voice CHB_kid_316
    XiaoChuhebai "Besides, being photogenic is one thing..."
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    XiaoChuhebai "……"
    voice CHB_kid_317
    XiaoChuhebai "Do you know how most people's memorial photos come about?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_380
    Yuxin "There's no way they'd tell you outright—'Hey, you're about to die. Let's take a lovely memorial photo of you, okay?'"
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_318
    XiaoChuhebai "Pfft... you're not wrong."
    voice CHB_kid_319
    XiaoChuhebai "Usually, they just pick a casual photo or an ID photo and use it as-is."
    voice CHB_kid_320
    XiaoChuhebai "And for someone like me, every time I have my picture taken, I can't help wondering: could this be my memorial photo?"
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_321
    XiaoChuhebai "Sure, I don't mind dying, but if some group photo gets picked—"
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_381
    Yuxin "—You're worried it'll leave others with an unpleasant memory?"
    show chuhebai you_nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","you_nanbeng")
    voice CHB_kid_322
    XiaoChuhebai "Like, 'Look at this group photo—this is the one they used as her memorial photo.'"
    voice CHB_kid_323
    XiaoChuhebai "Isn't that a bit too unlucky?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_382
    Yuxin "What's unlucky about it? Don't you think it's cool?"
    voice DDR_383
    Yuxin "That's the best memory of her whole life—the one she wanted to show people—and I'm part of it."
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_324
    XiaoChuhebai "You're really not afraid I'll turn into a ghost and come find you?"
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_384
    Yuxin "Then it's a promise: if you turn into a ghost, you have to come find me, and if I turn into one, I'll come find you too!"
    show chuhebai you_jingya onlayer role with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_325
    XiaoChuhebai "No, I was just speaking hypothetically—"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_385
    Yuxin "You've already said it out loud—still trying to back out?"
    voice DDR_386
    Yuxin "Come on! Pinky swear, cross my heart, a hundred years, no take-backs—"
    $ hide_avatar_temporarily()
    "No take-backs..."
    hide chuhebai onlayer role with dissolve
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Before she could finish, Yuxin vanished from the memory."
    scene fj 28 onlayer background with dissolve
    "A kapok blossom landed on the back of my hand, so red it hurt to look at, then in a blink the wind carried it away."
    "Gone."
    "Really gone."
    "…………"
    "……"
    play sound "audio/effect/kaimensheng.mp3"
    "Click!"
    scene bg qingtian onlayer background
    "I got up and pushed open the door."
    "The corridor was quiet. Nurses came and went, yet it remained utterly hushed and perfectly orderly."
    "The handful of patients were sitting in the corridor chairs, basking in the sun, as though it were just another peaceful afternoon."
    "An afternoon that felt made for travel."
    scene bg gongyuan_huiyi onlayer background with dissolve
    show yuxin ce_huangzhang at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","ce_huangzhang")
    voice DDR_387
    Yuxin "Have you thought about what'll happen when my sister and Heyu come back and find we've snuck out like this?"
    show chuhebai you_tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_326
    XiaoChuhebai "They'll turn the place upside down, chew me out, ground you—what else?"
    show chuhebai you_weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_327
    XiaoChuhebai "If you're scared, you can still back out now."
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_388
    Yuxin "If you're gonna chicken out, don't play; if you play, don't chicken out. I've gone this far with you—you really think I'd bail at the last minute?"
    show chuhebai you_nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","you_nanbeng")
    XiaoChuhebai "……"
    voice CHB_kid_328
    XiaoChuhebai "...You won't."
    voice CHB_kid_329
    XiaoChuhebai "Mostly because if you come, you'll get punished—and if you don't, you'll get it even worse."
    show chuhebai you_sikao onlayer role with dissolve
    $ set_avatar("chuhebai","you_sikao")
    voice CHB_kid_330
    XiaoChuhebai "Heyu and the others won't let me run off to someplace they can't see me without someone by my side."
    voice CHB_kid_331
    XiaoChuhebai "And with you here, even if things go wrong, it's still under control—you can always take me back whenever you like."
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_332
    XiaoChuhebai "Am I right?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_389
    Yuxin "...Honestly, you..."
    voice DDR_390
    Yuxin "The first time I met you, I thought you were a once-in-a-generation genius."
    voice DDR_391
    Yuxin "Strong-willed, smart, thoughtful, able to read people—always taking the lead, and with that death-defying streak of yours, always pulling it off."
    voice DDR_392
    Yuxin "But too much brilliance is brittle. I think there are a lot of times when it'd be better if you weren't quite so clever."
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_333
    XiaoChuhebai "I'm already dying anyway, so a little more thinking won't hurt me."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_393
    Yuxin "Oh, but there is. There's something. Something big."
    voice DDR_394
    Yuxin "Everyone loves you, and you keep reminding people you're going to die—turning that into your goodbye."
    voice DDR_395
    Yuxin "That's all very well, but you've forgotten one thing."
    show chuhebai you_sikao onlayer role with dissolve
    $ set_avatar("chuhebai","you_sikao")
    voice CHB_kid_334
    XiaoChuhebai "What is it?"
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_396
    Yuxin "Do you really think every parting comes with a goodbye?"
    voice DDR_397
    Yuxin "This is a world that makes no sense. There aren't many things you can take for granted."
    voice DDR_398
    Yuxin "And your way of fighting that unfairness is just to set a deadline for your own death and then give up on yourself."
    voice DDR_399
    Yuxin "But since you're not dead yet, why not look on the bright side and do something only the living can do?"
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_335
    XiaoChuhebai "Like what?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_400
    Yuxin "Like, this time we get off at Guangren Station—I looked it up, and the fries there are seriously good!"
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_401
    Yuxin "Huh? Do you feel that? The floor... it's like it's shaking..."
    show chuhebai you_jingya onlayer role with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_336
    XiaoChuhebai "Now that you mention it, it really does—"
    show yuxin huangzhang onlayer role with dissolve
    $ set_avatar("yuxin","huangzhang")
    voice DDR_402
    Yuxin "Above you!!! Watch out!!!!"
    $ hide_avatar_temporarily()
    hide chuhebai onlayer role with dissolve
    hide yuxin onlayer role with dissolve
    scene bg black onlayer background with dissolve
    $ hide_avatar_temporarily()
    "I want to speak to the person in front of me, but the moment I open my mouth, they shatter into memory again."
    "And all I can do is follow the memory onward, and onward, until—"
    scene fj 29 onlayer background with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_544
    Chuhebai "Huh? What's this?"
    $ hide_avatar_temporarily()
    "A yellow cordon cuts the hospital into two worlds."
    "Behind me, white and tidy, smelling of sunshine;"
    "Ahead, cracked and broken, dirt and dust hitting my face."
    "I take a deep breath."
    "Here goes. I step across the line."
    "And that motion is like pulling a trigger—something goes off, and I'm dragged back into memory in an instant."
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    scene CG10 onlayer background with dissolve
    play music "audio/effect/ErMing.mp3"
    window show
    $ quick_menu = True
    voice WJ_226
    Wujie "Get down!! It's an aftershock!!!"
    "The world is coming apart in violent tremors, and I'm lying in the hospital bed, shaking right along with it."
    "Sister Wu throws herself over me, shielding me from something."
    "When the shaking finally stopped, Chu Heyu was the first to raise her dust-streaked face."
    voice CHY_KID_090
    XiaoChuheyu "No time! Still can't get through to the old man? And the blood from the bank?! Isn't it here yet?"
    voice YL_kid_109
    XiaoYulin "I... I..."
    voice CHY_KID_091
    XiaoChuheyu "Yulin!!!"
    voice YL_kid_110
    XiaoYulin "O-old man... he just said on the phone... said he's trapped at the stadium. There are more injured people there."
    voice YL_kid_111
    XiaoYulin "We'll just have to, have to rely on ourselves for now."
    voice YL_kid_112
    XiaoYulin "The blood bank's supply... isn't enough..."
    voice CHY_KID_092
    XiaoChuheyu "If we can't find any, use yours first!"
    "I struggled to sit up, but a sharp pain shot through my chest."
    play sound "audio/effect/ShuaKa.mp3"
    "Beep!!!"
    "Then the machine let out a mournful wail, and at the same time, the machines not far from me erupted into a chorus."
    voice YL_kid_113
    XiaoYulin "These readings... Hebai's heart is failing!"
    voice YL_kid_114
    XiaoYulin "And Yuxin—"
    "Yuxin?!"
    "I struggled to turn my head to the side, and then—"
    "……"
    "...The Lamplighter?"
    "It was the face I'd been longing for day and night all this time."
    "But her condition... even 'bad' would be putting it kindly."
    "Her forehead was swathed in bandages, and even so, blood kept seeping through and dripping."
    voice CHY_KID_093
    XiaoChuheyu "...Then we have no choice."
    "I felt my bed shudder, then it began moving quickly."
    voice CHY_KID_094
    XiaoChuheyu "Get them to the old man's lab and use 【Jingwei】."
    voice YL_kid_115
    XiaoYulin "【Jingwei】... but the drug hasn't been tested, and there's only one vial—"
    voice CHY_KID_095
    XiaoChuheyu "Are you going to take a gamble, or just let them die like this? Your choice!"
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    scene fj 27 onlayer background with dissolve
    window show
    $ quick_menu = True
    "When I came back to reality once more, I found myself stopped right in front of a door."
    "...Is this it?"
    "It's that metal door."
    "The metal door I saw in my dream."
    "I placed my hand on the door handle; even the scorch marks on it felt so familiar."
    "……"
    play sound "audio/effect/kaimensheng.mp3"
    "Click!"
    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    "I saw a leather sofa, a stove, and a large desk."
    show yulin jingya at stand_right onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_242
    Yulin "...Hebai?"
    "Yulin looked up at me and set down her pen."
    "Her desk was covered with old documents, and one of them happened to have its title visible."
    "“On the Side Effects of the Jingwei Drug Trials,” and—"
    $ set_avatar("yulin","jingya")
    voice YL_243
    Yulin "...You came here yourself?"
    $ hide_avatar_temporarily()
    "She was taken aback for a moment, then gestured toward the sofa, inviting me to sit."
    "The sofa I'd sat on countless times in my dreams."
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_545
    Chuhebai "Yeah, I've dreamed about this."
    $ hide_avatar_temporarily()
    "I nodded and sat down, while Yulin got up and walked over to the tea table nearby, where a kettle was steaming."
    "The kettle let out a sharp whistle, and Yulin pressed the switch, silencing it."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_244
    Yulin "This used to be the old man's office and lab, and it was once the hospital's nerve center."
    voice YL_245
    Yulin "After the Great Collapse, this side of the hospital was sealed off because the ground was unstable."
    voice YL_246
    Yulin "I never thought we'd open this room up again, but Heyu insisted, saying I needed a discreet office."
    $ hide_avatar_temporarily()
    "As she spoke, she took an instant tea bag from the box on the desk and dropped it into a cup."
    show yulin ce_beishang onlayer role with dissolve
    $ set_avatar("yulin","ce_beishang")
    voice YL_247
    Yulin "I... I'm sorry,"
    $ hide_avatar_temporarily()
    "The soothing aroma rose up, making the room feel even more familiar to me."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_546
    Chuhebai "Why are you apologizing?"
    $ set_avatar("yulin","ce_beishang")
    voice YL_248
    Yulin "For everything."
    $ hide_avatar_temporarily()
    "Yulin came back with the tea, pushed a cup over to me, and sat down in the therapist's seat from my dream."
    show yulin beishang onlayer role with dissolve
    $ set_avatar("yulin","beishang")
    voice YL_249
    Yulin "For myself."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_547
    Chuhebai "All right..."
    $ hide_avatar_temporarily()
    "If I were in her position, I really wouldn't know what to do either."
    "She wasn't as talkative as the therapist; she just kept turning the cup in her hands and watching the steam rise slowly from it."
    "And I waited beside her, waited, until—"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_250
    Yulin "So..."
    $ hide_avatar_temporarily()
    "Yulin lifted her face out of the steam, as if she'd made up her mind."
    $ set_avatar("yulin","yansu")
    voice YL_251
    Yulin "—How much do you remember?"
    show chuhebai beishang onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_548
    Chuhebai "Yuxin."
    $ hide_avatar_temporarily()
    "That name made Yulin's expression flicker, but she did her best to keep her voice even."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_252
    Yulin "She was my younger sister, and your best friend."
    $ set_avatar("chuhebai","beishang")
    voice CHB_549
    Chuhebai "She—"
    $ hide_avatar_temporarily()
    "I'd meant to talk about her, but for a moment I didn't know how to put it."
    "Call her fun? Say she gave me so much advice? Say how much she truly meant to me?"
    "Countless words came to my lips, but in the end, they came down to three little words."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_550
    Chuhebai "—So very talkative."
    show yulin ce_weixiao onlayer role with dissolve
    $ set_avatar("yulin","ce_weixiao")
    voice YL_253
    Yulin "Yes. She was all smiles all day long, never serious in the least."
    voice YL_254
    Yulin "She always loved saying off-the-wall things and doing off-the-wall things, with everyone revolving around her."
    voice YL_255
    Yulin "She could always... make the people around her happy."
    voice YL_256
    Yulin "I remember she also said she wanted to find a place and open a flower shop—not too big, not too small."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_257
    Yulin "Because flowers are the kind of thing that makes people feel happy."
    voice YL_258
    Yulin "She said that even when she wasn't happy, she could still make the people around her happy."
    play sound "audio/effect/suiboli.mp3"
    $ hide_avatar_temporarily()
    "Scrape!"
    "The teacup she'd just set on the table was knocked to the floor by a careless lift of her own hand, and its aroma filled the entire room at once."
    show chuhebai huangzhang onlayer role with dissolve
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_551
    Chuhebai "Yulin!"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_259
    Yulin "I'm fine!"
    $ hide_avatar_temporarily()
    "Yulin held up a hand, gasped for a moment, then slowly caught her breath and wiped her eyes."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_260
    Yulin "It's just... no one has talked to me about her in such a long, long time."
    voice YL_261
    Yulin "So long that I even started to wonder whether she'd ever existed."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_552
    Chuhebai "I... I'm sorry."
    $ hide_avatar_temporarily()
    "If it weren't for me, she'd have plenty of people to chat with—like Heyu, like Sister Wu."
    $ set_avatar("chuhebai","youyu")
    voice CHB_553
    Chuhebai "Actually, she's been by my side the whole time."
    $ hide_avatar_temporarily()
    "I'm the only one who's been keeping her all to myself."
    $ set_avatar("chuhebai","youyu")
    voice CHB_554
    Chuhebai "Back then, she and I once agreed that if one of us became a ghost, we'd go find the other."
    show yulin jingya onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_262
    Yulin "Wait, you mean—"
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_555
    Chuhebai "Before I came to this hospital, she was chattering in my ear nonstop."
    $ hide_avatar_temporarily()
    "I let out a soft sigh at that."
    "I finally understood why the Lamplighter... why Yuxin had always treated Yulin so specially."
    "If I'd realized this sooner, maybe I wouldn't have taken until now to see the truth."
    "Of course, it's also possible I deliberately kept myself from acknowledging it."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_556
    Chuhebai "I know, I... but—"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_263
    Yulin "She... how is she now?"
    $ hide_avatar_temporarily()
    "Yulin's tone was calm, but I immediately caught the excitement hidden beneath it."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_557
    Chuhebai "She... is full of life. At least, the last time I saw her, she was."
    voice CHB_558
    Chuhebai "You don't seem surprised by that?"
    $ hide_avatar_temporarily()
    "At least I know that if I brought this up to someone who didn't know, best case, they'd think I was half mad."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_264
    Yulin "Because it was the Old Man's decision."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_559
    Chuhebai "The Old Man?"
    show yulin ce_tanqi onlayer role with dissolve
    $ set_avatar("yulin","ce_tanqi")
    voice YL_265
    Yulin "Sorry, I suppose that doesn't mean much to you. I should start from the beginning, but—"
    $ set_avatar("chuhebai","jingya")
    voice CHB_560
    Chuhebai "You mean my mind was tampered with?"
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_266
    Yulin "I..."
    $ hide_avatar_temporarily()
    "Yulin's eyes flickered, and she glanced toward the fireplace, but in the end she gave a small nod."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_267
    Yulin "To be precise, it was hypnosis."
    voice YL_268
    Yulin "After the Great Collapse ended, Yuxin and you—one dead, the other gravely injured."
    voice YL_269
    Yulin "Yuxin... died of head trauma, while you suffered heart failure from extreme shock."
    voice YL_270
    Yulin "We... I tried to save Xin, but I failed back then. I..."
    $ hide_avatar_temporarily()
    "Yulin took a deep breath and finally calmed down."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_271
    Yulin "Of course, there was a turning point. 【Jingwei medication】 worked what could only be called a miracle in treatment."
    voice YL_272
    Yulin "—It stabilized 【your heart】."
    voice YL_273
    Yulin "It was an undeniable medical miracle, and it laid the groundwork for decades of research into Jingwei medication, but—"
    $ hide_avatar_temporarily()
    "Yulin let out a soft sigh."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_274
    Yulin "When you woke from the coma caused by your severe injuries, Heyu and I never spelled it out, but you understood everything anyway."
    voice YL_275
    Yulin "And after that, you were as good as dead."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_561
    Chuhebai "As good as dead?"
    show yulin ce_beishang onlayer role with dissolve
    $ set_avatar("yulin","ce_beishang")
    voice YL_276
    Yulin "Like you were back then."
    voice YL_277
    Yulin "You just lay in bed every day—alive, yet still as good as dead."
    voice YL_278
    Yulin "Just breathing and eating, day after day."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_562
    Chuhebai "This isn't the first time you've been through this?"
    $ hide_avatar_temporarily()
    "I suddenly realized something."
    show chuhebai beishang onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_563
    Chuhebai "So you weren't as panicked as I'd imagined—you already knew how to handle it?"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_279
    Yulin "Maybe..."
    $ hide_avatar_temporarily()
    "Yulin nodded and looked toward the door I'd come through."
    $ set_avatar("yulin","minzui")
    voice YL_280
    Yulin "Back then... just like today, you suddenly burst into the Old Master's office."
    voice YL_281
    Yulin "At the time, I was discussing the 【Jingwei medication】 issue with the Old Master, and we were both happy to see you—but you said one thing."
    voice YL_282
    Yulin "'Let me forget all of this, or let me die.'"
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_564
    Chuhebai "Me?"
    $ hide_avatar_temporarily()
    "The Chuhebai I remembered—so capable he was even a bit cynical?"
    "I instinctively wanted to refute that, but—"
    hide yulin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg xinlikaidaoshi_huiyi onlayer background with dissolve
    play music bgm_huiyi fadein 1.0
    Chulaoyezi "Are you sure? Do you know what you're giving up?"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_337
    XiaoChuhebai "I'm sure."
    voice CHB_kid_338
    XiaoChuhebai "You know, and I know, why I'm not dead yet."
    voice CHB_kid_339
    XiaoChuhebai "I know I should live on carrying the guilt, but I... I don't know..."
    scene bg xinlikaidaoshi onlayer background with dissolve
    show yulin huangzhang at stand_right onlayer role with dissolve
    $ set_avatar("yulin","huangzhang")
    voice YL_283
    Yulin "Are you okay?"
    $ hide_avatar_temporarily()
    "When I came to again, Yulin was sitting across from me, watching me, her eyes full of worry."
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_565
    Chuhebai "I'm fine... it's just... I just feel... guilty."
    $ hide_avatar_temporarily()
    "Guilt like having my heart carved out—just remembering it was more than I could face."
    show yulin beishang onlayer role with dissolve
    $ set_avatar("yulin","beishang")
    voice YL_284
    Yulin "You need to understand—you didn't do anything wrong."
    $ set_avatar("chuhebai","youyu")
    voice CHB_566
    Chuhebai "But it happened, didn't it?"
    voice CHB_567
    Chuhebai "And—"
    voice CHB_568
    Chuhebai "—It's not fair, is it?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_569
    Chuhebai "If I were there, given my position, they'd definitely choose me, wouldn't they?"
    $ set_avatar("yulin","beishang")
    voice YL_285
    Yulin "You..."
    $ hide_avatar_temporarily()
    "Yulin opened her mouth to speak."
    "But she still said nothing—she only leaned closer and took my hand."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_286
    Yulin "Even so, everyone wants you alive."
    voice YL_287
    Yulin "Including Xiaoxin."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_570
    Chuhebai "I know, I know."
    $ hide_avatar_temporarily()
    "I nodded and took a sip of tea, hoping to calm the churning emotions in my chest."
    "I was already very close to the truth, but not close enough—not nearly close enough."
    "After that, I raised my head."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_571
    Chuhebai "Then what did you do?"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_288
    Yulin "Then—"
    $ hide_avatar_temporarily()
    "Yulin hesitated for a moment, but spoke anyway."
    $ set_avatar("yulin","minzui")
    voice YL_289
    Yulin "You should still remember that the old gentleman's main medical achievements were actually all in psychiatric treatment, right?"
    $ hide_avatar_temporarily()
    hide chuhebai onlayer role with dissolve
    hide yulin onlayer role with dissolve
    pause 2.0
    scene bg xinlikaidaoshi_huiyi onlayer background with dissolve

    $ hide_avatar_temporarily()
    Chulaoyezi "No existing drug can erase one part of a person's memories while preserving another."
    Chulaoyezi "It could even cause permanent damage to bodily functions."
    Chulaoyezi "So the best approach is to alter her memories through hypnosis."
    $ set_avatar("yulin","you_jingya")
    voice YL_kid_116
    XiaoYulin "You mean, make her forget Little Xin...?"
    $ hide_avatar_temporarily()
    Chulaoyezi "No. Yuxin takes up too large a part of her memories; that part can't be lost."
    Chulaoyezi "But we can do some rewriting within reasonable limits."
    Chulaoyezi "As long as we give her a few suggestions, I think she'll convince herself afterward."
    play sound "audio/effect/kaimensheng.mp3"
    "Click!"
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_096
    XiaoChuheyu "Hebai's gone! I found this book in her room! She—"
    $ set_avatar("chuheyu","you_jingya")
    voice CHY_KID_097
    XiaoChuheyu "—She's here?"
    $ hide_avatar_temporarily()
    Chulaoyezi "Hmm... 《The Little Prince》?"
    $ set_avatar("chuheyu","you_beishang")
    voice CHY_KID_098
    XiaoChuheyu "Yeah, she used to... really love this book..."
    $ hide_avatar_temporarily()
    Chulaoyezi "That's good... It gives everything an anchor."
    Chulaoyezi "Have you heard the story of the Lamplighter?"
    scene bg xinlikaidaoshi onlayer background with dissolve
    show chuhebai sikao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_572
    Chuhebai "...So that's where the Lamplighter came from?"
    $ hide_avatar_temporarily()
    "So that's why Yuxin called herself the Lamplighter in her memories?"
    show yulin ce_minzui at stand_right onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_290
    Yulin "Later, when we noticed you zoning out from time to time, like you were talking to thin air, we knew... it had worked."
    voice YL_291
    Yulin "Little Xin was still alive—at least, in your mind."
    voice YL_292
    Yulin "I wanted to ask you countless times what she'd just said, whether she was saying hello to me, but I—"
    $ hide_avatar_temporarily()
    "At that, Yulin shook her head slightly and looked toward the fireplace, as if this wasn't the time to say such things."
    $ set_avatar("yulin","ce_minzui")
    voice YL_293
    Yulin "And after that..."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_573
    Chuhebai "After that?"
    show yulin ce_tanqi onlayer role with dissolve
    $ set_avatar("yulin","ce_tanqi")
    voice YL_294
    Yulin "...The effects of 【Jingwei drug】 were only fleeting."
    voice YL_295
    Yulin "Although there are reliable cases to back it up, this case—"
    $ hide_avatar_temporarily()
    "Yulin looked at me."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_296
    Yulin "—We can't say a word."
    voice YL_297
    Yulin "Because once it's brought up, it would inevitably force you to recall those... memories you never wanted to remember."
    voice YL_298
    Yulin "But the development that cost a fortune produced no results, and the prototype drug was lost. There had to be an explanation given to the company."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_574
    Chuhebai "So Heyu chose to take responsibility?"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_299
    Yulin "So Heyu resigned to take responsibility, and her medical license was revoked."
    voice YL_300
    Yulin "The charge was drug misuse, causing major, irreparable losses."
    $ hide_avatar_temporarily()
    "As she said this, Yulin's gaze grew more and more distant."
    $ set_avatar("yulin","minzui")
    voice YL_301
    Yulin "And after that, she... voluntarily applied to the company to go open up a market in Fulonia."
    voice YL_302
    Yulin "It was a war-torn place. I don't know how much she went through, but..."
    voice YL_303
    Yulin "By the time she returned, the entire company's management was completely won over by her and saw her as the company's savior."
    $ hide_avatar_temporarily()
    "Meanwhile, I was overseas, running my own flower shop and living my own life."
    "Just when all of you were struggling so hard."
    "Even though the 【Jingwei drug】 had an effect close to 【hibernation】 in science fiction."
    "Yet it was only to save me..."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_575
    Chuhebai "I..."
    $ hide_avatar_temporarily()
    "I suddenly remembered those days."
    "Those sun-drenched days."
    "I ran my flower shop, idling away day after day."
    hide yulin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene fj 30 onlayer background with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_288
    Chuheyu "Then rosemary it is."
    $ set_avatar("chuhebai","jingya")
    voice CHB_576
    Chuhebai "What is this for?"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_289
    Chuheyu "May you also have beautiful memories, and—forgive me."
    $ set_avatar("chuhebai","sikao")
    voice CHB_577
    Chuhebai "Forgive me..."
    scene bg xinlikaidaoshi onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Yulin looked at me, slowly stood up, and began to pace."
    show yulin ce_tanqi at stand_right onlayer role with dissolve
    $ set_avatar("yulin","ce_tanqi")
    voice YL_304
    Yulin "‘We all made our own choices and made our sacrifices.’"
    voice YL_305
    Yulin "‘Our only worry is whether such sacrifices are great enough—great enough to atone for our sins.’"
    voice YL_306
    Yulin "These were... the old man's dying words."
    show chuhebai beishang at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_578
    Chuhebai "I... made no sacrifice at all."
    $ hide_avatar_temporarily()
    "I was just running away."
    "Running away the whole way, until now."
    "Letting the people around me bear that endless pain and torment."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_307
    Yulin "You can't say that."
    voice YL_308
    Yulin "You've done more than enough already. Even after that, you kept doing everything within your power."
    voice YL_309
    Yulin "That's the one thing I honestly envy you for."
    $ hide_avatar_temporarily()
    "As she said that, Yulin gently patted my shoulder."
    $ set_avatar("yulin","weixiao")
    voice YL_310
    Yulin "If I could, I'd much rather see her with my own eyes."
    voice YL_311
    Yulin "I hope she can forgive me—and everything I've done all these years."
    play sound "audio/effect/dianhua.ogg"
    $ hide_avatar_temporarily()
    "Ring, ring!"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_312
    Yulin "It's me. What's going on?"
    $ hide_avatar_temporarily()
    "Then I saw Yulin's expression shift."
    $ set_avatar("yulin","yansu")
    voice YL_313
    Yulin "Okay, I'll be right there."
    $ hide_avatar_temporarily()
    "Yulin looked at me apologetically, and I gestured for her to go ahead."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_579
    Chuhebai "No rush. Yours takes priority."
    show yulin ce_tanqi onlayer role with dissolve
    $ set_avatar("yulin","ce_tanqi")
    voice YL_314
    Yulin "Sorry, I'll be right back."
    $ hide_avatar_temporarily()
    "Yulin stole a glance at the fireplace, then shut the door."
    hide yulin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    "The room fell quiet again."
    "The sofa, the fireplace, the old desk, dust drifting in the air."
    "All of this belonged to me—at least, it once did—and it told a story that was mine as well."
    "I sat down on that sofa, just as I had countless times in my dreams."
    play music bgm_yisheng fadein 1.0
    show yisheng yisheng at stand_middle onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_102
    Yisheng "So—"
    $ hide_avatar_temporarily()
    "That familiar voice rang out again in the room, which felt a little empty."
    "The fireplace was relit, dust swirling in the faintly warm air."
    $ set_avatar("yisheng","yisheng")
    voice Doc_103
    Yisheng "—Are you ready with your answer?"
    $ hide_avatar_temporarily()
    "The answer."
    "The therapist never said outright just what question the answer was to, but I knew perfectly well."
    "After all, she was me—the me who had tried to run away."
    "Who I really was, why I had lost my memory, why Yulin and Heyu treated me the way they did."
    "And... who the Lamplighter really was."
    "I took a deep breath, then nodded."
    $ set_avatar("chuhebai","yansu")
    voice CHB_580
    Chuhebai "Yes."
    $ set_avatar("yisheng","yisheng")
    voice Doc_104
    Yisheng "Then, go ahead and answer."
    jump xuanze

label xuanze:
    
    $ hide_avatar_temporarily()
    "The therapist opened her notebook, her eyes calm in a way I had never seen. "
    "And after a moment's thought, I made my choice."
    pause 2.0

menu:
    "我到底是谁？":
        jump woshishei
    "我为什么会失忆？":
        jump shiyi
    "为什么于琳和鹤羽对我会是这个态度。":
        jump taidu
    "点灯人是谁？":
        jump diandengrenshishei
    "我已知晓所有真相了。":
        jump jixuba
    
label woshishei:
    $ set_avatar("yisheng","yisheng")
    voice Doc_105
    Yisheng "You're Chuhebai—and of course, if a name were just a name, I'm afraid you wouldn't be in this much pain."
    voice Doc_106
    Yisheng "Names always carry meaning, and yours carries considerably more than most."
    voice Doc_107
    Yisheng "You must have understood that from the moment you stepped off the plane... no, from the day you left home."
    $ hide_avatar_temporarily()
    "At that, the therapist gently opened the notebook on her lap, and in the shadows came the faint sound of a pen tip touching paper."
    $ set_avatar("yisheng","yisheng")
    voice Doc_108
    Yisheng "In fact, you're the sole heir to the Chu Group."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_581
    Chuhebai "Used to be."
    $ hide_avatar_temporarily()
    "My memories of the old family home tell me that people once had high expectations of me."
    $ set_avatar("yisheng","yisheng")
    voice Doc_109
    Yisheng "No, you always have been."
    $ hide_avatar_temporarily()
    "But the therapist didn't seem satisfied with that answer."
    $ set_avatar("yisheng","yisheng")
    voice Doc_110
    Yisheng "Whether before you lost your memory or after, you always have been."
    voice Doc_111
    Yisheng "And you're nothing like a hothouse flower—you even wield considerable real power."
    voice Doc_112
    Yisheng "You have servants who answer to you; even if you ran off without permission, no one would dare say a word."
    voice Doc_113
    Yisheng "Do you remember? Unless you gave the word, even your own people could only stand by and watch you die."
    $ hide_avatar_temporarily()
    "She's talking about the time Chuheyu stabbed me by the sea."
    $ set_avatar("chuhebai","sikao")
    voice CHB_582
    Chuhebai "Maybe that means they don't love me enough."
    $ hide_avatar_temporarily()
    "I meant it as a joke."
    $ set_avatar("yisheng","yisheng")
    voice Doc_114
    Yisheng "Does that also mean you don't need their love?"
    $ hide_avatar_temporarily()
    "But the therapist didn't take it as a joke."
    $ set_avatar("yisheng","yisheng")
    voice Doc_115
    Yisheng "You're a tyrant—a dictator whose word is law, someone in whom people placed their hopes and who brought despair to even more."
    voice Doc_116
    Yisheng "You were feared first, and only then loved."
    $ set_avatar("chuhebai","youyu")
    voice CHB_583
    Chuhebai "Are you trying to say—"
    $ set_avatar("yisheng","yisheng")
    voice Doc_117
    Yisheng "An heir with as much real power as you—when it comes to the 【Jingwei Project】, a project that could very well decide the company's fate—"
    $ hide_avatar_temporarily()
    "At that, the therapist leaned in toward me."
    $ set_avatar("yisheng","yisheng")
    voice Doc_118
    Yisheng "Could you really know nothing about it?"
    voice Doc_119
    Yisheng "Or were you merely a bystander from beginning to end?"
    voice Doc_120
    Yisheng "After all, if you were following in your parents' footsteps, then the 【Red Sea Project】 would be the one you cared about."
    voice Doc_121
    Yisheng "But no matter what, you still have to decide for yourself who Chuhebai is."
    voice Doc_122
    Yisheng "This is about how you understand yourself, and how you understand your relationship with the world."
    $ set_avatar("chuhebai","sikao")
    voice CHB_584
    Chuhebai "Me... and the world?"
    $ hide_avatar_temporarily()
    "With that, the therapist sat back down in their chair."
    $ set_avatar("yisheng","yisheng")
    voice Doc_124
    Yisheng "You need to understand where you came from and where you're headed."
    $ hide_avatar_temporarily()
    pause 2.0
    jump xuanze

label shiyi:
    
    $ set_avatar("yisheng","yisheng")
    voice Doc_125
    Yisheng "There may be a lot of reasons behind it, but whatever they were, it was still your choice."
    voice Doc_126
    Yisheng "Why did you make that choice?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_585
    Chuhebai "Guilt?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_127
    Yisheng "Toward whom?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_586
    Chuhebai "Toward... Yu Xin?"
    $ hide_avatar_temporarily()
    "Without realizing it, I'd changed what I called the lamplighter."
    $ set_avatar("yisheng","yisheng")
    voice Doc_128
    Yisheng "Guilty about what?"
    $ hide_avatar_temporarily()
    "The therapist's pencil didn't pause; I could even hear the graphite splintering into tiny fragments against the paper."
    $ set_avatar("yisheng","yisheng")
    voice Doc_129
    Yisheng "She didn't die because of you; you only came into this world because of her."
    voice Doc_130
    Yisheng "Even if you want to make up for it, you can do something for her family afterward."
    voice Doc_131
    Yisheng "You may be sad because someone close to you passed away, but you're not the only one grieving."
    voice Doc_132
    Yisheng "Countless people die every day in this world, but not many lose their memories over someone they loved—and each of them has their own reasons."
    voice Doc_133
    Yisheng "Even if it was only because of grief—"
    $ hide_avatar_temporarily()
    "At that, the faint splintering of graphite stopped."
    $ set_avatar("yisheng","yisheng")
    voice Doc_135
    Yisheng "—Could you compare to Yu Lin?"
    voice Doc_134
    Yisheng "She was the only family Yu Xin had in the world."
    $ set_avatar("chuhebai","beishang")
    voice CHB_587
    Chuhebai "I..."
    $ hide_avatar_temporarily()
    "I reached another conclusion that made my skin crawl a little."
    $ set_avatar("chuhebai","beishang")
    voice CHB_588
    Chuhebai "I just think... I shouldn't have been the one to survive."
    $ set_avatar("yisheng","yisheng")
    voice Doc_136
    Yisheng "Go on."
    $ hide_avatar_temporarily()
    "I detected a hint of approval in the therapist's voice."
    $ set_avatar("chuhebai","beishang")
    voice CHB_589
    Chuhebai "Whether in my past with Yu Lin or my past with Heyu, it's clear I had very little will to live."
    voice CHB_590
    Chuhebai "You could even say I had a strong self-destructive streak."
    voice CHB_591
    Chuhebai "I don't know the cause of that tendency. Maybe it was because I was gravely ill."
    $ set_avatar("yisheng","yisheng")
    voice Doc_137
    Yisheng "Sometimes people develop this tendency—in order to persuade themselves to accept death, they convince themselves they're someone who shouldn't be alive."
    $ set_avatar("chuhebai","beishang")
    voice CHB_592
    Chuhebai "And in the end, the one they believed most deserved to live died, while the one they believed most deserved to die... was still alive?"
    $ hide_avatar_temporarily()
    pause 2.0
    jump xuanze

label taidu:
    
    $ set_avatar("yisheng","yisheng")
    voice Doc_139
    Yisheng "Without a doubt, they loved you."
    voice Doc_140
    Yisheng "From what you did in your younger years, you were worthy of that love."
    voice Doc_140_1
    Yisheng "You redeemed them through an act of self-sacrifice that was almost desperate."
    voice Doc_141
    Yisheng "In their eyes, you were the savior—a figure who was, theologically speaking, almost divine."
    voice Doc_142
    Yisheng "They loved you in different ways, but there was one thing they all had in common—"
    $ set_avatar("chuhebai","sikao")
    voice CHB_593
    Chuhebai "They... don't want me getting involved in the company's business?"
    $ hide_avatar_temporarily()
    "I thought back over it, and yes, that was true. Heyu and Yulin alike wanted me to turn my attention back to myself."
    "Rather than take part in managing the company—even though they acknowledged my position and even my competence."
    $ set_avatar("yisheng","yisheng")
    voice Doc_143
    Yisheng "I sometimes wonder if that was also an expression of love—or at least part of one."
    voice Doc_144
    Yisheng "They felt that having you take part in managing the company would only add to your burden."
    $ set_avatar("chuhebai","youyu")
    voice CHB_594
    Chuhebai "Given the state of my health, that was certainly part of it."
    $ hide_avatar_temporarily()
    "After all, I could crash at any moment if something outside set me off, so letting me work at the company would be irresponsible."
    $ set_avatar("yisheng","yisheng")
    voice Doc_145
    Yisheng "That's one way to read it, and it certainly makes sense."
    $ hide_avatar_temporarily()
    "The psychologist paused for a moment. I heard the fire crackling in the fireplace."
    $ set_avatar("yisheng","yisheng")
    voice Doc_146
    Yisheng "Still, I'm a little curious."
    voice Doc_147
    Yisheng "The way they expressed their affection was twofold: on the one hand, your returning to China and joining the company; on the other, in—"
    $ set_avatar("chuhebai","sikao")
    voice CHB_595
    Chuhebai "【Project Jingwei】?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_148
    Yisheng "Right."
    $ hide_avatar_temporarily()
    "I knew what she wanted to say, but—"
    $ set_avatar("chuhebai","youyu")
    voice CHB_596
    Chuhebai "There's a reason for all of it, really—because 【Project Jingwei】 and the Lamplighter are both directly tied to me."
    voice CHB_597
    Chuhebai "If they didn't want me to remember any of it, they wouldn't have let me near 【Project Jingwei】."
    $ set_avatar("yisheng","yisheng")
    voice Doc_149
    Yisheng "Yes, there are reasons for all of it."
    $ hide_avatar_temporarily()
    "The psychologist's words were heavy with meaning."
    $ set_avatar("yisheng","yisheng")
    voice Doc_150
    Yisheng "Isn't that right?"
    $ hide_avatar_temporarily()
    pause 2.0
    jump xuanze

label diandengrenshishei:

    $ set_avatar("yisheng","yisheng")
    voice Doc_151
    Yisheng "Deep down, did you ever hope she was real?"
    voice Doc_152
    Yisheng "Or did you once feel she was more real than you were?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_598
    Chuhebai "I often feel I'm nothing but Chuhebai's husk—she was laid to rest long ago, and I, her ghost, have nowhere to go."
    voice CHB_599
    Chuhebai "All I can do is stay in this world and accept the love and trust others had for her—along with everything else."
    $ set_avatar("chuhebai","youyu")
    voice CHB_600
    Chuhebai "In a world where everything was slowly growing unfamiliar, she was the one who'd stayed by my side from the very beginning."
    $ hide_avatar_temporarily()
    "At that, I instinctively looked toward the place where the Lamplighter usually sat."
    "Sadly, there was nothing there now—only a game console, as if trying to tell some story."
    "Telling me the Lamplighter's story over and over. It was she who said, 'Let there be light,' and so there was light."
    $ set_avatar("yisheng","yisheng")
    voice Doc_153
    Yisheng "So..."
    $ hide_avatar_temporarily()
    "The therapist paused for a moment."
    $ set_avatar("yisheng","yisheng")
    voice Doc_154
    Yisheng "Have you ever considered why she was by your side from the very beginning?"
    voice Doc_155
    Yisheng "There were so many people around you—why was she the only one you chose?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_601
    Chuhebai "Because she's the most special, she—"
    $ hide_avatar_temporarily()
    "I paused for a moment as I said it."
    "Of course she was special, but that long companionship was for me, not for Chuhebai."
    "Sure, Chuhebai might have had that same companionship too—but where was it?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_156
    Yisheng "You know, in your earlier memories, the two of you only ever met at the hospital."
    voice Doc_157
    Yisheng "Why did she go to the hospital? Because of Yu Lin? Or something else?"
    $ hide_avatar_temporarily()
    "The doctor seemed to be asking and answering their own questions."
    "But I knew it was just an excuse for me."
    jump xuanze

label jixuba:
    
    $ set_avatar("yisheng","yisheng")
    voice Doc_158
    Yisheng "So..."
    $ hide_avatar_temporarily()
    "As the pencil stopped scratching, the therapy room fell silent once more."
    $ set_avatar("yisheng","yisheng")
    voice Doc_159
    Yisheng "...Just now, you answered four questions on your own."
    $ hide_avatar_temporarily()
    "Hazy memories still stood in my way like fog."
    "In the fog, the Chuhebai of the past seemed to be watching me—"
    "“It's okay if you can't figure it out. Just live on, being loved like this.” "
    $ set_avatar("yisheng","yisheng")
    voice Doc_160
    Yisheng "Has the moment finally come?"
    $ set_avatar("chuhebai","jingya")
    voice CHB_602
    Chuhebai "Doctor?"
    hide yisheng onlayer role with dissolve
    scene CG11 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "In my eyes, in that sunlight so dazzling it hurt, the doctor was slowly breaking apart, fading into an indistinct point of light."
    voice CHB_603
    Chuhebai "Doctor!!"
    voice Doc_161
    Yisheng "A person has to drop the crutch before they can learn to run."
    voice Doc_162
    Yisheng "You don't need me anymore. You have to face what comes next on your own."
    voice CHB_604
    Chuhebai "No, I don't! I—"
    voice Doc_163
    Yisheng "Be strong. Even if you cry, believe you're in the right. Try not to hurt others, and don't let yourself have regrets."
    voice Doc_164
    Yisheng "...Cut down on late nights, chat more with the people around you, try to accept the love they offer, and let yourself be happy."
    voice Doc_165
    Yisheng "Lastly... take care, okay?"
    stop music
    scene bg xinlikaidaoshi onlayer background with dissolve
    "As the last words faded, the doctor's illusion went out with them."
    "The office was still an office; in the stove, only the ash of burned memories remained."
    "Now, I'm the only one left here."
    $ grant_achievement_once("ACHIEVEMENT_10")
    "And the decision can only be mine to make."
    "The doctor's disappearance showed I'd come to terms with reality."
    "Have I learned it all—everything I had to know, and everything I wanted to know?"
    "Am I ready to go on living like this?"
    pause 2.0
menu:
    "是":
        jump shi
    "否":
        jump fou

label shi:
    
    play music bgm_huiyi fadein 1.0
    $ hide_avatar_temporarily()
    "Everything has an explanation; everything has a cause."
    "It was this chain of cause and effect that brought me back here, and I'm here only to bring it to an end."
    "Now I have my reasons, and that's enough."
    $ set_avatar("yulin","ce_minzui")
    voice YL_315
    Yulin "Mm-hmm, she's still in there... All we can do is let her think it through herself."
    voice YL_316
    Yulin "If she can work it out herself, then—"
    play sound "audio/effect/kaimensheng.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    show yulin jingya at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_317
    Yulin "Hebai?"
    $ hide_avatar_temporarily()
    "Yulin froze mid-call; her gaze fled toward the window again and again, but in the end it couldn't escape."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_318
    Yulin "So... is there something you wanted to say to me?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_605
    Chuhebai "I want to go home and rest for a while."
    "Yes. Since things have come to this..."
    "What's the point of clinging to illusions of the past?"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_319
    Yulin "Go home? Oh, do you want me to call Sister Wu, or—"
    hide yulin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Yulin was slightly taken aback, but I didn't respond—I just headed downstairs."
    "Running away may be shameful, but it works. Right now, I am Chuhebai—Chuhebai with a clear, unburdened mind."
    "The past was me, the amnesia was me, the present is me—Chuhebai is Chuhebai."
    "And the Lamplighter... isn't Yuxin either—just the Lamplighter."
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Downstairs, the sunlight was just right."
    "I flagged down the first taxi that pulled up beside me."
    "The taxi drove past flowerbeds, the aquarium, and the glittering shoreline, then slipped into a tunnel with no end in sight."
    scene bg black onlayer background with dissolve
    "The light vanished in an instant. Darkness pressed in until I could hardly catch my breath—and at last I shouted that name."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_606
    Chuhebai "Lamplighter!"
    $ hide_avatar_temporarily()
    "I called out that name."
    play sound "audio/effect/kaisuo.mp3"
    "Click."
    scene CG12 onlayer background with dissolve
    "The world lit up again."
    voice DDR_405
    Diandengren "Missed me... hmm?"
    "I rushed forward and threw my arms around her."
    "Her touch, her warmth, her voice—even though I knew she had no physical form, I had never been more certain that she truly existed."
    voice DDR_406
    Diandengren "Hey, hey."
    "The Lamplighter seemed to want to keep teasing me."
    voice DDR_407
    Diandengren "I was just leaving—"
    voice CHB_608
    Chuhebai "Don't leave!"
    voice DDR_408
    Diandengren "Huh? But—"
    voice CHB_609
    Chuhebai "I said, don't leave!"
    "I held her tightly, tightly, wanting to mistake the lingering warmth of her body for the warmth of the sun."
    "She froze for a moment."
    voice DDR_409
    Diandengren "I understand..."
    "Then she gently drew my head into her arms."
    voice DDR_410
    Diandengren "I promise you, I'll never leave you again."
    voice DDR_411
    Diandengren "Never again."
    #结局一
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene jiejuyi onlayer background with dissolve
    $ renpy.pause(100,hard  = True)
    scene black onlayer background
    pause 2.0

    scene fj 31 onlayer background with dissolve
    $ quick_menu = True
    window show
    $ hide_avatar_temporarily()
    "……In light of Director Chu Hebai's contributions to 【Red Sea Project】, Director Chu was ultimately awarded the title of 【Apostle】."
    "And yet she repeatedly insisted that it wasn't her achievement alone; without the Lamplighter's help, she never could have done any of it."
    "However, no one knew who the Lamplighter truly was, which made Director Chu Hebai's words all the more enigmatic……"
    $ grant_achievement_once("ACHIEVEMENT_11")
    "—《Apostle Declassified——Untold Stories》　Kepler Culture & Entertainment Publishing House"
    stop sound
    stop music
    window hide
    $ quick_menu = False

    $ mark_ending("ending_b")
    
    scene bg jiejuer onlayer background with dissolve
    pause 5.0    
    
    scene bg black onlayer background with dissolve
    pause 3.0



    return

label fou:
    
    play music bgm_yuxin fadein 1.0
    $ hide_avatar_temporarily()
    "I'd already gotten an explanation."
    "Chu Heyu and Yu Lin told me everything they could."
    "But was an explanation really all I wanted?"
    "Who exactly was injected with 【Jingwei Drug】?"
    "That phantom with a piece missing……"
    "………………"
    "…………"
    "……"
    "I walked to the fireplace and sifted through the ashes."
    scene fj 27 onlayer background with dissolve
    "At last, the charred iron door came into view."
    play sound "audio/effect/kaimensheng.mp3"
    "Click!"
    scene bg black onlayer background with dissolve
    "Then came a long corridor, stretching on with no end in sight."
    play sound "audio/effect/zoulu.ogg" loop
    "A red warning light blinked at the entrance, but the further in I went, the dimmer it grew, until the world was swallowed by darkness."
    $ set_avatar("chuhebai","youyu")
    voice CHB_610
    Chuhebai "‘Your planet is so small that you can circle it in three steps.’"
    $ hide_avatar_temporarily()
    "I kept walking, recalling the fairy tale Yu Xin had once read to me."
    $ set_avatar("chuhebai","youyu")
    voice CHB_611
    Chuhebai "‘Just walk slowly, and you can stay in the sunlight the whole time.’"
    $ hide_avatar_temporarily()
    "Footsteps ricocheted through the corridor, wavered, and finally—"
    stop sound
    $ set_avatar("chuhebai","youyu")
    voice CHB_612
    Chuhebai "‘When you want to rest, you just walk like this... Then the daylight lasts as long as you want it to...’"
    "A green light appeared in front of me."
    "But I soon realized it wasn't a green light—it was a life-support unit."
    "And what was preserved inside was—"
    $ set_avatar("chuhebai","beishang")
    voice CHB_613
    Chuhebai "...The Lamplighter."
    scene CG13_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "My legs went weak, but the person behind me caught me and helped me up."
    voice DDR_412
    Diandengren "People like me love nothing more than sleep."
    Chuhebai "……"
    voice CHB_614
    Chuhebai "...What bad luck."
    voice DDR_413
    Diandengren "Yeah..."
    "The Lamplighter walked up to the device, stared for a moment at the emptiness in her chest, then finally turned back."
    voice DDR_414
    Diandengren "...What bad luck."
    voice DDR_415
    Diandengren "...You found me, but I hadn't woken up yet."
    "At that, the Lamplighter gave a wry smile."
    voice DDR_416
    Diandengren "At this point, the 'kiss the princess—she wakes up' trope isn't going to work, you know."
    voice CHB_615
    Chuhebai "So... why?"
    voice DDR_417
    Diandengren "Why?"
    "The Lamplighter tilted her head, as if she'd been asked something unbelievable."
    voice CHB_616
    Chuhebai "Who are you? Why are you here? Why are you missing a heart? And why do I... know this place?"
    voice DDR_418
    Diandengren "That's a few too many questions..."
    "The Lamplighter's eyes darted about, and she sat down in front of me."
    voice DDR_419
    Diandengren "Yeah, how should I explain it to you?"
    voice DDR_420
    Diandengren "The story might be a bit long, but to be precise—"
    "She took a deep breath and looked me straight in the eye."
    voice DDR_421
    Diandengren "I'm the first recipient of 【Project Jingwei】—【Sample】? 【Patient Zero】? And—your 【Donor】."
    voice CHB_617
    Chuhebai "Donor?"
    "That word left me a little dazed."
    "But the Lamplighter was unusually serious."
    voice DDR_422
    Diandengren "You remember when we first met, right?"
    voice CHB_618
    Chuhebai "You mean—"
    voice DDR_423
    Diandengren "Me..."
    "The Lamplighter pointed at herself inside the device."
    voice DDR_424
    Diandengren "...and you."
    scene bg white onlayer background with dissolve
    "I tried to say something, but the moment I opened my mouth, my vision was slowly swallowed by white light."
    scene bg xinlikaidaoshi_huiyi onlayer background with dissolve
    "Then I was back in the counseling room again, that little room."
    show chuhebai you_yansu at stand_left onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Yuxin tilted her head slightly and winked at me."
    show yuxin weixiao at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_426
    Yuxin "Nice to meet you, I'm Yuxin!"
    $ set_avatar("chuhebai","you_yansu")
    XiaoChuhebai "……"
    voice CHB_kid_341
    XiaoChuhebai "...You bunch of—"
    $ set_avatar("yuxin","weixiao")
    voice DDR_427
    Yuxin "...Bunch of what?"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_342
    XiaoChuhebai "Anti-human scum! Psychos! Sociopaths!!"
    hide chuhebai onlayer role with dissolve
    hide yuxin onlayer role with dissolve
    play sound "audio/effect/zhuozi.mp3"
    $ hide_avatar_temporarily()
    "Bang!"
    scene bg black onlayer background with dissolve
    pause 1.0
    scene CG13_01 onlayer background with dissolve
    voice DDR_428
    Diandengren "Between you and me... I actually asked for this meeting."
    voice CHB_619
    Chuhebai "...Why?!"
    voice DDR_429
    Diandengren "Because I have to know which girl's chest my heart will be beating in, right?"
    scene CG13_02 onlayer background with dissolve
    "She reached out a finger and lightly tapped my chest, right over my heart."
    voice DDR_430
    Diandengren "It's beating in you—I'm so glad."
    scene bg xinlikaidaoshi_huiyi onlayer background with dissolve
    show chuhebai you_yansu at stand_middle onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_344
    XiaoChuhebai "I checked, and that girl is Yulin's little sister!!"
    voice CHB_kid_345
    XiaoChuhebai "You'd better explain exactly what's going on here, or else—"
    $ hide_avatar_temporarily()
    Chulaoyezi "This was an agreement between me and the late Vice President Yu..."
    show chuhebai you_jingya onlayer role with dissolve
    $ set_avatar("chuhebai","you_jingya")
    voice CHB_kid_346
    XiaoChuhebai "I..."
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    XiaoChuhebai "……"
    voice CHB_kid_347
    XiaoChuhebai "I'd thought of it, but I couldn't bring myself to believe that was your answer..."
    $ hide_avatar_temporarily()
    Chulaoyezi "You must understand—you're the heir to the Chu Group, and your physical health is one of the Chu Group's most important assets."
    Chulaoyezi "If you don't live as long as projected, the company will face internal strife and external enemies."
    Chulaoyezi "By then, it won't just be a loss of money on paper—it could very well be countless lives."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_348
    XiaoChuhebai "My parents died in Folonia—I don't need you to tell me that!"
    voice CHB_kid_349
    XiaoChuhebai "Looking back now, if it weren't for the heir business, you wouldn't have come to see me at all, would you?"
    voice CHB_kid_350
    XiaoChuhebai "And now you're using that title to pressure me—if I weren't the heir, you'd never say any of this."
    voice CHB_kid_351
    XiaoChuhebai "If I weren't the heir, you wouldn't care whether I lived or died, would you?"
    $ hide_avatar_temporarily()
    Chulaoyezi "...Necessary sacrifices always have to be made."
    show chuhebai you_beishang onlayer role with dissolve
    $ set_avatar("chuhebai","you_beishang")
    voice CHB_kid_352
    XiaoChuhebai "You don't have a damn ounce of humanity in you!"
    $ hide_avatar_temporarily()
    Chulaoyezi "I can be humane, but you know as well as I do: this isn't just my company, and it isn't just my family."
    Chulaoyezi "And you—you're not yourself anymore."
    $ set_avatar("chuhebai","you_beishang")
    voice CHB_kid_353
    XiaoChuhebai "Then let this lunatic family fall apart—I might as well be dead, too!"
    hide chuhebai onlayer role with dissolve
    play sound "audio/effect/zhuozi.mp3"
    $ hide_avatar_temporarily()
    "Bang!"
    scene CG13_02 onlayer background with dissolve
    voice DDR_431
    Diandengren "It's only natural that you don't have me in your memories of the mansion. I wasn't there—I was at the hospital."
    voice DDR_432
    Diandengren "And you spent far more time in the hospital office than you did at the mansion."
    "The Lamplighter chuckled softly as he spoke."
    voice DDR_433
    Diandengren "Honestly, back then you looked... really hard to handle."
    scene CG13_01 onlayer background with dissolve
    voice DDR_434
    Diandengren "Like glass—hard, clear, and sparkling, but everyone was afraid you'd shatter at the slightest touch."
    voice DDR_435
    Diandengren "Sometimes I wondered why you never chose to escape all this, when it would have been so easy for you."
    voice DDR_436
    Diandengren "I've talked it over with you countless times, too. The longing in your eyes was plainly real."
    voice DDR_437
    Diandengren "Later, I learned that what bound you wasn't space."
    voice DDR_438
    Diandengren "It was the responsibility on your shoulders."
    scene bg xinlikaidaoshi_huiyi onlayer background with dissolve
    show yuxin weixiao at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_439
    Yuxin "Yoo-hoo! I'm here to hang out with you—Hebai, you there?"
    show chuhebai you_nanbeng at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_nanbeng")
    voice CHB_kid_354
    XiaoChuhebai "Oh..."
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_440
    Yuxin "So cold—at least say something back."
    show chuhebai you_tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","you_tanqi")
    voice CHB_kid_355
    XiaoChuhebai "Once I'm back in my hospital room and lying down, I'll have the energy to answer you. Let me finish reading this file first."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_441
    Yuxin "Then let me see what file could be more interesting than me—"
    show chuhebai you_nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","you_nanbeng")
    voice CHB_kid_356
    XiaoChuhebai "No, you—"
    play sound "audio/effect/daji.mp3"
    $ hide_avatar_temporarily()
    "Rustle!"
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_442
    Yuxin "...【Project Jingwei】?"
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_357
    XiaoChuhebai "Vice President Yu's project."
    voice CHB_kid_358
    XiaoChuhebai "It's a drug originally developed to treat your illness and restore your bodily functions."
    voice CHB_kid_359
    XiaoChuhebai "But during development, they discovered it also had a powerful stasis effect, so testing was fast-tracked."
    voice CHB_kid_360
    XiaoChuhebai "And now... I need to convince the board to invest more money in it."
    voice CHB_kid_361
    XiaoChuhebai "If it succeeds, this project's impact on the company will be immeasurable."
    $ set_avatar("yuxin","jingya")
    voice DDR_443
    Yuxin "And I won't have to die?"
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_362
    XiaoChuhebai "You won't."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_444
    Yuxin "What about you?"
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_363
    XiaoChuhebai "I can die as a human being."
    XiaoChuhebai "……"
    voice CHB_kid_364
    XiaoChuhebai "I know that sitting in this seat will make me less and less human. After all, power devours whoever holds it."
    voice CHB_kid_365
    XiaoChuhebai "But all I want is to die as a human before I'm devoured into a monster."
    hide yuxin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    pause 1.0
    scene CG13_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice DDR_445
    Diandengren "Actually, I've thought about that too."
    voice DDR_446
    Diandengren "I even wondered if you were exaggerating, but what happened later made me realize it really wasn't that simple."
    voice DDR_447
    Diandengren "The web of vested interests you carry is so heavy that everyone who looks at you ends up distorted."
    voice DDR_448
    Diandengren "The simplest example... Heyu and my sister both once wanted you dead."
    voice CHB_620
    Chuhebai "I know about Heyu, but Yulin... that's okay, right?"
    voice CHB_621
    Chuhebai "Even if I died out there? Would you be able to live?"
    voice CHB_622
    Chuhebai "At least then I could still pull some strings to help them; if I died, it wouldn't do anyone any good."
    scene CG13_02 onlayer background with dissolve
    voice DDR_449
    Diandengren "If you died out there, I might not survive."
    voice DDR_450
    Diandengren "But if you didn't die, I definitely couldn't go on living."
    voice CHB_623
    Chuhebai "I... why?"
    voice DDR_451
    Diandengren "Right... why is that?"
    "The Lamplighter gazed at me, overcome with emotion."
    voice DDR_452
    Diandengren "At first, even I didn't quite understand."
    voice DDR_453
    Diandengren "But think about it: not understanding is best; not understanding is what makes us happiest."
    voice DDR_454
    Diandengren "Do you remember? Our last outing."
    scene bg bingfang_huiyi onlayer background with dissolve
    show chuhebai you_miyanxiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_366
    XiaoChuhebai "Yuxin!!!"
    play sound "audio/effect/daji.mp3"
    $ hide_avatar_temporarily()
    "Swish!"
    "I tossed the trial report into the air, leaving Yuxin, still sipping porridge in her hospital room, a little bewildered."
    show yuxin ce_jingya at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","ce_jingya")
    voice DDR_455
    Yuxin "What's wrong? Is it good news?"
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_367
    XiaoChuhebai "Good news! Great news!!"
    voice CHB_kid_368
    XiaoChuhebai "The first prototype of 【Project Jingwei】 is ready! If the data checks out, it should be able to treat your illness!"
    voice CHB_kid_369
    XiaoChuhebai "And now... I want to celebrate!"
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_456
    Yuxin "Now?"
    $ hide_avatar_temporarily()
    "Yuxin stared at the porridge in her bowl for a moment, lost in thought."
    show chuhebai you_weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_370
    XiaoChuhebai "Come on!"
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_457
    Yuxin "Go... where?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_371
    XiaoChuhebai "Anywhere at all!"
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_458
    Yuxin "What?"
    show chuhebai you_miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","you_miyanxiao")
    voice CHB_kid_372
    XiaoChuhebai "To the farthest place in the world!!!"
    hide yuxin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    pause 1.0
    scene CG13_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice DDR_459
    Diandengren "Before we got on, we bought tons and tons of snacks—little steamed buns, chips, cookies, we got loads of all of them."
    voice DDR_460
    Diandengren "Then we boarded the train together, and when we got on, I had to teach you how to use the ticket gate before you could figure it out."
    voice DDR_461
    Diandengren "And after that—"
    scene bg huochexiang_huiyi onlayer background with dissolve
    show yuxin ce_duzui at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_462
    Yuxin "Hebai, is this your first time leaving that place?"
    show chuhebai you_yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_373
    XiaoChuhebai "...Mm."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_463
    Yuxin "Aw, don't be so nervous! I know what it's like to run away from home for the first time—"
    $ hide_avatar_temporarily()
    "Yuxin said, stuffing chips into her mouth as she spoke."
    $ set_avatar("yuxin","weixiao")
    voice DDR_464
    Yuxin "—But even so, you've got to set a goal, right? Which station are we getting off at?"
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_374
    XiaoChuhebai "I'm not getting off."
    show yuxin ce_huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_465
    Yuxin "You do know that with a train, you can ride to the last stop and then ride all the way back, right?"
    voice DDR_466
    Yuxin "Which means the more you don't want to get off, the more you'll end up back where you started, see?"
    show chuhebai you_sikao onlayer role with dissolve
    $ set_avatar("chuhebai","you_sikao")
    voice CHB_kid_375
    XiaoChuhebai "Then... the last stop."
    show yuxin jingya onlayer role with dissolve
    $ set_avatar("yuxin","jingya")
    voice DDR_467
    Yuxin "No way... Do you hate that place that much?"
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_376
    XiaoChuhebai "Yeah. A lot."
    $ hide_avatar_temporarily()
    "I laid my head on the table and stared blankly at the scenery outside the window."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_377
    XiaoChuhebai "A whole lot."
    show yuxin ce_duzui onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_468
    Yuxin "Miss Chu, you..."
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_378
    XiaoChuhebai "I know, I'm being willful... and don't you call me that again."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_469
    Yuxin "Got it, got it. That temper of yours."
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_379
    XiaoChuhebai "I know I'm being willful..."
    XiaoChuhebai "……"
    voice CHB_kid_380
    XiaoChuhebai "...Yuxin."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_470
    Yuxin "I'm right here."
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_381
    XiaoChuhebai "Have you ever thought about what you'll do once you're discharged?"
    show yuxin ce_sikao onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_471
    Yuxin "Mm... That's a pretty complicated question."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_472
    Yuxin "I guess I'll open a flower shop after all—fill it with loads of Endless Summer hydrangeas, the kind that'll make my sister gasp when she sees them."
    $ hide_avatar_temporarily()
    "I glanced at Yuxin; her eyes sparkled as she looked out the window."
    show chuhebai you_youyu onlayer role with dissolve
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_382
    XiaoChuhebai "Then, in the middle of all this busyness, may I ask you to do one thing for me?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_473
    Yuxin "Of course. What is it?"
    $ set_avatar("chuhebai","you_youyu")
    voice CHB_kid_383
    XiaoChuhebai "Kill me, or let me die."
    show yuxin jingya onlayer role with dissolve
    $ hide_avatar_temporarily()
    "At that, Yuxin's expression froze."
    show chuhebai you_yansu onlayer role with dissolve
    $ set_avatar("chuhebai","you_yansu")
    voice CHB_kid_384
    XiaoChuhebai "If I'm still alive, I'll need the heart in your chest."
    voice CHB_kid_385
    XiaoChuhebai "Even if your illness is cured, someone will find a way to cut your life short."
    voice CHB_kid_386
    XiaoChuhebai "I know I have no say in my own life or death right now, but... please."
    voice CHB_kid_387
    XiaoChuhebai "I don't want to become that kind of monster."
    show yuxin ce_sikao onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_474
    Yuxin "……"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_475
    Yuxin "...Okay."
    voice DDR_476
    Yuxin "But first, we have to see all the ends of the world."
    voice DDR_477
    Yuxin "Caterriland, Fronia, outer space, the Milky Way, the universe!"
    voice DDR_478
    Yuxin "Only after you've seen all this with me will I allow your death."
    $ hide_avatar_temporarily()
    hide chuhebai onlayer role with dissolve
    hide yuxin onlayer role with dissolve
    pause 1.0
    scene CG13_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice DDR_479
    Diandengren "If only days like this could last forever."
    voice DDR_480
    Diandengren "That's what I think, and I know you think the same."
    voice DDR_481
    Diandengren "But then, the 【Great Collapse】 came."
    voice CHB_624
    Chuhebai "There was only one vial of 【Jingwei Serum】."
    "Meaning only one person could survive, and given who I am, it had to be me."
    voice DDR_482
    Diandengren "But it was for me."
    "But the Lamplighter told me something that left me a bit puzzled."
    voice DDR_483
    Diandengren "For your illness, the 【Jingwei Serum】 can only keep it in stasis; after that, you still can't escape death."
    voice CHB_625
    Chuhebai "Then how did I—"
    voice DDR_484
    Diandengren "First, they stabilized my condition, then transplanted my heart into you."
    voice CHB_626
    Chuhebai "But if the heart is still alive, doesn't that prove you're still alive? How can—"
    voice DDR_485
    Diandengren "Yes. At least I'm still alive."
    "The Lamplighter stood up and looked at the version of himself inside the device before him."
    voice DDR_486
    Diandengren "But what good is that?"
    scene CG10 onlayer background with dissolve
    voice CHY_KID_099
    XiaoChuheyu "Notify Surgery. Prepare for a heart transplant."
    voice YL_kid_119
    XiaoYulin "No!! Yuxin's still alive, she—"
    voice CHY_KID_100
    XiaoChuheyu "She's only still alive because the 【Jingwei Serum】 is keeping her hanging on by a thread; even if she wakes, with her injuries her survival rate is barely three percent!"
    voice CHY_KID_101
    XiaoChuheyu "And while the 【Jingwei Serum】 is in effect, it greatly increases the transplant success rate. This is our only chance!"
    voice CHY_KID_102
    XiaoChuheyu "Fifty percent versus three percent—so which one are you betting on??"
    voice YL_kid_118
    XiaoYulin "But Yuxin is still alive..."
    voice CHY_KID_103
    XiaoChuheyu "……"
    voice CHY_KID_104
    XiaoChuheyu "...Hebai is too."
    voice CHY_KID_105
    XiaoChuheyu "Yulin, get out."
    voice CHY_KID_106
    XiaoChuheyu "I'll take responsibility. If you need to hate someone... hate me."
    voice YL_kid_117
    XiaoYulin "But—"
    voice CHY_KID_107
    XiaoChuheyu "Do you really think I was the only one who made this decision? This hospital belongs to the Chu family. You know you can't stop this."
    voice CHY_KID_108
    XiaoChuheyu "So... get out."
    scene CG13_01 onlayer background with dissolve
    voice DDR_487
    Diandengren "After that, my sister often came here—to this room."
    voice DDR_488
    Diandengren "To everyone else, I am the world's only 【Zero Sample】 of the 【Jingwei Project】. I must be here."
    voice DDR_489
    Diandengren "But to my sister... she just wanted to talk to me."
    voice DDR_490
    Diandengren "And much later, Heyu and my sister went to great lengths to get you out of your cage."
    voice DDR_491
    Diandengren "I don't know what they did in between, but for the two of them to take control of the family together and make this happen, they must have come a long way."
    voice DDR_492
    Diandengren "Especially given how bloody and cruel the early struggles were."
    voice CHB_627
    Chuhebai "Then... what about me?"
    "My voice sounded like it was coming from far away."
    voice DDR_493
    Diandengren "You became a monster—at least, that's what you thought."
    voice DDR_494
    Diandengren "You barely ate, barely drank, didn't want to speak, and yet you couldn't die, because—"
    scene CG13_02 onlayer background with dissolve
    "She tapped my chest."
    voice DDR_495
    Diandengren "I'm still here."
    voice DDR_496
    Diandengren "You are the continuation of my life."
    voice DDR_497
    Diandengren "You didn't know how to keep living, so you went to the old man and made the most selfish request of your life."
    voice DDR_498
    Diandengren "Let me forget all of this, or let me die."
    voice CHB_628
    Chuhebai "If that's the case... then... who are you?"
    "She still appeared before me, alive and smiling."
    voice DDR_499
    Diandengren "I remember someone once said."
    scene CG13_01 onlayer background with dissolve
    "As the Lamplighter spoke, she paced around the room, then sat down not far away."
    voice DDR_500
    Diandengren "Memory is hidden in human blood, and my blood flows through you as well."
    voice DDR_501
    Diandengren "So it's possible that you are me, and my memories flow through your veins."
    voice DDR_502
    Diandengren "Of course, I could also be a ghost only you can see, come to claim your life."
    voice DDR_503
    Diandengren "Or maybe I'm a product of the old man's hypnosis, a compensation created by your mind."
    voice CHB_629
    Chuhebai "Yu Xin!"
    scene bg huanghun onlayer background with dissolve
    play sound "audio/effect/suiboli.mp3"
    $ hide_avatar_temporarily()
    "A sound like shattering glass rang out, and the sunset glow flooded into the room."
    "The light was so warm—so warm it made you want to cry."
    $ set_avatar("yuxin","weixiao")
    voice DDR_504
    Diandengren "I am only the Lamplighter."
    $ hide_avatar_temporarily()
    "The Lamplighter was already sitting on the windowsill, the setting sun tracing a gilded edge around her."
    $ set_avatar("yuxin","weixiao")
    voice DDR_505
    Diandengren "Now, you understand everything."
    voice DDR_506
    Diandengren "Now, I return my power to you."
    voice DDR_507
    Diandengren "Now, it is time to say goodbye."
    $ hide_avatar_temporarily()
    "As she spoke, she gently leaned her body backward."
    $ set_avatar("yuxin","weixiao")
    voice DDR_508
    Diandengren "Let's meet again in the far, far future—huh?"
    scene CG14_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice CHB_630
    Chuhebai "You're not allowed to go!"
    "I grabbed her hand. She looked up at me, a little lost."
    voice DDR_509
    Diandengren "...Hebai?"
    voice DDR_510
    Diandengren "……"
    voice DDR_511
    Diandengren "...You know this means nothing."
    voice CHB_631
    Chuhebai "I know!!!"
    "Her illusory body grew heavier and heavier in my hands."
    "So this is how heavy someone is about to be lost."
    voice CHB_632
    Chuhebai "But if I don't save you... then how can I... save myself??!"
    "Yu Xin, you, me—we are three in one."
    "How could I ever abandon myself?"
    voice DDR_512
    Diandengren "Letting go is how you save yourself."
    scene CG14_02 onlayer background with dissolve
    voice CHB_633
    Chuhebai "You are the only thing I want."
    "The Lamplighter froze for a moment."
    "Then, suddenly, she smiled."
    voice DDR_513
    Diandengren "...Don't be childish, dear."
    voice DDR_514
    Diandengren "You still have to see the world on my behalf."
    voice CHB_634
    Chuhebai "But..."
    voice DDR_515
    Diandengren "You've been to Lightland, you've been to Pholonia, you've been to Catrilan too."
    voice DDR_516
    Diandengren "But there's still the solar system, the galaxy, the whole universe."
    voice CHB_635
    Chuhebai "But I want to see it with you!"
    voice DDR_517
    Diandengren "I've been watching all along."
    "The Lamplighter pointed to her own heart."
    voice DDR_518
    Diandengren "Remember? I'm inside your body, and you're inside my heart."
    voice CHB_636
    Chuhebai "But—"
    "I wanted to say more, but the Lamplighter simply closed her eyes, quiet and still."
    scene CG14_03 onlayer background with dissolve
    voice DDR_519
    Diandengren "Someone like me loves nothing more than sleep."
    voice DDR_520
    Diandengren "Let go. Your Lamplighter is tired."
    "The word \"tired\" finally made me understand."
    "Through all those countless days and nights, she stayed by my side, lighting my lamp, showing me the way, catching me every time I fell apart."
    "Now, she only wanted to rest."
    "And it was time I learned to walk forward on my own."
    "I had accepted the 【me who fled】—now it was time to accept the 【me who understands】."
    "……"
    voice CHB_637
    Chuhebai "...Tell me—will we meet again?"
    voice DDR_521
    Diandengren "We will."
    "She turned into motes of light and scattered into the evening glow."
    voice DDR_522
    Diandengren "Where the world is closest to you."
    voice DDR_523
    Diandengren "And where the world is farthest from you."
    stop music
    scene bg huanghun onlayer background with dissolve
    "The sky was so clear it made me want to cry."
    $ grant_achievement_once("ACHIEVEMENT_12")
    "I pressed a hand to my chest. My heart was still beating."
    "Once. Then again."
    "So vivid. So real."
    #结局三
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene jiejuer onlayer background with dissolve
    $ renpy.pause(98,hard  = True)
    scene black onlayer background
    pause 2.0
    scene fj 32 onlayer background with dissolve
    $ quick_menu = True
    window show
    "...When Director Chu Hebai passed away, in accordance with the final wish of this person who had made great contributions to all humanity,"
    "her ashes were carried by a deep-space probe into the uncharted depths of the cosmos."
    "She said she wanted to see the edge of the world. In life, she was always on the road—and in death, she remains on it still..."
    $ grant_achievement_once("ACHIEVEMENT_13")
    "—From \"Apostle Declassified: The Untold Stories,\" Kepler Culture & Entertainment Publishing House"
    pause 2.0
    stop sound
    stop music
    window hide
    $ quick_menu = False

    $ mark_ending("ending_c")

    scene bg jiejusan onlayer background with dissolve
    pause 5.0

    scene bg black onlayer background with dissolve
    pause 3.0
    $ persistent.game_cleared = True
    $ renpy.save_persistent()


    return

label true_route:
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0
    play music bgm_yayi fadein 2.0
    scene bg chenei onlayer background
    window show
    $ quick_menu = True

    show wujie beishang at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_001
    Wujie "Please accept my condolences."
    voice WJ_002
    Wujie "Second Miss..."
    $ hide_avatar_temporarily()
    "Sister Wu, from as far back as I can remember, she was already employed by my family's security department."
    "In my memory, she was always cheerful and open-hearted, even a bit of a heroine in bearing—but right now her voice was close to tears."
    $ set_avatar("wujie","beishang")
    voice WJ_003
    Wujie "Your grandfather—he was a good man."
    hide wujie onlayer role with dissolve
    $ hide_avatar_temporarily()
    "The old man has passed away."
    "This seemed to be a very big thing—big enough that even this world on the verge of collapse hit pause for it."
    "In the stifling rain, the golden city of my memory seemed to have faded to black and white, without a trace of color left."
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_001
    Diandengren "Do you still remember this place?"
    $ hide_avatar_temporarily()
    "But the Lamplighter didn't seem to care about any of that, merely pointing to a shopfront outside that had long since become ruins."
    "In the middle of the rubble was a white flower, and behind the flower a long-faded sign."
    "\"House-Special Beef Noodle Soup\"—the character for \"noodle\" had nearly rusted away."
    $ set_avatar("yuxin","weixiao")
    voice DDR_002
    Diandengren "When you left, the last meal you had was here."
    $ grant_achievement_once("ACHIEVEMENT_14")
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Yes, this is one of the few images left in my brain since I lost my memory."
    "The old man was there then, and Sister Wu, and the Lamplighter too."
    "I even remember the heat steaming up from the pot at the doorway washing over my face—that warm, cozy feeling."
    show wujie beishang at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_004
    Wujie "I'm sorry... since the \"Collapse\" began, everything has changed so much."
    $ hide_avatar_temporarily()
    "Sister Wu noticed my gaze, but she wasn't going to explain much."
    "Yes, this isn't something worth explaining at length."
    "Everyone knew the world was collapsing; the ever more frequent earthquakes had long since become the norm."
    "Buildings judged to be of value would be rebuilt, while worthless ones piled up in memory and rotted like expired food."
    show wujie minzui at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_005
    Wujie "You've been overseas all these years... have you been doing well over there?"
    $ hide_avatar_temporarily()
    "Sister Wu looked at me, and when she found I was looking back, she quickly averted her eyes."
    $ set_avatar("wujie","minzui")
    voice WJ_006
    Wujie "Back then I thought you'd merely gone out for a bit of a break. I never expected it to be... this long."
    $ hide_avatar_temporarily()
    "So long that this city has become unfamiliar to me."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_001
    Chuhebai "I never imagined it either."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_003
    Diandengren "You understood from the very start."
    $ hide_avatar_temporarily()
    "The Lamplighter pointed all this out without a care, and didn't forget to twist the knife—"
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_004
    Diandengren "—Even if Sister Wu didn't understand at first, there's no way she wouldn't have figured it out later."
    $ hide_avatar_temporarily()
    "True. It's not such a complicated question."
    "The old man is getting on in years. He'd have to find a new heir for the group."
    "My parents died long ago, so the heir could only be chosen between me and my cousin—and I had lost my memory."
    "So sending me somewhere at the far ends of the earth was, in fact, a kind of protection for both me and her."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_002
    Chuhebai "Honestly, Cateriland isn't so bad."
    $ hide_avatar_temporarily()
    "And I couldn't even refuse such kindness."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_003
    Chuhebai "After all, it's the world's forefront of engineering technology, with plenty of things you'd never see anywhere else."
    $ hide_avatar_temporarily()
    "What's more, the Cateriland Joint Research Institute is the one that proposed the 'Oracle' plan—and 'Oracle' is practically the only way to deal with the Collapse."
    "No one can turn down the title of 'savior.' Not even me."
    $ set_avatar("wujie","minzui")
    voice WJ_007
    Wujie "That's good... Actually, the eldest miss said she'd go see you whenever she had the time—she even drew up a schedule."
    voice WJ_008
    Wujie "It's just that the master..."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_004
    Chuhebai "I understand. It's not her fault."
    show wujie beishang at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_009
    Wujie "Second Miss..."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_005
    Chuhebai "I understand."
    $ hide_avatar_temporarily()
    "Sister Wu seemed to want to say something in my cousin's defense, but in the end she said nothing."
    "I understood what she was thinking. Sister Wu didn't want me to resent my cousin because of this—in her memory, we had once been inseparable."
    "But now that expectation only made me uncomfortable, because all that remained of my memories of her was a blurry silhouette."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_005
    Diandengren "Well, well—look, a photo."
    hide wujie onlayer role with dissolve
    scene fj 01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The Lamplighter sitting beside me chose that moment to hold the newspaper up in front of me."
    "'The new head of the Chu Biomedical Group announced in grand fashion that she will invest one billion in this city to build a new pharmaceutical factory.'"
    "In the photo she was shaking hands with a city official, her face full of confidence and spirit; only the white flower on her chest reminded me that she too was in mourning."
    $ set_avatar("yuxin","weixiao")
    voice DDR_006
    Diandengren "楚鹤羽，现任楚氏集团CEO，原楚氏集团董事长之侄孙女。"
    $ hide_avatar_temporarily()
    "I looked at the newspaper, while the Lamplighter held another one and read aloud beside me."
    $ set_avatar("yuxin","weixiao")
    voice DDR_007
    Diandengren "By aggressively expanding overseas business, the group's revenue grew nearly tenfold under her leadership, and she was hailed as the rising star of the business world."
    voice DDR_008
    Diandengren "But rumor has it the group's local faction has long been unhappy with her aggressive expansion, and she holds only a quarter of the shares."
    voice DDR_009
    Diandengren "With the head's death, the shares are bound to face a new reshuffling. Who knows how this young leader will—"
    $ hide_avatar_temporarily()
    "I knew the outside world was in turmoil, but right now I couldn't bring myself to care about any of it."
    scene bg chenei onlayer background with dissolve
    play music bgm_youyu fadein 1.0
    $ set_avatar("chuhebai","tanqi")
    voice CHB_006
    Chuhebai "All right, let me rest for a while."
    $ hide_avatar_temporarily()
    "I just felt exhausted."
    show sd_01 at sd onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_010
    Diandengren "Hm?"
    $ hide_avatar_temporarily()
    "The Lamplighter poked half his face out from behind the newspaper."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_011
    Diandengren "Have you really never considered what you might face when you go home?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_012
    Diandengren "When the old man died, the other relatives inherited only the rights to the trust's income. You alone inherited the old man's entire, fully intact share of the company."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_012_1
    Diandengren "Tell me the truth. Have you never once considered that the person in the paper might be you—"
    play sound "audio/effect/daji.mp3"
    show sd_02 at sd onlayer role
    hide sd_01 at sd onlayer role
    $ hide_avatar_temporarily()
    "Slap!"
    "I rolled the newspaper into a paper sword and smacked it against her head."
    $ set_avatar("yuxin","duzui")
    voice DDR_014
    Diandengren "Ah, no, I mean, you—"
    $ hide_avatar_temporarily()
    "I raised the paper sword again, but seeing the Lamplighter cower, I suddenly lost all interest."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_007
    Chuhebai "Sigh..."
    $ hide_avatar_temporarily()
    hide sd_02 at sd onlayer role with dissolve
    scene bg yintian onlayer background with dissolve
    "I tossed aside the paper sword and covered my eyes with my hands."
    $ set_avatar("yuxin","nanguo")
    voice DDR_015
    Diandengren "Hebai?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_008
    Chuhebai "But you know that if it really were me taking over, I'd only end up botching everything, right?"
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_016
    Diandengren "Hebai..."
    $ set_avatar("chuhebai","youyu")
    voice CHB_009
    Chuhebai "……"
    $ set_avatar("chuhebai","youyu")
    voice CHB_010
    Chuhebai "It's fine. I just meant that I don't have the talent for managing a company like this."
    $ hide_avatar_temporarily()
    "Maybe I'm only suited to staying in Carterland, continuing to play the role of a bookworm."
    "Being pulled back into the spotlight like this isn't a blessing for me. If anything, it's torture."
    scene bg chenei onlayer background with dissolve
    show yuxin weixiao at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_017
    Diandengren "You're being far too harsh on Carterland. After all, they really are acting as saviors now—or at least pretending to be."
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_011
    Chuhebai "But that's only because I followed the old man's advice, closed the flower shop before it even opened, and went to the interview."
    $ hide_avatar_temporarily()
    "Chu Heyu sent me a congratulatory email back then, but to me, it was just a matter of solving one problem by escaping into another."
    show yuxin ce_nanguo at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_018
    Diandengren "Are you still upset about the flower shop?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_012
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "I looked at her for a long while before finally finding the words."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_013
    Chuhebai "No. I just can't fully accept this new version of myself, and I don't have the courage to explore my past."
    voice CHB_014
    Chuhebai "As a result, to this day I've lived like a duckweed adrift on this world."
    show yuxin nanguo at stand_right onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_019
    Diandengren "Hebai..."
    show chuhebai beishang at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_015
    Chuhebai "The questions I never got to ask, the home I left behind, and those flowers I threw away with my own hands."
    voice CHB_016
    Chuhebai "I know what they said was right. Their advice was the most rational choice."
    voice CHB_017
    Chuhebai "But people always have roots, don't they? I have to know who I am."
    voice CHB_018
    Chuhebai "This world is slowly falling apart, and the people who know me are starting to die. My parents... my grandfather..."
    voice CHB_019
    Chuhebai "Even I can't help wondering: if one day the last person who knew Chu Hebai is gone, will I cease to exist anywhere at all?"
    $ set_avatar("wujie","minzui")
    voice WJ_010
    Wujie "Miss. We're here."
    hide yuxin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene fj 02 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The slowly moving sedan stopped in response. Sister Wu opened the door, stepped out, and opened an umbrella."
    play music "audio/effect/DaYu.mp3"
    "The memorial hall was at the cemetery. On one side stood a dense forest of cameras and flashbulbs; on the other stretched an endless sea of black umbrellas and black suits."
    "The rain had begun without anyone noticing, pattering densely against the roof of the car."
    "Drip, drip."
    $ set_avatar("yuxin","weixiao")
    voice DDR_020
    Diandengren "Hebai."
    scene fj 03 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The Lamplighter reached over and took my hand, warming my palm."
    $ set_avatar("yuxin","weixiao")
    voice DDR_021
    Diandengren "You have to understand... I will never forget you."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_020
    Chuhebai "I know."
    $ hide_avatar_temporarily()
    "I've never done anything right, but I've never done anything wrong either. After my family left me one by one—"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_021
    Chuhebai "You're the only one still by my side."
    $ hide_avatar_temporarily()
    "I said, then drew a deep breath."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_022
    Chuhebai "Let's go."
    scene bg white onlayer background with dissolve
    $ hide_avatar_temporarily()
    "The world was dyed into a white river by camera flashes, and I walked through it."
    Canjiazhe "Is that the legendary second young miss who never shows her face?"
    Canjiazhe "She's nothing like the rumors. Apart from the crutch, there's nothing particularly memorable about her."
    "The crowd was like a pool of black water, and Wu-jie and I slowly parted it, sending out countless ripples."
    nvl clear
    Canjiazhe_s "Which faction do you think she'll back?"
    Canjiazhe_s "Judging by her background, she ought to lean toward the localist faction, but she was educated overseas, so there's a fair chance she leans toward the overseas faction as well."
    Canjiazhe_s "Catrilan is called overseas, but in truth far too many localists came out of there."
    Kongbai_s "The funeral attendees chatted in twos and threes, making no effort to hide the looks they cast my way."
    Canjiazhe_s "Still, when she arrived, she flew in on Catrilan's official charter—and she's one of Catrilan's people besides."
    Canjiazhe_s "You think Catrilan will use this shareholding shake-up as a chance to meddle in the group's internal decisions?"
    Canjiazhe_s "It wouldn't be the first time they've sent their own envoy."
    nvl clear
    Kongbai_s "Not one of them had ever met me, yet each seemed to know everything about me, discussing every aspect of my life."
    Canjiazhe_s "The old man is dead. So what about her parents?"
    Kongbai_s "Everything."
    Canjiazhe_s "They died in that accident in Fronia eleven years ago. She has no immediate family left alive now."
    Canjiazhe_s "Then the shares should pass to her. Let's hope she doesn't go so far as to demand the chairman's seat."
    nvl clear
    Kongbai_s "……"
    Canjiazhe_s "What's there to fear? Even if she wanted it, the board would never agree."
    Canjiazhe_s "Letting a cripple, a blind woman, and a lunatic to boot inherit the chairman's seat—if word of that got out, the very next day—"
    nvl hide
    nvl clear
    window show
    stop music
    play sound "audio/effect/ShanBaZhang.mp3"
    "Smack!"
    "A sharp crack shattered the low murmur of the funeral, and then reduced it to dead silence."
    scene fj 04 onlayer background with dissolve
    play music "audio/effect/DaYu.mp3"
    "I looked toward the sound. A man in a suit was crouched on the ground clutching his face, curled up in disbelief."
    Canjiazhe "M-Miss Chu??"
    "And the one who had slapped him was exactly the person I'd just seen in the newspaper—"
    $ set_avatar("chuheyu","yansu")
    voice CHY_001
    Chuheyu "Drag him away."
    $ hide_avatar_temporarily()
    "—It was a face almost identical to my own. She was Chu Heyu."
    Baobiao "Yes, ma'am!"
    scene bg yintian onlayer background with dissolve
    "And the bodyguards around her, silent as mountains, wasted no words either—they nodded and hauled the man off the scene like a chick."
    "The people present lined up of their own accord, then formed a semicircle around Chu Heyu."
    Canjiazhe "Greetings, Miss Chu."
    "Everyone bowed slightly. The hall was deathly silent, and every last person held their breath."
    "The rain drifted down over the crowd, proclaiming the supreme authority of the only one holding an umbrella."
    scene bg jiedaoyintian onlayer background with dissolve
    show chuheyu yansu at stand_middle onlayer role with dissolve
    "After making sure no one would miss a word—or dare to—she spoke."
    $ set_avatar("chuheyu","yansu")
    voice CHY_002
    Chuheyu "I'll say this only once."
    voice CHY_003
    Chuheyu "My sister has just returned from Katrland, worn out from the journey."
    voice CHY_004
    Chuheyu "If she fails to sleep well today for any reason, I may well blame all of you here for your idle chatter."
    voice CHY_005
    Chuheyu "Do you all understand?"
    $ hide_avatar_temporarily()
    Canjiazhe "Yes, yes..."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_022
    Diandengren "One command, and all bow their heads—it seems your cousin's grip on the company is quite extraordinary."
    $ hide_avatar_temporarily()
    "And that cousin with the extraordinary grip is now walking toward me."
    "After studying me for a long while, she parted her lips softly."
    hide chuheyu onlayer role with dissolve
    scene CG01 onlayer background with dissolve
    voice CHY_006
    Chuheyu "Hebai..."
    "She said my name, leaning forward slightly to an angle where no one behind her could see her expression."
    voice CHY_007
    Chuheyu "After the memorial service, would you come to my car for a bit?"
    voice CHB_023
    Chuhebai "Huh?"
    "The way she asked caught me off guard."
    voice CHB_024
    Chuhebai "Why?"
    voice CHY_008
    Chuheyu "Because I have lots of teddy bear cookies in my car."
    "As she said it, she smiled like a child sharing a secret hideout with you."
    voice CHY_009
    Chuheyu "Lots and lots."

    window hide
    $ quick_menu = False
    stop sound
    stop music
    scene bg black onlayer background
    pause 3.0
    

    scene bg yidongzhihuizhongxin onlayer background with dissolve
    play music bgm_qingsong fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "Chu Heyu's car came with its own bar, and even a nearly complete office system."
    "Countless screens interwove before me, and the sight felt strangely familiar."
    show yuxin sikao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","sikao")
    voice DDR_022_1
    Diandengren "Isn't this the setup we played with in Katrland's Extreme Environment Division? What was it called again?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_025
    Chuhebai "'Mobile Command Center.'"
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Yes—this thing has no business being in an ordinary commercial vehicle; it's meant to charge into the fray on the front lines of exploration."
    "Without a doubt, Chu Heyu had this thing so she could personally command from the front lines when necessary."
    "And now, this hands-on, decisive female CEO was bent over in front of a cabinet inside the car—"
    show chuheyu ce_kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_010
    Chuheyu "Huh? I remember asking Sister Wu to stock up before..."
    $ hide_avatar_temporarily()
    "—looking for teddy bear cookies for me."
    show chuhebai nanbeng at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_026
    Chuhebai "Actually, you don't have to..."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_011
    Chuheyu "Ah! Found them!"
    $ hide_avatar_temporarily()
    "Then, delighted like a child, she plopped the bag onto the table with a little dance."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_012
    Chuheyu "This is your favorite flavor, right? I remember."
    $ hide_avatar_temporarily()
    "My favorite...?"
    "It was a package I'd never seen before, with a teddy bear I'd never seen waving at me from the front."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_027
    Chuhebai "……"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_013
    Chuheyu "And then pair it with some tea—mm! Just like that!"
    $ hide_avatar_temporarily()
    "There it is again... that familiar feeling."
    "The person before me is clearly talking to me, and yet not talking to me—as if a shadow has wedged itself between us."
    $ set_avatar("yuxin","huangzhang")
    voice DDR_023
    Diandengren "Hebai, if you're feeling uncomfortable—"
    $ hide_avatar_temporarily()
    "Meanwhile, the real shadow immediately sensed something and looked at me with concern."
    "……………………"
    "………………"
    "……"
    play sound "audio/effect/chibinggan.mp3"
    "Crunch."
    "First a faint saltiness, then a faint sweetness melting on the tip of my tongue."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_028
    Chuhebai "Mm... it's the taste I remember."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_014
    Chuheyu "Thank goodness..."
    $ hide_avatar_temporarily()
    "Chuheyu seemed to breathe a sigh of relief, while the Lamplighter slumped helplessly back into the chair."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_024
    Diandengren "You... it's because you're like this that the misunderstanding keeps getting deeper."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_029
    Chuhebai "But making a good impression on the other person isn't a bad thing, is it?"
    voice CHB_030
    Chuhebai "Then..."
    $ hide_avatar_temporarily()
    "I set down the half-eaten cookie."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_031
    Chuhebai "...Let's talk business."
    show chuheyu jingya onlayer role with dissolve
    $ set_avatar("chuheyu","jingya")
    voice CHY_015
    Chuheyu "Business?"
    $ hide_avatar_temporarily()
    "The president's hand, in the middle of brewing tea, paused."
    $ set_avatar("chuheyu","jingya")
    voice CHY_016
    Chuheyu "No, business can wait... it's just that it's been so long, and I was hoping to talk with you more..."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_032
    Chuhebai "I'm amnesiac, frail, can't even stand steadily, and mentally fragile—so fragile that the slightest shock makes me faint."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_033
    Chuhebai "But even so, I wouldn't fail to recognize that this car was made using [Red Sea Technology]."
    $ hide_avatar_temporarily()
    "Meanwhile, off to the side, the Lamplighter was chanting a record, whether intentionally or not."
    $ set_avatar("yuxin","weixiao")
    voice DDR_025
    Diandengren "'Moses stretched out his hand over the sea, and the LORD drove the sea back with a strong east wind all night; the waters divided, and the sea became dry land.'"
    $ set_avatar("chuhebai","yansu")
    voice CHB_034
    Chuhebai "A fully enclosed three-defense system, with communication and cabin environmental recycling capabilities designed for operating in special environments."
    voice CHB_035
    Chuhebai "These are all traces of [Red Sea Technology], and the blueprints for [Red Sea] are still preserved in Caterilan's laboratory—"
    $ hide_avatar_temporarily()
    "Back then, my parents entered Caterilan for further study under the old man's arrangements, and eventually started their own project and got a laboratory of their own."
    "And [Red Sea Technology] was the result of their research at Caterilan."
    "When I dug out the blueprints, there were even their signatures on the edges of the prototype design drawings."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_036
    Chuhebai "Did you really think I hadn't seen these blueprints?"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_017
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "Chuheyu said nothing, only stirring her teacup with a teaspoon, making faint clinking sounds."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_037
    Chuhebai "I thought I was only coming this time to visit the old man's grave, not my parents' as well."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_018
    Chuheyu "As expected... Hebai is Hebai. Even with amnesia, you're not someone who can be easily fooled."
    $ hide_avatar_temporarily()
    "Amid that quiet clinking, I heard a faint, bitter laugh."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_019
    Chuheyu "I really am not suited to playing the emotional card."
    $ hide_avatar_temporarily()
    "She reached out and tapped the keyboard, and the schedule and meeting contents popped up."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_020
    Chuheyu "According to the company schedule, once you return, you'll join the company's board of directors, and according to the will, you'll have thirty percent of the voting rights."
    voice CHY_021
    Chuheyu "Thirty percent is enough to change everything, so... I need you to leave."
    $ hide_avatar_temporarily()
    "Leave?"
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_038
    Chuhebai "Why?"
    $ hide_avatar_temporarily()
    "I thought she would want me to support her."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_022
    Chuheyu "The struggle between the company's domestic faction and overseas faction has nearly reached a fever pitch. The only reason they can coexist peacefully is the deadlock over equity."
    voice CHY_023
    Chuheyu "And your arrival will easily shatter that balance."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_024_old
    Chuheyu "If you choose to support our overseas faction, the domestic medical projects—the ideal the old man champions—will be cut down to only the profitable parts."
    voice CHY_025
    Chuheyu "If you choose to support the domestic faction, nearly two hundred billion dollars' worth of technology, including 【Red Sea Technology】, will be sold off to keep the domestic faction's projects alive."
    voice CHY_026
    Chuheyu "Either choice is an extreme, and either will set the company on an irreversible path."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_026
    Diandengren "‘But if it does come to that, you'd better support the overseas faction’~"
    voice DDR_027
    Diandengren "Otherwise, there'd be no reason to deliberately drive this car out."
    $ hide_avatar_temporarily()
    "The Lamplighter exposed the president's selfish motives, but the president didn't beat around the bush at all."
    $ set_avatar("chuheyu","yansu")
    voice CHY_027
    Chuheyu "For now, I can arrange for you to leave—on the flight in three hours."
    $ hide_avatar_temporarily()
    "As she spoke, she pulled a plane ticket from the drawer and handed it to me."
    show chuheyu ce_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_028
    Chuheyu "What do you think?"
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_039
    Chuhebai "I..."
    $ hide_avatar_temporarily()
    "I looked at the ticket in my hand... first class to Catrilan. She was serious."
    "But was this really the right thing?"
    "I had come—no, returned—to this place precisely because I told myself not to run away."
    "Now Chuheyu has given me a perfect reason to leave, but if I leave now... wouldn't that really be running away?"
    "…………"
    "……"
    play music bgm_yayi fadein 1.0
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_029
    Chuheyu "If you're still hesitating, then forget it."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_040
    Chuhebai "...Huh?"
    $ hide_avatar_temporarily()
    "As she spoke, she pulled the ticket from my hand."
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_030
    Chuheyu "Stay here a while longer. Walk around, look around, and you'll find the answer you're looking for."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_028
    Diandengren "Oh dear... the test failed."
    $ hide_avatar_temporarily()
    "The Lamplighter made an exaggerated face."
    "That's right! This was a test—I only realized it then."
    "The teddy bear cookies earlier were just an appetizer, meant to make me lower my guard—even bringing this car before me was part of it."
    "Then, once I let my guard down, the dagger would be revealed."
    "And the purpose was to test how much I still remembered... no, to test whether I was still Chuhebai."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "Everyone loves Chuhebai, but I am not Chuhebai."
    "Everyone loves Chuhebai, but I am merely the afterimage Chuhebai left behind in this world."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_041
    Chuhebai "Tell me, if it were Chuhebai, what would she do?"
    $ hide_avatar_temporarily()
    "If she really was someone so deeply loved, then surely she would be quite selfless."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_042
    Chuhebai "Would she take the ticket and leave?"
    $ hide_avatar_temporarily()
    "Chuheyu, meanwhile, picked up the cup of tea and studied it for a moment before taking a small sip."
    play music bgm_huiyi fadein 1.0
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_031
    Chuheyu "...No."
    voice CHY_032
    Chuheyu "She would demand the sale of the overseas faction's assets, betting that the domestic faction's projects could keep the company alive."
    voice CHY_033
    Chuheyu "Rather than a slow death, she would rather gamble like Icarus, donning wings made of wax and feathers, even if in the end the wax melts and she plummets to her death."
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_029_01
    Diandengren "That's what she says, but I suspect Chuheyu simply wants to bare her chest before Hebai, hoping Hebai would shoot her."
    voice DDR_030
    Diandengren "To satisfy her own twisted sense of guilt toward Hebai—don't tell me you haven't had similar thoughts."
    $ hide_avatar_temporarily()
    "It's impossible not to have such thoughts, because as soon as I returned here, starting with Sister Wu, they all exude this kind of aura."
    "Their feelings toward me are less pure closeness and more a mix of guilt and love."
    "But I have no way to break it, because it's hard for me to imagine what kind of debt would make Chuheyu think this way."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_043
    Chuhebai "I'm not the Chuhebai you know, I can't make decisions for her."
    $ hide_avatar_temporarily()
    "In the end, I decided to make things clear."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_044
    Chuhebai "I will only act according to my own understanding and conscience, doing what I can and what I want... Would you be sad if I said that?"
    $ hide_avatar_temporarily()
    "If I don't clarify, I'd really hate this vague feeling."
    $ set_avatar("chuheyu","beishang")
    voice CHY_034
    Chuheyu "No, how could I?"
    $ hide_avatar_temporarily()
    "Chuheyu nodded, making an expression that was somewhere between a smile and a cry."
    $ set_avatar("chuheyu","beishang")
    voice CHY_035
    Chuheyu "If the her of the past were the you of today, she would do the same."
    voice CHY_036
    Chuheyu "And rather, that you can be yourself is what everyone hopes for."
    $ set_avatar("chuhebai","yansu")
    voice CHB_045
    Chuhebai "...Everyone?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_037
    Chuheyu "Yes... though there aren't many left now."
    $ hide_avatar_temporarily()
    "As she spoke, she looked out the window; outside was the company headquarters building."
    "Rain streamed down the glass, casting an unreal haze over the world outside."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_038
    Chuheyu "Well then, let me take you to meet an old friend."

    hide yuxin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0
    
    
    scene bg huiyishi onlayer background with dissolve

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    Shangwurenyuan "So looking at the current situation, since this business can still sustain itself, there's no reason— Hello, President Chu."
    "Entering the meeting room, before me was a long conference table, and the business elites in suits were chatting in small groups."
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_031
    Diandengren "Successful people chatting around a massive conference table—it's such a stereotypical big company meeting scene."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_046
    Chuhebai "Tell me about it."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Before the words had even finished, a group of people in white lab coats filed in, each finding their seats."
    "They looked out of place in this setting."
    show chuhebai jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_047
    Chuhebai "Who are they?"
    show chuheyu ce_yansu at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_039
    Chuheyu "They're the domestic faction."
    voice CHY_040
    Chuheyu "The old chairman started out in the medical industry; many of his colleagues from research institutes and hospitals joined him when he went into business."
    voice CHY_041
    Chuheyu "To thank these old comrades, these doctors and researchers were actually given equity shares."
    voice CHY_042
    Chuheyu "At Chu Corporation, the voice of technical staff is no weaker than that of us in suits."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_032
    Diandengren "Not bad, not bad. Finally seeing something interesting about this company."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_043
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "The other businesspeople were preparing meeting materials, while Chuheyu stared fixedly at a seat across from her."
    "A seat clearly covered in dust, as if silently telling a story."
    "But even after the local faction members sat down one after another, and no one remained standing in the meeting room, that seat was still empty."
    $ set_avatar("chuheyu","yansu")
    voice CHY_044
    Chuheyu "Where is Yu Lin?"
    $ hide_avatar_temporarily()
    "No one responded."
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    "Chuheyu lowered her head in silence for a moment, then looked across the table again."
    show chuheyu yansu at stand_middle onlayer role with dissolve
    play music bgm_jinzhang fadein 1.0
    $ set_avatar("chuheyu","yansu")
    voice CHY_045
    Chuheyu "I'm asking, where is Yu Lin?"
    play sound "audio/effect/kaimensheng.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    "Only then did a researcher who looked noticeably young rush in and whisper a few words into the ear of the deputy chair across the table."
    "The deputy chair nodded, then slowly stood up."
    Yanjiurenyuan "Director Yu is currently in surgery and cannot attend the meeting for the time being. As a substitute, I will stand in for Director Yu—"
    show chuheyu shengqi onlayer role with dissolve
    $ set_avatar("chuheyu","shengqi")
    voice CHY_046
    Chuheyu "She didn't come when the old man was dying, didn't come when he passed, and today, on the old man's seventh-day memorial, she didn't come either."
    $ hide_avatar_temporarily()
    "At this point, Chuheyu's voice clearly began to tremble."
    $ set_avatar("chuheyu","shengqi")
    voice CHY_047
    Chuheyu "Is she really that busy?"
    $ hide_avatar_temporarily()
    Yanjiurenyuan "Compared to mourning a life, saving a life is far more important."
    play sound "audio/effect/zhuozi.mp3"
    hide chuheyu onlayer role
    scene fj 05 onlayer background
    "Bang!"
    "Finally, someone from the overseas faction couldn't take it anymore and slammed the table, rising to their feet."
    Shangwurenyuan "Don't push us too far!!"
    "The local faction, too, seemed to have been nursing grievances for a long time."
    Yanjiurenyuan "Who's pushing whom too far? No matter how important the matter is, when it comes to surgery, everything else can wait!"
    Shangwurenyuan "Surgery every day—who are you trying to fool?! Do you have any idea how important today's meeting is?! Can't someone else do the surgery?!"
    Yanjiurenyuan "You're the one trying to fool people—everything's 'important' every day. Aren't you the ones who always do everything under high-sounding pretenses?"
    Dongshihuichengyuan "Silence!! Company meetings have their own rules of procedure!"
    "Someone was still trying their best to maintain order at the meeting."
    Yanjiurenyuan "We don't have that much time to listen to you fabricate numerical traps. There is only one issue we came here to discuss."
    Yanjiurenyuan "When exactly will we get full funding?! The current funding can't sustain our research at all."
    Shangwurenyuan "Wasn't that matter already discussed? Your ideas are completely unrealistic!!"
    "But the order lasted only two seconds before it turned into a quarrel. The whole office was so chaotic it seemed about to be torn apart."
    "I looked at Chuheyu, but she just unhurriedly took a sip of tea from the cup on the table, as if waiting for something."
    "Until—"
    play sound "audio/effect/kaimensheng.mp3"
    "Click!"
    scene bg huiyishi onlayer background with dissolve
    "The main door opened at once. The sound wasn't loud, but it silenced the entire room."
    "The only sound left in the space was the drag of shoe soles across the floor. Then a figure appeared from behind the door."
    show chuheyu yansu at stand_left onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_048
    Chuheyu "Yu Lin."
    $ hide_avatar_temporarily()
    "Her shoes were cloth shoes with no discernible brand. There were still bloodstains on her white coat, and on closer inspection, even food scraps on the cuffs."
    "But for some reason, no matter how I looked, I couldn't make out her face."
    show yulin jingya at stand_right onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_001
    Yulin "Huh?"
    $ hide_avatar_temporarily()
    "That person noticed me too, and walked straight toward me."
    hide chuheyu onlayer role with dissolve
    show yulin jingya at right_to_middle onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_011
    Wujie "Director Yu, this is—"
    $ hide_avatar_temporarily()
    "Wu Jie seemed to hesitate about whether to stop that person, but in the meantime, they had already reached me."
    $ set_avatar("yulin","jingya")
    voice YL_002
    Yulin "...Hebai."
    hide yulin onlayer role with dissolve
    scene CG02_01 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "That person crouched down in front of me, carrying a faint scent of blood."
    voice YL_003
    Yulin "Do you still remember who I am?"
    "And only now did I finally see her face."
    "An exhaustion that couldn't be wiped away, a faint shock and pain, and—"
    voice CHB_048
    Chuhebai "Light... the lamp..."
    "Yes. A face almost identical to the Lamplighter's."
    play music "audio/effect/ErMing.mp3"
    "BZZZZ!!!"
    "And the instant I realized this, a violent ringing erupted in my ears, and my breathing began to fail."
    "The whole world turned into a nauseating red, twisting, spinning—"
    "Slowly carrying me away from this world."
    scene CG02_04 onlayer background
    voice YL_004
    Yulin "What's wrong? Tell me how you feel right now."
    "That person seemed to be laying me flat, trying to do something, but I mustered all my strength and could only say one last sentence."
    voice CHB_049
    Chuhebai "It's... going... dark."

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show

    $ hide_avatar_temporarily()
    "That black curtain pressed down over my eyes, sinking bit by bit."
    "Just as I couldn't breathe and lost all feeling in my body, I felt a warmth in my palm."
    $ set_avatar("yuxin","nanguo")
    voice DDR_033
    Diandengren "It's okay. It's all right now. I'm right here with you."
    voice DDR_034
    Diandengren "I'm right here by your side."
    $ hide_avatar_temporarily()
    "That warm voice wrapped around my consciousness, dragging me bit by bit into the distance."
    "When exactly did all of this begin?"
    scene fj 06 onlayer background with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_035
    Diandengren "'When the little prince and his companions arrived on this planet, they greeted the lamplighter with great respect:'"
    $ hide_avatar_temporarily()
    "Yes. I remember now."
    "The very beginning of my memory started in a hospital room."
    "I lay in bed, drifting in that haze where day and night blurred together, drifting and drifting."
    "Until one day, I suddenly heard her voice—"
    play music bgm_huiyi fadein 1.0
    $ set_avatar("yuxin","weixiao")
    voice DDR_036
    Diandengren "'Good morning—why did you put out your streetlamp just now?'"
    voice DDR_037
    Diandengren "'Good morning. That is an order,' the lamplighter replied."
    voice DDR_038
    Diandengren "'An order?'"
    voice DDR_039
    Diandengren "'To put out my streetlamp'—good evening."
    $ hide_avatar_temporarily()
    "The ceiling was steeped in orange by the setting sun, and the orange room echoed with her voice."
    "And the content of that voice seemed to be a story from The Little Prince, about someone called the Lamplighter."
    $ set_avatar("yuxin","weixiao")
    voice DDR_040
    Diandengren "'Then why did you light it again?'"
    voice DDR_041
    Diandengren "'It's an order,' the lamplighter replied."
    voice DDR_042
    Diandengren "'I don't understand,' said the little prince."
    voice DDR_043
    Diandengren "'There's nothing to understand. An order is an order,' the lamplighter answered. 'Good morning.'"
    voice DDR_044
    Diandengren "And so he put out the streetlamp again."
    voice DDR_045
    Diandengren "Then he wiped his forehead with a handkerchief that had red checks on it."
    voice DDR_046
    Diandengren "'It's a dreadful trade I'm in. It used to be reasonable enough—put out the lamp in the morning, light it at night, and the rest of the time I'd rest by day and sleep by night...'"
    scene bg bingfang_huiyi onlayer background with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_050
    Chuhebai "...Stop reading."
    $ hide_avatar_temporarily()
    "I cut her off, because I already knew how the story ended."
    "The lamplighter would have to light the lamp once a minute and put it out once a minute, never resting."
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_047
    Diandengren "Hm? You don't like this story?"
    $ hide_avatar_temporarily()
    "She seemed a little surprised by that."
    $ set_avatar("chuhebai","beishang")
    voice CHB_051
    Chuhebai "It's just a foolish Sisyphus of a story—a desperate man doing a desperate thing."
    voice CHB_052
    Chuhebai "I hate stories like that."
    $ set_avatar("yuxin","weixiao")
    voice DDR_048
    Diandengren "Is that so... Do you think the lamplighter is pitiful?"
    $ hide_avatar_temporarily()
    "Her tone was so light that it irritated me a little."
    $ set_avatar("chuhebai","beishang")
    voice CHB_053
    Chuhebai "If it were you, would you like a job like that?"
    voice CHB_054
    Chuhebai "Doing nothing but turning a lamp on and off, through time so long it's almost endless."
    $ set_avatar("yuxin","weixiao")
    voice DDR_049
    Diandengren "Hmm—"
    $ hide_avatar_temporarily()
    "That voice lingered for a moment, then finally melted into a soft laugh."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_050
    Diandengren "It might be a little boring at first, but in the end I'd come to love this job."
    $ set_avatar("chuhebai","jingya")
    voice CHB_055
    Chuhebai "Why?"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_051
    Diandengren "Because when the world falls into darkness, there's always a child afraid of the dark, like you, looking for a lamp that can light the way."
    voice DDR_052
    Diandengren "If I can light this lamp for you, that's enough for me."
    $ hide_avatar_temporarily()
    "From then on, she stayed by my side, never leaving."
    "Whether day or night, whether awake or dreaming."
    hide yuxin onlayer role with dissolve
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0
    

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_youxian fadein 1.0
    play sound "audio/effect/yugang.ogg" loop

    window show
    $ quick_menu = True

    
    $ set_avatar("chuheyu","yansu")
    voice CHY_049
    Chuheyu "Hey, stop moving!"
    $ hide_avatar_temporarily()
    "When I came to again, I found myself in a room."
    "An unfamiliar yet familiar ceiling was above me, and if I tilted my neck just slightly, I could see the sky outside the window."
    "The furnishings were utterly ordinary—a desk, a rocking chair, a computer, a sofa. If not for the instruments by the bedside, I'd hardly have guessed this was a sickroom."
    "没记错的话，这里应该是楚氏集团下属医院的VIP病房，设备齐全可满足日常起居。"
    $ set_avatar("chuhebai","jingya")
    voice CHB_056
    Chuhebai "Hm?"
    $ hide_avatar_temporarily()
    "But—was I just hearing things?"
    $ set_avatar("chuheyu","yansu")
    voice CHY_050
    Chuheyu "I told you, don't move. Weren't you the one who said He Bai can't stand the smell of blood? And you still came over like this."
    $ hide_avatar_temporarily()
    "Ah, not a hallucination—it's coming from the direction of the shower."
    $ set_avatar("yulin","buman")
    voice YL_006
    Yulin "But I don't think it smells anymore."
    $ set_avatar("chuheyu","yansu")
    voice CHY_051
    Chuheyu "That's because you've been marinated in it—your nose is dull, that's why you can't smell it! Hey, you're almost thirty, don't act like a kid!"
    $ set_avatar("yulin","buman")
    voice YL_007
    Yulin "I disinfected everything earlier, so this should be fine now, right?"
    $ set_avatar("chuheyu","yansu")
    voice CHY_052
    Chuheyu "The smell of disinfectant won't do either. Close your eyes—one last rinse and I'll let you go!"
    $ hide_avatar_temporarily()
    "Then the water started running in the shower again, and the Lamplighter appeared at the doorway at some point, watching me."
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_053
    Diandengren "Every time I think about how Yulin looks like me, and how Chuheyu looks like you, I get a bad image in my head."
    $ set_avatar("chuhebai","jingya")
    voice CHB_057
    Chuhebai "You hate bathing too?"
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_054
    Diandengren "Not really, but... what kind of relationship is it, exactly, when two people can bathe together?"
    hide yuxin onlayer role with dissolve
    stop sound
    scene bg qingtian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Meanwhile, the water stopped, but the shower room was still noisy."
    $ set_avatar("yulin","buman")
    voice YL_008
    Yulin "Where are my clothes?"
    $ set_avatar("chuheyu","yansu")
    voice CHY_053
    Chuheyu "I had someone take the old ones to the dry cleaner. Wear this."
    $ set_avatar("yulin","buman")
    voice YL_009
    Yulin "My clothes..."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_054
    Chuheyu "The style is exactly the same, isn't it?? I even had them pick it out specially."
    $ set_avatar("yulin","yansu")
    voice YL_010
    Yulin "Old clothes are more comfortable..."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_055
    Chuheyu "You're meeting He Bai soon. Are you sure? Listen to me!"
    $ hide_avatar_temporarily()
    "The bathroom finally quieted down, and then—"
    $ set_avatar("yulin","yansu")
    voice YL_011
    Yulin "Alright, she's about to wake up. I need to go check on her."
    $ set_avatar("chuheyu","jingya")
    voice CHY_056
    Chuheyu "Wait, your hair isn't even—"
    play sound "audio/effect/kaimensheng.mp3" 
    $ hide_avatar_temporarily()
    "Click!"
    scene bg bingfang_baitian onlayer background with dissolve
    "With a crisp snap, the bathroom door opened, and a fragrant cloud of steam billowed out."
    show sd_03 at sd onlayer role with dissolve
    "Yulin grabbed the tablet from the cabinet the moment she stepped out, with Chuheyu chasing after her, hair dryer in hand."
    $ set_avatar("chuheyu","jingya")
    voice CHY_057
    Chuheyu "Ah..."
    $ hide_avatar_temporarily()
    "Then she and I, already sitting up in bed, stared at each other."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_055
    Diandengren "楚氏集团两大boss私下交情莫逆，竟同室而浴！"
    voice DDR_056
    Diandengren "How many tens of thousands of copies do you think a newspaper could sell with this headline?"
    $ hide_avatar_temporarily()
    "I'd buy one, anyway."
    $ set_avatar("chuheyu","huangzhang")
    voice CHY_058
    Chuheyu "Ah... no... let me explain—"
    hide sd_03 at sd onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Chuheyu was still hesitating over where to put the hair dryer, while Yulin had already sat down beside me without batting an eye and pulled over the instrument by my bed."
    show yulin yansu at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_012
    Yulin "How are you feeling? Any nausea, headache, dizziness, anything like that?"
    $ hide_avatar_temporarily()
    "Her voice was calm and professional—it was just the body wash that smelled so good it made me zone out a little."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_058
    Chuhebai "A little dizzy."
    $ set_avatar("yulin","yansu")
    voice YL_013
    Yulin "Then let me run another check. I'm worried the earlier data might be off."
    $ hide_avatar_temporarily()
    "I automatically started to unbutton my shirt so she could attach the electrodes, but Yulin stopped me."
    $ set_avatar("yulin","yansu")
    voice YL_014
    Yulin "Just lie in bed."
    show chuheyu ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_059
    Chuheyu "那台机器是MT20。"
    $ hide_avatar_temporarily()
    "And Chuheyu finally found a place to set down the hair dryer and sat down not far from us."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_058_1
    Chuhebai "MT20？"
    $ hide_avatar_temporarily()
    "I've heard that name before."
    $ set_avatar("chuhebai","jingya")
    voice CHB_058_2
    Chuhebai "The prototype that Catrilan and Chu Medical jointly unveiled at the press conference?"
    $ hide_avatar_temporarily()
    "A device that monitors bioelectric currents senses to diagnose the body's condition in real time, after designing the architecture of the opposite bed."
    "Catrilan had once discussed whether this invention could be applied directly to region-wide area scans, but the proposal was shelved due to ethical concerns."
    $ set_avatar("chuhebai","jingya")
    voice CHB_059
    Chuhebai "Wasn't this thing only released three months ago?"
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_060
    Chuheyu "The hospital you're in is affiliated with Chu BioSciences. All research related to the Chu Group gets put to use here first."
    $ set_avatar("yulin","yansu")
    voice YL_015
    Yulin "Quiet!"
    show chuheyu kuxiao at right_to_right onlayer role with dissolve
    "Chuheyu gave a resigned smile, then withdrew to stand against the wall at the back, silently watching Yulin bustle about in front of me."
    hide chuheyu onlayer role with dissolve
    show yulin minzui at middle_to_right onlayer role with dissolve
    "Before long, Yulin tapped a few keys on the keyboard, then looked up at me with a rather complicated expression."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_061
    Chuhebai "...Doctor?"
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_016
    Yulin "*Sigh*..."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_057
    Diandengren "Oh my, oh my..."
    voice DDR_058
    Diandengren "Your doctor sighing right in front of you—that's a terrifying thing, you know!"
    $ hide_avatar_temporarily()
    "Yulin pushed the device aside, turned to face me, and asked—"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_017
    Yulin "You only eat two meals a day?"
    $ hide_avatar_temporarily()
    "Huh?"
    "That question... seems... more normal than I was expecting?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_062
    Chuhebai "Yes... that's... right..."
    $ set_avatar("yulin","yansu")
    voice YL_018
    Yulin "And you only sleep five hours at night?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_063
    Chuhebai "It's because of Catrilan... you know how it is, things really have been busy."
    $ set_avatar("yulin","yansu")
    voice YL_019
    Yulin "Plus there's residual caffeine in your system, above the normal level."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_064
    Chuhebai "When I'm pulling all-nighters—working, sitting through meetings, drawing up proposals—there really is a need for it."
    $ set_avatar("yulin","yansu")
    voice YL_020
    Yulin "And your weight has dropped?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_065
    Chuhebai "That's... wait, the database here even has my weight? From when? From before I went abroad?"
    $ hide_avatar_temporarily()
    show yulin tanqi onlayer role with dissolve
    "The further the conversation went, the more unreadable Yulin's expression became."
    "Until at last, as if giving up, she pressed the room's call bell."
    $ set_avatar("wujie","yansu")
    voice WJ_012
    Wujie "Did you need something?"
    $ hide_avatar_temporarily()
    "Sister Wu poked her head in through the doorway."
    $ set_avatar("yulin","tanqi")
    voice YL_021
    Yulin "You're her housekeeper?"
    $ set_avatar("wujie","yansu")
    voice WJ_013
    Wujie "I... suppose you could put it that way?"
    $ hide_avatar_temporarily()
    "Sister Wu looked toward Chuheyu, and Chuheyu, leaning against the wall, nodded."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_062
    Chuheyu "As of today, you are."
    show yulin ce_buman onlayer role with dissolve
    $ set_avatar("yulin","ce_buman")
    voice YL_022
    Yulin "You could easily have made her tell the truth, then left everything after that for me to arrange."
    $ hide_avatar_temporarily()
    "For some reason, I sensed more than a hint of dissatisfaction in Yulin's words."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_063
    Chuheyu "But you know as well as I do that I can't leave Hebai's affairs entirely in your hands."
    $ hide_avatar_temporarily()
    "At those words, Yulin's hands froze mid-motion."
    $ set_avatar("yulin","ce_buman")
    voice YL_023
    Yulin "I won't make the same mistake twice."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_064
    Chuheyu "I believe you. But a pair of eyes at your side, at my side, at hers—that's good for you, for me, and for her alike."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_024
    Yulin "……"
    voice YL_025
    Yulin "As long as you remember the agreement between us. Inside the facility, everything goes as I arrange."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_065
    Chuheyu "You're the director—"
    $ hide_avatar_temporarily()
    "Chuheyu dipped into a slight bow and made an 'after you' gesture."
    "Yulin stared at Chuheyu, speechless, for a moment—then pulled out the computer hidden beneath the equipment and began writing up a prescription."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_026
    Yulin "Whatever you originally planned to have her do—from now on, she's confined to quarters for two weeks, with no contact with any work."
    voice YL_027
    Yulin "Her daily schedule will follow the psychiatric ward's protocol next door, with Housekeeper Wu in charge of supervision."
    stop music
    hide chuhebai onlayer role
    hide yulin onlayer role
    scene bg qingtian onlayer background
    $ hide_avatar_temporarily()
    voice DR_007
    Zhongren "Huh??"
    pause 2.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_anjing fadein 1.0
    show chuhebai miyanxiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_066
    Chuhebai "Dr. Yu—"
    show chuheyu jingya at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","jingya")
    voice CHY_067
    Chuheyu "Yulin, have you lost your mind?!"
    $ hide_avatar_temporarily()
    "Thank you, Dr. Yu. That's the first time I've ever heard the domineering CEO actually raise her voice."
    $ set_avatar("chuheyu","jingya")
    voice CHY_068
    Chuheyu "The Chu Group's largest shareholder gets confined to a hospital for two weeks on the very day she returns to the country—do you have any idea what happens if word of that gets out?"
    voice CHY_069
    Chuheyu "I already had a hard enough time helping you quash the public outcry after you scared her into fainting—and now you pull this??"
    show yulin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_028
    Yulin "That was only a few sentences ago. Forgotten already, Madam CEO?"
    $ set_avatar("chuheyu","jingya")
    voice CHY_070
    Chuheyu "You're right that everything inside the facility is yours to manage. But—"
    $ set_avatar("yulin","weixiao")
    voice YL_029
    Yulin "And Hebai's health—does that fall inside the facility, or outside it?"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_071
    Chuheyu "You... I..."
    $ hide_avatar_temporarily()
    "The domineering CEO short-circuited for a moment, then finally shook her head."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_072
    Chuheyu "Fine. I'll step out later and make some arrangements, but don't you go causing me any more trouble."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_030
    Yulin "Your affairs are none of my concern."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_073
    Chuheyu "And that's exactly why you're such a handful..."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_067
    Chuhebai "Um—"
    $ hide_avatar_temporarily()
    "Timidly, I decided to speak up."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_068
    Chuhebai "Although—I mean, although."
    voice CHB_069
    Chuhebai "Although I heard plenty of rumors on the way here about how you two don't get along, and I got a good sense of the mood in that meeting room too..."
    voice CHB_070
    Chuhebai "But... what are things actually like between you?"
    voice CHB_071
    Chuhebai "If we're calling it 'bad terms', then you two are at the level of sharing a bottle of shampoo."
    voice CHB_072
    Chuhebai "And if we're calling it 'good terms', you've seemed to be locked in a war of words this whole time, saying things I can't make heads or tails of."
    hide chuheyu onlayer role
    hide yulin onlayer role
    hide chuhebai onlayer role
    scene bg qingtian onlayer background
    $ hide_avatar_temporarily()
    voice DR_001
    Liangren "Huh?"

    pause 1.0

    $ hide_avatar_temporarily()
    "At those words, Yulin and Chuheyu first froze, then slowly turned to look at each other."
    $ set_avatar("wujie","yansu")
    voice WJ_015_old
    Wujie "I'll go take care of the Second Young Miss's luggage for now. If you need anything, just call me anytime."
    $ hide_avatar_temporarily()
    "Sister Wu, ever tactful, quietly slipped out of the room."
    play sound "audio/effect/guanmen.mp3"
    "Click!"
    voice DR_002
    Liangren "Nothing of the sort!/As if!"
    "The sound of the door closing was like a starting gun—both of them shouted out at the same time."
    voice DR_003
    Liangren "She meddles in facility affairs every single day—/She blows the budget every single time she spends—"
    voice DR_004
    Liangren "And on top of that, she—/The way she thinks is just—"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_073
    Chuhebai "Stop!"
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Now I understood why Sister Wu had slipped out."
    "Those two had one of those delicate relationships—totally in sync, yet constantly bickering."
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_074
    Chuhebai "One at a time, okay? When you both talk at once, I can't even tell who's saying what."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_075
    Chuhebai "You first, Dr. Yu."
    show yulin ce_minzui at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_035
    Yulin "……"
    $ hide_avatar_temporarily()
    "Yulin's expression went through a complicated tangle all over again before she finally let out a sigh."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_036
    Yulin "Forget it. It's nothing."
    show chuheyu shengqi at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","shengqi")
    voice CHY_078
    Chuheyu "'Nothing'? You're telling me it's 'nothing'?????"
    $ hide_avatar_temporarily()
    "Those words lit Chuheyu's fuse on the spot—she smacked the table and shot to her feet, hair dryer in hand."
    $ set_avatar("chuheyu","shengqi")
    voice CHY_079
    Chuheyu "The Old Man's kindness to us weighs like a mountain. Yes, those things did happen, but you won't even go to his funeral—what are you playing at?"
    voice CHY_080
    Chuheyu "You asked me to sell my life's work to fund your【Project Jingwei】—I agreed. The hospital never turned a profit and has been running on transfusions from the company—fine, I swallowed that too."
    voice CHY_081
    Chuheyu "But the funeral! And Hebai! You—"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_037
    Yulin "You're holding a hair dryer—what exactly are you planning to do with it?"
    $ hide_avatar_temporarily()
    "Huh?"
    "Is now really the time to be worried about that?"
    "Chuheyu glanced down at the hair dryer she'd grabbed on pure reflex, then at Yulin, and finally—"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_082
    Chuheyu "Forget it..."
    $ hide_avatar_temporarily()
    "She set the hair dryer down on my nightstand."
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_082_1
    Chuheyu "Your hair sticks up easily if you let it air-dry. Once you're done with everything, remember to blow-dry it yourself."
    voice CHY_082_2
    Chuheyu "I'm going to go clean up the mess you left behind."
    hide chuheyu onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Slam!"
    "Chuheyu stormed out, slamming the door behind her, and vanished from the doorway."
    "Did... did she just drive off the domineering CEO?? That's amazing!"
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_038
    Yulin "……"
    hide chuhebai onlayer role
    hide yulin onlayer role with dissolve
    scene fj 07 onlayer background with dissolve
    play music bgm_yulin fadein 1.0
    $ hide_avatar_temporarily()
    "Meanwhile, Yulin stood by my bed, perfectly composed, still jotting something down on her tablet."
    "This—"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_075_1
    Chuhebai "Dr. Yu?"
    $ set_avatar("yulin","yansu")
    voice YL_039
    Yulin "Hm?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_076_old
    Chuhebai "Let me say this first—what I'm about to offer is purely my own deduction."
    voice CHB_077
    Chuhebai "When people talk, they usually save whatever they consider most important—whatever they feel needs emphasizing—for last, right?"
    voice CHB_078
    Chuhebai "But I haven't done anything that important, so why would she... put it that way?"
    $ set_avatar("yulin","minzui")
    voice YL_040
    Yulin "Mm..."
    voice YL_041
    Yulin "Just some things from the past, that's all"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_079
    Chuhebai "The past?"
    $ set_avatar("yulin","buman")
    voice YL_042
    Yulin "However nice she may sound, just look at everything she's done since you came back?"
    $ hide_avatar_temporarily()
    "Almost in the very next second, Yulin changed the subject."
    $ set_avatar("yulin","buman")
    voice YL_043
    Yulin "If she really had your interests at heart, she'd have kept everything minimal—in and out, quick and quiet."
    voice YL_044
    Yulin "Instead, she walked you straight into the venue, right in front of everyone's eyes."
    voice YL_045
    Yulin "Even before you'd arrived, your name had already been printed on the board's attendance list and handed around."
    voice YL_046_old
    Yulin "So tell me—what was that all for?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_080
    Chuhebai "Ah, no, that's not what I meant."
    $ set_avatar("yulin","tanqi")
    voice YL_047_old
    Yulin "I know that's not what you meant."
    $ hide_avatar_temporarily()
    "Yulin stopped writing, as though she'd given up."
    "You're the one who brought it up first—or that's what I wanted to say. But then, between the two of us, there's really no avoiding work."
    "Or rather, the work talk was just a way of avoiding something else."
    $ set_avatar("yulin","yansu")
    voice YL_048
    Yulin "The only reason I wasn't at the venue that day was because I had patients. There weren't enough surgeons on call."
    voice YL_049
    Yulin "I doubt the old man would've wanted me to abandon a patient just to attend his own memorial."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_081
    Chuhebai "Well, that is true..."
    $ set_avatar("yulin","tanqi")
    voice YL_050
    Yulin "She trained in cardiac surgery too, you know. And yet..."
    $ hide_avatar_temporarily()
    "Yulin paused there, then swallowed the rest of her words."
    scene bg bingfang_baitian onlayer background with dissolve
    show yulin minzui at stand_right onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_051
    Yulin "But more than that—"
    $ hide_avatar_temporarily()
    "Yulin looked at me."
    $ set_avatar("yulin","minzui")
    voice YL_052
    Yulin "How have you been these past few years, since going abroad?"
    show chuhebai sikao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_082
    Chuhebai "Abroad? You mean... on the research side of things?"
    show yulin miyanxiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Yulin's brow twitched."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_083
    Chuhebai "Ah, no, we're not talking about work. Not work."
    $ hide_avatar_temporarily()
    "Coming from the person in front of me, that doesn't sound very convincing."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_084
    Chuhebai "Well... how should I put it... a lot has happened."
    voice CHB_085
    Chuhebai "Studied, opened a flower shop, eventually closed it anyway, and joined Carterland."
    show yulin ce_sikao onlayer role with dissolve
    $ set_avatar("yulin","ce_sikao")
    voice YL_053
    Yulin "Flowers...?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_086
    Chuhebai "Mm..."
    $ hide_avatar_temporarily()
    "I lowered my head, organizing my thoughts."
    hide yulin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene fj 08 onlayer background with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_087
    Chuhebai "After I went abroad, I just... I always found myself drawn to those vivid flowers."
    voice CHB_088
    Chuhebai "Sometimes, looking at those white, red, purple, and pink petals, I'd wonder—"
    voice CHB_089
    Chuhebai "—where they came from, and for what reason they'd end up in whose hands?"
    voice CHB_090
    Chuhebai "I kept thinking about them, kept thinking about them, always feeling I'd forgotten something important. Maybe...?"
    voice CHB_091
    Chuhebai "Maybe one day, I'd be able to deliver the flowers to the person I had in mind?"
    voice CHB_092
    Chuhebai "Thinking about it like that... one day the thought struck me: Why not open a flower shop? So I did."
    $ set_avatar("yulin","ce_yansu")
    voice YL_054
    Yulin "So... what happened after? Why did you close the shop?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_093
    Chuhebai "Actually... it wasn't for any particularly important reason."
    $ hide_avatar_temporarily()
    "I watched my fingers, trying to straighten them one by one, then bending them back."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_094
    Chuhebai "I just... suddenly saw things clearly."
    voice CHB_095
    Chuhebai "I realized that as the flowers bloomed and faded, I was just sitting there, doing nothing."
    voice CHB_096
    Chuhebai "And while I was doing nothing, everything in the world was changing."
    voice CHB_097
    Chuhebai "That was when I received an invitation from Carterland—\"Lighten the World.\""
    voice CHB_098
    Chuhebai "I figured that since the world is always changing anyway, having it change because of me was better than doing nothing at all."
    $ set_avatar("yulin","minzui")
    voice YL_055
    Yulin "So... were you happy? Running the flower shop, and your time in Carterland?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_099
    Chuhebai "Honestly, it's hard for me to say whether I was happy or not. But how should I put it..."
    voice CHB_100
    Chuhebai "I went to a lot of places, saw a lot of things, and came to understand that the world is vast—and yet so empty."
    voice CHB_101
    Chuhebai "And all of us are searching for something in this vast, empty world. I just haven't found mine yet, that's all."
    $ set_avatar("yulin","ce_minzui")
    voice YL_056
    Yulin "I see..."
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Yulin murmured to herself, slowly reaching her hand out toward me, as if trying to grasp something."
    "But in the end, she only hung the medical chart at the head of my bed. The machine flickered softly, and an indicator light came on."
    "And then, for the first time, I saw her smile—a genuine one."
    show yulin weixiao at stand_middle onlayer background with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_057
    Yulin "Maybe the thing you're looking for is closer than you think."
    voice YL_058
    Yulin "Your health isn't in good shape, so don't keep pushing yourself. You don't have to worry about anything at this stage—make the most of it and rest up."
    hide yulin onlayer role with dissolve 
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg yewan onlayer background with dissolve
    play music bgm_anjing fadein 1.0

    window show
    $ quick_menu = True


    $ hide_avatar_temporarily()
    "After Yulin left, the rest of the day passed without incident."
    "Worn out from the journey, I obediently followed Yulin's schedule: meals, rehab exercises, and chatting with the Lamplighter."
    "And after that, staring blankly up at a sky full of stars."

    scene bg bingfang_dengguang onlayer background with dissolve

    $ set_avatar("chuhebai","weixiao")
    voice CHB_102
    Chuhebai "You two really are so alike..."

    show yuxin ce_duzui at stand_middle onlayer role with dissolve

    $ set_avatar("yuxin","ce_duzui")
    voice DDR_060
    Diandengren "Me and Yulin?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_103
    Chuhebai "Even though your personalities are nothing alike."

    show yuxin ce_huaixiao onlayer role with dissolve

    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_061
    Diandengren "Well, if you put it that way, I do have a theory."
    $ hide_avatar_temporarily()
    "The Lamplighter leaned back against the windowsill."
    $ set_avatar("chuhebai","sikao")
    voice CHB_104
    Chuhebai "Like what?"

    show yuxin weixiao onlayer role with dissolve

    $ set_avatar("yuxin","weixiao")
    voice DDR_062
    Diandengren "My appearance didn't come from nowhere."
    voice DDR_063
    Diandengren "Put another way, my creation was probably the result of my brain modeling me after an existing image."
    voice DDR_064
    Diandengren "She is indeed far more mature than me now, but what if you take it back to before you went abroad?"
    voice DDR_065
    Diandengren "Could it be that you projected her appearance onto me?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_105
    Chuhebai "It's not impossible, but the way you put it makes it sound like one of those stand-in lover stories."
    $ set_avatar("yuxin","weixiao")
    voice DDR_066
    Diandengren "I just like passing off the substitute as the real meal. So what? Is that wrong?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_106
    Chuhebai "You..."

    show yuxin duzui onlayer role with dissolve

    $ set_avatar("yuxin","duzui")
    voice DDR_067
    Diandengren "Oh right, the doctor said she's coming to see you tonight."
    $ set_avatar("chuhebai","yansu")
    voice CHB_107
    Chuhebai "Ah... her."
    $ set_avatar("yuxin","duzui")
    voice DDR_068
    Diandengren "I suppose she knows too, after you fainted today."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_108
    Chuhebai "Fine, fine. Another doctor's visit."
    $ hide_avatar_temporarily()
    "Honestly, I wasn't exactly eager to see her, but drowsiness crept over me, impossible to resist."
    "It should be no later than ten p.m. now, and in Catrilan I normally don't sleep until three in the morning, so this is abnormal for me."
    "Maybe it's the time difference, maybe the rain back home, or maybe something familiar yet unfamiliar stirred something up."
    "But maybe... never mind. Let's sleep."
    "I pressed my head into the pillow, and drowsiness followed."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_069
    Diandengren "See you there."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "With that, I sank into darkness."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0
    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yisheng fadein 1.0
    window show
    $ quick_menu = True

    $ set_avatar("yuxin","duzui")
    voice DDR_070
    Diandengren "So, this pampered young lady Hebai actually went all the way to that backwater of Catrilan—"
    $ set_avatar("yuxin","weixiao")
    voice DDR_072
    Diandengren "Ah, she's here."
    $ hide_avatar_temporarily()
    "I found myself sunk into a leather sofa deep enough to swallow me whole, the air rich with a nostalgic scent of incense."
    "The firewood in the fireplace crackled, and a huge landscape painting hung on the wall, depicting an endless sea of flowers."
    "The doctor, whose face I couldn't see, leafed through a very thick book by the fireplace, unhurried and somehow comforting."
    "Behind the doctor stood a rather old-fashioned mantel clock, its elaborate decorative patterns making it impossible to tell where it came from or how old it was."
    "The only things that didn't fit were the computer chair and game console in the corner, along with the snack vending machine beside them—the Lamplighter was there."
    play sound "audio/effect/daji.mp3"
    "Snap!"
    "The doctor closed the book and leaned forward slightly."
    show yisheng yisheng at stand_left onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_001
    Yisheng "All right, time is limited. Shall we begin?"
    $ hide_avatar_temporarily()
    "I opened my eyes wide, trying to make something out, but just as on countless previous attempts, I couldn't see her face at all,"
    show chuhebai tanqi at stand_right onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_109
    Chuhebai "I only wish this interrogation would end soon."
    $ set_avatar("yisheng","yisheng")
    voice Doc_002
    Yisheng "That depends on you."
    $ hide_avatar_temporarily()
    "This is a place in my mind, but it isn't mine to control—the self-proclaimed psychologist before me is the one who governs it."
    "Every time I suffered psychological shock—even passed out from it—she would appear to sort everything out."
    "It was the right way to do things, but not one I particularly liked."
    $ set_avatar("yisheng","yisheng")
    voice Doc_003
    Yisheng "So, you ignored my diagnosis and your grandfather's letter, took a long leave from Catrilan, and came back here."
    voice Doc_004
    Yisheng "How do you feel now?"
    $ hide_avatar_temporarily()
    "Of course, she doesn't seem too pleased with me either."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_110
    Chuhebai "I don't suppose I'm that happy either."
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_073
    Diandengren "Doctor, don't make things hard for her. The letter did tell her to live well, but it even handed her the shares."
    voice DDR_074
    Diandengren "And on top of that, Chu Heyu sent the date of the memorial service straight to the dean's office. Isn't that basically telling her to come back?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_005
    Yisheng "...If you keep talking nonsense, Lamplighter, I'll take away your snack machine."
    show yuxin duzui onlayer role with dissolve
    $ set_avatar("yuxin","duzui")
    voice DDR_075
    Diandengren "Okay, okay... you two carry on. Just don't take it out on me."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "The Lamplighter made a gesture of surrender, then turned back to the game."
    $ set_avatar("yisheng","yisheng")
    voice Doc_006
    Yisheng "You know your condition can only stay stable if you don't return to the country."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_076
    Diandengren "And, as expected, the Lamplighter went down on the very first day—straight into Dr. Yu's arms."
    $ set_avatar("yisheng","yisheng")
    voice Doc_007
    Yisheng "Thanks for the additional information, but please go back to your game. As for you, Hebai—"
    $ hide_avatar_temporarily()
    "The doctor seemed genuinely determined to scold me, but she held back in the end."
    $ set_avatar("yisheng","yisheng")
    voice Doc_008
    Yisheng "Is it really worth taking that risk?"
    voice Doc_009
    Yisheng "You and I both know that, apart from your parents, you have no family bonds at all."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_111
    Chuhebai "Then do I have anyone or anything left that I could feel anything for?"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_112
    Chuhebai "Of course. Put another way, doctor, every piece of advice you've given me is built around keeping my emotions steady."
    voice CHB_113
    Chuhebai "But... if you never feel anything, are you really alive?"
    $ set_avatar("yisheng","yisheng")
    Yisheng "……"
    $ hide_avatar_temporarily()
    "The doctor fell silent."
    hide yisheng onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene fj 09 onlayer background with dissolve
    "The firewood in the fireplace crackled. She reached for another log, fed it to the fire, then began poking at the embers with the tongs."
    "Just when I thought she'd keep poking at it forever, she spoke."
    $ set_avatar("yisheng","yisheng")
    voice Doc_010
    Yisheng "You were born with the gift of extraordinary sensitivity—and that gift is also a curse."
    voice Doc_011
    Yisheng "So your body chose to seal it away. That's your instinct for survival."
    voice Doc_012
    Yisheng "But your gift won't disappear because of that—or rather, its very absence is itself a kind of presence."
    voice Doc_013
    Yisheng "You'll sense that something is missing, and so you'll keep searching for it, but—"
    $ set_avatar("chuhebai","youyu")
    voice CHB_114
    Chuhebai "‘That thing is closer than I imagined.’"
    $ hide_avatar_temporarily()
    "I suddenly remembered that line."
    $ set_avatar("yisheng","yisheng")
    Yisheng "……"
    voice Doc_014
    Yisheng "Yu is more impulsive than I imagined... though, to be fair, it isn't Yu's fault."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_115
    Chuhebai "As I thought, I must have met her before."
    $ set_avatar("yisheng","yisheng")
    voice Doc_015
    Yisheng "Since you've come this far, there's no reason to hide it from you."
    voice Doc_016
    Yisheng "But you need to understand that finding it may also mean losing it."
    voice Doc_017
    Yisheng "Without knowing what the cost will be, would you still take hold of it?"
    voice Doc_018
    Yisheng "Your body chose to protect itself for a reason."
    $ set_avatar("chuhebai","sikao")
    voice CHB_116
    Chuhebai "Maybe... but what exactly is the cost?"
    $ hide_avatar_temporarily()
    "She fell silent again, then set the fire tongs back where they belonged."
    scene bg xinlikaidaoshi onlayer background with dissolve
    show yisheng yisheng at stand_middle onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_019
    Yisheng "By the time you know what the cost is, you've already lost it."
    voice Doc_020
    Yisheng "Isn't that just how life is?"
    $ set_avatar("chuhebai","tanqi")
    Chuhebai "……"
    voice CHB_117
    Chuhebai "...Yeah. That's just how life is."
    play sound "audio/effect/zuozhong.mp3"
    $ hide_avatar_temporarily()
    "Clang! Clang! Clang!"
    "The mantel clock chimed, and a hint of regret crossed the doctor's face."
    $ set_avatar("yisheng","yisheng")
    voice Doc_022_old
    Yisheng "You and Yu Lin talked about something called 【Jingwei Project】, right?"
    $ set_avatar("chuhebai","sikao")
    voice CHB_118
    Chuhebai "You're saying—"
    $ set_avatar("yisheng","yisheng")
    voice Doc_023
    Yisheng "The Flame Emperor had a daughter named Nüwa. Nüwa went to play in the Eastern Sea, drowned, and never returned, so she became Jingwei, who would often carry wood and stones from the Western Hills in her beak to fill the Eastern Sea."
    hide yisheng onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Her voice grew a touch lonely, and the therapy room blurred along with it until it vanished completely."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "All at once, I found myself with nothing to do."
    "Although when I took leave, Carterland had told me not to overthink things once I was back, and to get some good rest."
    "But normally, even when I had some free time, I'd set up my laptop and look through papers or revise blueprints. And now—"
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_119
    Chuhebai "I didn't expect Dr. Yu to really shut off all my internet access."
    $ hide_avatar_temporarily()
    "—All I can do is lean against the window, munching a pear while watching the patients downstairs do their morning exercises."
    show wujie yansu at stand_right onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_016_old
    Wujie "I'm sorry, but Director Yu gave instructions that you need to rest, and that all work is suspended for the duration."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_120
    Chuhebai "I still work at Carterland, you know. Three days off the job without leave counts as resignation, doesn't it?"
    $ set_avatar("wujie","yansu")
    voice WJ_017_old
    Wujie "Actually, this topic came up at the last regular meeting where we coordinated with Carterland's senior management."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_121
    Chuhebai "Ah, so Director Yidelisi just cheerfully sold me out?"
    $ set_avatar("wujie","yansu")
    voice WJ_018_old
    Wujie "That day, during the video conference, Director Yu held up your medical report and questioned you about it for a long time, so Yidelisi couldn't really say much in your defense either."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","chuhebai")
    voice CHB_122
    Chuhebai "Ugh... Come on, what's the point of a guardian barging into your workplace and making a scene? And besides, I'm not even your guardian, technically."
    $ hide_avatar_temporarily()
    "I have a feeling that if I go back there, they'll definitely make fun of me."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_019_old
    Wujie "Actually, they're all just concerned about you, Second Miss."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_123
    Chuhebai "Yeah, yeah, I know."
    $ hide_avatar_temporarily()
    "With that, I took a hard bite out of the pear in my hand."
    $ set_avatar("chuhebai","youyu")
    voice CHB_124
    Chuhebai "It's just that suddenly having nothing to do makes me feel terribly out of sorts."
    $ hide_avatar_temporarily()
    "Or rather, it makes me anxious."
    "When the things you used to fill your time with suddenly vanish, for an instant you notice the emptiness of the world."
    "And that is exactly what I fear."
    "……"
    Guangbo "Attention please: Professor Yu Lin's grand rounds are now beginning. Attention please, Professor Yu Lin's grand rounds are now beginning."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    nvl clear
    Kongbai_s "Hm? Grand rounds? Isn't that the thing from 《The White Tower》?"
    Kongbai_s"我回头看，就正好看上那一幕。"
    voice YL_059
    Yulin_s "Yes, right here. The patient's readings in Room Ten have been abnormal for a while. You'd better double-check the dosage."
    voice YL_060
    Yulin_s "And whether the patient has been sneaking foods outside their prescribed diet—you'd better confirm that with the nurses as well."
    Kongbai_s"但其实……好像也不是那样。"
    Kongbai_s"与我想象中宣示权力和气场的巡视不同，他们似乎连路都在处理文件和工作。"
    Kongbai_s"只要于琳手上一空，下一秒便会同时有三个文件夹递过去。"
    Kongbai_s"而于琳更是将文件夹往手上一排，便照单全收，随后进入下一间病房问诊。"
    nvl hide
    nvl clear
    window show
    show wujie weixiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_020_old
    Wujie "Not quite what you expected?"
    voice WJ_021_old
    Wujie "Actually, given Director Yu's position, she really doesn't need to deal with these things herself."
    voice WJ_022_old
    Wujie "After all, Chu Biotech's business focuses more on developing medical equipment than on routine patient care."
    show chuhebai miyanxiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_125
    Chuhebai "Ah, no, I was just thinking—Dr. Yu doesn't seem that old either."
    $ hide_avatar_temporarily()
    "She's definitely not as young as me, but... how should I put it?"
    "At Katrilan, I'm only a lecturer and researcher, yet she's already the director of a major hospital."
    $ hide_avatar_temporarily()
    "Sister Wu seemed to want to say something, but held herself back."
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_126
    Chuhebai "If you think it's inappropriate to pass judgment on your superior, I can assure you this conversation will remain between you and me."
    voice CHB_127
    Chuhebai "As a shareholder brought in from outside, I need to learn as much as possible about the group—that's what I'm asking of you."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_023
    Wujie "...All right."
    $ hide_avatar_temporarily()
    "Sister Wu sighed."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_024
    Wujie "Actually, the reason Director Yu was appointed in the first place was that the Master personally chose her after falling ill."
    voice WJ_025
    Wujie "At the time, the only title she had was 'the hospital founder's last disciple.'"
    voice WJ_026
    Wujie "There was indeed a period when people at the hospital, especially those who had little contact with Director Yu, thought she had only gotten this far through her connections—but..."
    $ hide_avatar_temporarily()
    "At that point, Sister Wu paused and pointed with her eyes toward Yu Lin and the others not far away."
    $ set_avatar("wujie","yansu")
    voice WJ_027
    Wujie "Director Yu has kept up that same intensity at work ever since, and has hardly made a mistake."
    voice WJ_028
    Wujie "She gave everything to her work and handled everything personally. She did everything a human could, and did it to a superhuman degree."
    voice WJ_029
    Wujie "Having done all that, even if others had objections, seeing this, they wouldn't dare claim they could do the same."
    $ set_avatar("yulin","jingya")
    voice YL_061
    Yulin "Ah, Hebai!"
    $ hide_avatar_temporarily()
    "After coming out of the last room down the corridor, Yulin greeted me, then leaned over to whisper to the people on either side of her."
    $ set_avatar("yulin","yansu")
    voice YL_062
    Yulin "That's my patient."
    $ hide_avatar_temporarily()
    "The doctor behind him nodded and handed Yulin a well-worn folder, then she walked over to me on her own."
    show yulin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_063
    Yulin "How do you feel? Any of that dizziness from before?"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_128
    Chuhebai "No, just... it's a bit awkward having nothing to do. Everything else is fine, and—"
    $ hide_avatar_temporarily()
    "As I spoke, I glanced at the doctors in the distance, all of them exchanging terms I couldn't understand."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_129
    Chuhebai "—Yesterday I was being chased down by a swarm of cameras, and today suddenly no one seems to recognize me. Honestly, it's a bit unexpected."
    voice CHB_130
    Chuhebai "It feels like I've suddenly been dropped into another world."
    show yulin ce_miyanxiao onlayer role with dissolve
    $ set_avatar("yulin","ce_miyanxiao")
    voice YL_064
    Yulin "If you want to give an interview, I could have Chu Heyu bring some people here and set up a live stream?"
    $ hide_avatar_temporarily()
    "Her expression didn't look like she was joking; she was still flipping through my medical records."
    show chuhebai huangzhang onlayer role with dissolve
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_131
    Chuhebai "Ah, no, no—this is fine. This is fine."
    $ set_avatar("yulin","ce_miyanxiao")
    voice YL_065
    Yulin "Still, it's normal for you to feel uncomfortable."
    $ hide_avatar_temporarily()
    "The medical records in her hands were yellowed with age except for the first page, which was new; the rest were just worn to varying degrees."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_066
    Yulin "One of the aftereffects of a traumatic event is that your brain deliberately forgets certain things."
    voice YL_067
    Yulin "The people you've met, the places you've been, the things you've experienced... you really did experience them all, but you won't be able to remember."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_132
    Chuhebai "Indeed, as you said, I did forget a lot after that incident."
    $ hide_avatar_temporarily()
    "My memories of the country consist only of the furnishings in my old home, a few fragmented scenes, and blurred voices."
    "And none of it connects to what I'm seeing now."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","ce_yansu")
    voice YL_068
    Yulin "Actually, strictly speaking, it's not that you've forgotten—it's that you can't recall. Those are different concepts."
    $ hide_avatar_temporarily()
    "Can't recall...?"
    $ set_avatar("yulin","ce_yansu")
    voice YL_069
    Yulin "Plus, given that you've lived abroad for so long, your current state is more or less normal."
    voice YL_070
    Yulin "But as time goes on and your sense of self changes, you'll gradually start recalling things. When that happens, remember to check with me again."
    voice YL_071
    Yulin "As your attending physician, I need to keep track of your condition at all times."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_133
    Chuhebai "Then, Doctor Yulin, may I ask you some questions?"
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_072
    Yulin "Go ahead, as long as you don't mind Chuheyu hearing too."
    show wujie kuxiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "She glanced at Sister Wu, seemingly wanting to send her away, but Sister Wu returned the look with an apologetic gaze."
    "Ah, no wonder the newspapers said the two of them had a bad relationship."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_134
    Chuhebai "May I take a look at my medical records?"
    show yulin ce_sikao onlayer role with dissolve
    $ set_avatar("yulin","ce_sikao")
    voice YL_073
    Yulin "Your medical records?"
    $ hide_avatar_temporarily()
    "Yulin glanced at the yellowed file in her hands, then shook her head."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_074
    Yulin "While I can, I wouldn't recommend it."
    voice YL_075
    Yulin "Because the file doesn't record your traumatic experience, the best outcome of reading your records would be that nothing happens at all."
    voice YL_076
    Yulin "But the records also note that after you requested to see them, you fell into a coma for three days and, upon waking, completely forgot that you had ever looked at your records."
    voice YL_077
    Yulin "Doing it again now, even though we're in a hospital, the consequences would still be hard to control."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","ce_yansu")
    voice YL_078
    Yulin "As your attending physician, I don't recommend you do something like that."
    $ hide_avatar_temporarily()
    "Since she's put it that way..."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_135
    Chuhebai "Alright... But I still have to thank you, Doctor Yulin. With you being the hospital director and so busy, you still came to personally serve as my attending physician."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_079
    Yulin "Mm..."
    $ hide_avatar_temporarily()
    "Yulin's expression suddenly turned complicated again, but in the end she put the records away."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_080
    Yulin "I hope you recover as soon as possible."
    $ hide_avatar_temporarily()
    "As she spoke, she took a couple of steps back."
    "But in the end, she still stopped and turned back."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","")
    voice YL_081
    Yulin "Actually, I didn't become your attending physician only after becoming the hospital director."
    voice YL_082
    Yulin "For the past ten years, I have always been your attending physician. It has never changed."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_136
    Chuhebai "Huh?"
    $ hide_avatar_temporarily()
    "Ten... years ago?"
    hide yulin onlayer role with dissolve
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Before I could react, the crowd ahead had become lively again and vanished down the corridor."
    $ set_avatar("chuhebai","jingya")
    voice CHB_137
    Chuhebai "Wait, Doctor Yulin, have we... met before?"
    play music bgm_yuxin fadein 1.0
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_077
    Diandengren "Look more closely. The person before you is me."
    $ set_avatar("chuhebai","jingya")
    voice CHB_138
    Chuhebai "Ah!"
    show yuxin huaixiao onlayer role with dissolve
    $ hide_avatar_temporarily()
    "The dream dissolved like it had been blown away by the wind, and the Lamplighter before me wore a mischievous grin."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_078
    Diandengren "What, have you fallen for me again?"
    $ set_avatar("chuhebai","youyu")
    voice CHB_139
    Chuhebai "Well, not exactly..."
    $ hide_avatar_temporarily()
    "I leaned back against the windowsill and watched the sunset dye the lawn red."
    $ set_avatar("chuhebai","youyu")
    voice CHB_140
    Chuhebai "It's just... I feel a little nostalgic."
    $ hide_avatar_temporarily()
    "For someone like me with hardly any memories, even saying \"I feel nostalgic\" is something quite rare."
    "The Lamplighter could read my mind."
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_079
    Diandengren "You must have plenty of free time now, right?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_141
    Chuhebai "Doctor Yulin told me not to push myself."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_080
    Diandengren "The doctor wouldn't scold you for going out for a walk now and then, would she? It's just that you happen to keep running into her in the same places."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_142
    Chuhebai "\"Often by chance\"... don't you think there's something off with your Chinese grammar?"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_081
    Diandengren "Honestly—"
    $ hide_avatar_temporarily()
    "The Lamplighter changed the subject."
    show yuxin huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","huaixiao")
    voice DDR_082_old
    Diandengren "Are you really not interested in her at all?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_143_old
    Chuhebai "Aren't you worried the psychiatrist might get on your case for saying that?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_083
    Diandengren "If you were really that obedient, you wouldn't have pushed past every obstacle and ignored everyone's warnings just to bring yourself back here."
    $ set_avatar("chuhebai","yansu")
    voice CHB_144
    Chuhebai "……"
    show yuxin ce_weixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_084
    Diandengren "Now that Alice has found her rabbit hole, what's there to fear about running into the Cheshire Cat?"
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "I glanced back over my shoulder, and Sister Wu gave a slight bow."
    show wujie weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_030
    Wujie "Is there anything you need me to do?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_145_old
    Chuhebai "Could you show me Director Yu's résumé from the personnel department, her file, and the related internal records?"
    show wujie jingya onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_031
    Wujie "All right... Huh?"
    $ hide_avatar_temporarily()
    "Sister Wu blinked in surprise."
    $ set_avatar("wujie","jingya")
    voice WJ_032
    Wujie "Are you certain you want me to handle this?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_085
    Diandengren "Given her position, she could only report it—though that may be one of your aims."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_146
    Chuhebai "Do everything you're supposed to do."
    $ hide_avatar_temporarily()
    "That was my reply."
    hide wujie onlayer role with dissolve

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0

    scene bg bingfang_dengguang onlayer background with dissolve
    play music bgm_youyu fadein 1.0

    $ quick_menu = True
    window show

    $ hide_avatar_temporarily()
    "That same night, after I'd finished dinner and was admiring the moon, there was a knock at the door."
    $ set_avatar("wujie","yansu")
    voice WJ_034
    Wujie "Second Miss."
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_147
    Chuhebai "Come in."
    show chuheyu ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_083_old
    Chuheyu "I've brought what you asked for. It's all paper copies, and I've already deleted the access logs."
    $ hide_avatar_temporarily()
    "As she spoke, she set one thick dossier after another on the table."
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_084
    Chuheyu "To keep Yu Lin from noticing that I'd taken these things out, I put in quite a bit of effort. As a reward—"
    $ hide_avatar_temporarily()
    "She even sat down at the table herself."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_085_old
    Chuheyu "You went through so much trouble to get me here. Can you tell me what for?"
    $ set_avatar("yuxin","huaixiao")
    voice DDR_086
    Diandengren "Ah, exposed."
    $ hide_avatar_temporarily()
    "There was no surprise in the Lamplighter's tone, and there was none in mine either."
    "I had already made myself so obvious. If you still couldn't see it, that would be a failing on the part of the Chu Group's president."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_148
    Chuhebai "I only wanted to learn a bit about the past."
    $ hide_avatar_temporarily()
    "I sat down at the table and switched on the desk lamp."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_149
    Chuhebai "Today, I finally learned that Director Yu used to be my attending physician."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_086
    Chuheyu "……"
    voice CHY_087
    Chuheyu "She even told you that."
    $ hide_avatar_temporarily()
    "Chu Heyu's words sounded a little resigned."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_150
    Chuhebai "You should know she's not the type to keep things to herself."
    $ hide_avatar_temporarily()
    "She gave off that impression from the very first glance."
    "Fragile, strong, sincere, insincere—these contradictory words can each describe her in their own subtle way."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_151
    Chuhebai "Now it's your turn. Before I open this file, is there anything you want to confess? Your past relationship with me, for instance?"
    $ hide_avatar_temporarily()
    "If Yu Lin had known me back then, then given how close the two of them were, Chu Heyu couldn't possibly have been completely unaware of me."
    show chuheyu sikao onlayer role with dissolve
    $ set_avatar("chuheyu","sikao")
    voice CHY_088
    Chuheyu "Let me think..."
    hide chuheyu onlayer role
    hide chuhebai onlayer role
    scene CG03 onlayer background with dissolve
    play music bgm_chuheyu fadein 1.0
    $ hide_avatar_temporarily()
    voice CHB_152
    Chuhebai "Huh?"
    "While I was still trying to remember, Chu Heyu lifted my chin with her finger."
    voice CHY_089
    Chuheyu "——If I had to put it in one word, I suppose it'd be 'girlfriend.'"
    voice CHB_153
    Chuhebai "Girlfriend?"
    "For some reason, the word made my heart flutter, but Chu Heyu kept her eyes fixed on my face and went on."
    voice CHY_090
    Chuheyu "The heroine, who had lost her memory in an accident years ago, after all those twists and turns, eventually made her way back to her hometown."
    voice CHY_091
    Chuheyu "The second female lead, who had once loved the heroine years ago, welcomed her. She was right there before her, and that love was just as strong as it had ever been."
    voice CHY_092
    Chuheyu "But she knew the heroine had already forgotten her, and if she were to reveal herself rashly, it might only make things worse."
    voice CHY_093
    Chuheyu "Traumatic memories could affect the heroine's personality, even make it impossible for her to go on living."
    voice CHY_094
    Chuheyu "So she could only watch over her in silence, protect her, and suppress her own feelings."
    Chuhebai "……"
    scene bg bingfang_dengguang onlayer background with dissolve
    "I took her hand down."
    show chuhebai tanqi at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_154
    Chuhebai "...How much of that story you just told did you make up?"
    $ hide_avatar_temporarily()
    "Hearing that, she gave me a sly smile."
    show chuheyu ce_huaixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_huaixiao")
    voice CHY_095
    Chuheyu "A little. Just a little."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_155
    Chuhebai "President, have you ever thought about writing a novel?"
    show chuheyu ce_jingya onlayer role with dissolve
    $ set_avatar("chuheyu","ce_jingya")
    voice CHY_096
    Chuheyu "Huh? Did I make it up that well?"
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu ")
    voice CHB_156
    Chuhebai "I'm not saying you made it up well. You looked like you were having fun making it up, so I felt I should warn you that this line of work doesn't suit you."
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_097
    Chuheyu "Ah? Do you really have to be that harsh?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_157
    Chuhebai "I just instinctively feel that being a little harsher with you suits you better."
    $ hide_avatar_temporarily()
    "Otherwise, she'd definitely start pushing her luck."
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_098
    Chuheyu "Huh? Aren't we sisters? Don't be so cold to me."
    $ hide_avatar_temporarily()
    "And you're the one saying that with that CEO face of yours?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_158
    Chuhebai "Then do something sensible for once."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_099
    Chuheyu "Didn't I bring you everything you wanted?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_159_old
    Chuhebai "What about the contents?"
    $ hide_avatar_temporarily()
    "I tapped the dossier with my finger."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_100_old
    Chuheyu "I've already gone through it all. None of it would do you any harm to know now."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_160
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "I looked at the Lamplighter, who still looked as though this were perfectly natural."
    $ set_avatar("yuxin","duzui")
    voice DDR_087
    Diandengren "You should have known she'd do this when you asked for the file, right?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_161
    Chuhebai "…You're actually remarkably dependable when it comes to things like this."
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_101
    Chuheyu "After all, you're my precious little sister... Oh, right, and also a key figure in Chu Group at the moment."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_162
    Chuhebai "It would've been more touching without that last line."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_102
    Chuheyu "That's why you said I'm not cut out for writing novels."
    $ hide_avatar_temporarily()
    "Chuheyu gave a bitter smile. For some reason, I caught a hint of nostalgia in her expression."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_103
    Chuheyu "Thanks for the harsh critique, but I still want to give it a shot and see if I can launch my career as a writer."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_104_old
    Chuheyu "Even so, you should be able to get some of what you want out of these materials."
    voice CHY_105
    Chuheyu "And weren't you forced to stay in the hospital for two weeks? You could use this time to observe Yu Lin a bit more closely."
    voice CHY_106
    Chuheyu "As long as you're genuinely interested in her, not me."
    $ hide_avatar_temporarily()
    "Uh..."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_163
    Chuhebai "Is this how you talk all day at work, Mr. CEO?"
    $ hide_avatar_temporarily()
    "Greasy, like something wrapped in oiled paper in the sewers of the last world."
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_107
    Chuheyu "Because you're my little sister."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_164
    Chuhebai "……"
    voice CHB_165
    Chuhebai "...Come on. We're going to remove your household registration."
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_108
    Chuheyu "Why?! Besides, we're not even on the same household registry!"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_166
    Chuhebai "Remove your household registration."
    $ set_avatar("chuheyu","beishang")
    voice CHY_109
    Chuheyu "Isn't everyone into the \"domineering CEO sister\" thing?"
    $ hide_avatar_temporarily()
    "Just like that, after all that hubbub, I still ended up chasing Chuheyu out of the hospital room."
    show chuheyu ce_miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_110
    Chuheyu "Huh? If you don't know something, just ask me directly. There's no need to dig it up yourself."
    voice CHY_111
    Chuheyu "And if there's anything else you want, you can tell me too. Don't be so aloof!"
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Sigh... Where did that capable big sister of mine, the one who can boss everyone around, go?"
    play sound "audio/effect/guanmen.mp3"
    "Click!"
    play music bgm_anjing fadein 1.0
    "I closed the door, and the room fell silent once more. The Lamplighter was leaning against the windowsill."
    "The moon watched the Lamplighter, and the Lamplighter watched me."
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_088
    Diandengren "Have you ever considered that for someone like her, the best way to handle it isn't actually to lie?"
    voice DDR_089
    Diandengren "But to lay the truth right under your nose, leave out a few details, and then let you think that's the lie."
    voice DDR_090
    Diandengren "Hide the tree in the forest. That's the smart way to do it."
    hide yuxin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Hide the tree in the forest?"
    $ set_avatar("chuhebai","sikao")
    voice CHB_167
    Chuhebai "Either way, I trust only my own eyes, and I'll make my own judgment."
    $ hide_avatar_temporarily()
    "I said as I tore open the envelope."
    nvl clear
    Kongbai_s "Inside the file, I saw the life an ordinary, if somewhat lucky, person might have had."
    Kongbai_s "Yu Lin was born into a family of doctors—not wealthy or powerful, but never hungry or cold either."
    Kongbai_s "After starting school, she won an award in a biology competition and skipped ahead to high school, but after that, she never made any outstanding achievements again"
    Kongbai_s "In the end, she was admitted to medical school last in her class, and it just happened that she did her graduate studies under the old man, helping out at the hospital."
    Kongbai_s "When the old man retired, Yu Lin, the worst-performing student, and Chu Heyu, the best-performing one, became his final two students."
    Kongbai_s "The old man's final disciple—the title alone was enough to intimidate a lot of people. All she could say was that she had come along at just the right time."
    Kongbai_s "But even so, shouldn't it be Chu Heyu who inherited the old man's mantle? Why Yu Lin?"
    nvl clear
    Kongbai_s "The Lamplighter had hit upon the key point."
    Kongbai_s "Five years ago, during the accident that made me lose my memory. More precisely, a medical accident."
    Kongbai_s "At the time, the accident seemed to have been a scandal for the entire hospital, because one of the postoperative patients died and the other was injured."
    Kongbai_s "And I was the one who was injured."
    Kongbai_s "And the one who ultimately took responsibility was—Chu Heyu. From then on, Chu Heyu was completely out of the running."
    Kongbai_s "And after that, as the overseas faction gradually gained power, the old man fell into a coma, and the local faction was consumed by endless internal strife."
    Kongbai_s "In short, considering all the politics and competing interests involved, Yu Lin—someone with strong credentials but little seniority—became the only option."
    nvl hide
    nvl clear
    window show
    $ set_avatar("chuhebai","yansu")
    Chuhebai "……"
    show yuxin ce_duzui at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_091
    Diandengren "Is it because she said there would be redactions that you didn't expect much from the contents?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_168
    Chuhebai "The contents of this file are a deep wound for the Chu family,"
    voice CHB_169
    Chuhebai "I even think she was too blunt in handing this over."
    $ hide_avatar_temporarily()
    "If even a little of this leaked, it would be prime material for the media."
    show yuxin ce_huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_092
    Diandengren "Of course, if you're more suspicious by nature, you could take this as a clever way to steer the conversation."
    voice DDR_093
    Diandengren "After all, nothing catches the eye like a bizarre, sensational conspiracy."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_094
    Diandengren "As for all this, do you think it's true?"
    $ set_avatar("chuhebai","yansu")
    Chuhebai "……"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_170
    Chuhebai "I can only believe what I've seen for myself and make my own judgment."
    $ hide_avatar_temporarily()
    "At least, that's how I see it."
    hide yuxin onlayer role with dissolve

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene fj 08 onlayer background with dissolve
    play music bgm_qingsong fadein 1.0
    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "After that, since I was in the hospital, just as Chu Heyu had said, watching Yulin became part of my daily routine."
    "Her shift started at seven, and at eight she came around on her rounds to my room."
    $ set_avatar("yulin","yansu")
    voice YL_083
    Yulin "Have you been eating and sleeping properly?"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_172
    Chuhebai "Doctor, can't you tell from the machines?"
    $ set_avatar("yulin","yansu")
    voice YL_084
    Yulin "I know."
    $ hide_avatar_temporarily()
    "That was always her reply."
    $ set_avatar("yulin","yansu")
    voice YL_085
    Yulin "I want to hear you say it yourself."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_173
    Chuhebai "...Yes! I, Chu Hebai, am living the healthiest life of my life!"
    $ hide_avatar_temporarily()
    "Even though her own lifestyle was hardly healthy."
    $ hide_avatar_temporarily()
    "After finishing her rounds, if there was no emergency or anything like that, she would head to the hospital's lab."
    $ set_avatar("yulin","yansu")
    voice YL_086
    Yulin "Still not looking good?"
    $ hide_avatar_temporarily()
    Keyanrenyuan "Yeah, same as before. I ran the data three times, and each run was a little different. It's probably a false positive."
    Keyanrenyuan "If we really have to process every data point through the proper procedure, then this year's budget will be..."
    "After visiting the lab, she would return to her office, but if there was an emergency—"
    Guangbo "Director Yu, please report to the emergency room. Director Yu, please report to the emergency room."
    "And she would always reach out and take a bite of a sandwich that had been sitting on her desk for who knows how many days, then break into a light run and disappear down the end of the corridor."
    "Even if a patient wanted to thank her along the way—"
    Huanzhe "Dr. Yu! Thank you for what you did earlier—"
    $ set_avatar("yulin","yansu")
    voice YL_087
    Yulin "Sorry, I just have something else to attend to."
    $ hide_avatar_temporarily()
    "When I ran into her again after something like that, it was usually four or five hours later."
    "After that, she would slip back into her office. The lights in the dean's office in the administrative building across the way wouldn't go out until one or two in the morning."
    "Sometimes I would get up early on purpose and look over at her office in the building across the way."
    "Yu Lin was already seated in her office, a fountain pen sweeping across the documents in her hand, while the files she had finished marking to her right had piled into a small mountain."
    "The only time I ever saw her do nothing was on afternoons when she had no on-call shift."
    "As the sun set, the children nearby played in the park in front of the hospital, while she quietly watched them, lost in thought."
    "I had no idea when she actually rested, but this was certainly the closest she ever came to it."
    scene bg huanghun onlayer background with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_174
    Chuhebai "Like kids?"
    $ set_avatar("yulin","minzui")
    voice YL_088
    Yulin "No, ah, it's not..."
    $ hide_avatar_temporarily()
    "She gave me a couple of dazed looks, as if waking from a dream, before she seemed to realize what was going on."
    $ set_avatar("yulin","beishang")
    voice YL_089
    Yulin "I'm just watching them, bouncing around... It's nice."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_175
    Chuhebai "Ah, saying that right in front of me—aren't you afraid of breaking my heart?"
    $ hide_avatar_temporarily()
    "I decided to tease her, so I deliberately held my cane out in front of her."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_176
    Chuhebai "I don't even remember the last time I ran."
    $ hide_avatar_temporarily()
    "Because of my heart condition and psychogenic blindness, running was strictly forbidden."
    $ set_avatar("yulin","minzui")
    voice YL_090
    Yulin "I'm not afraid."
    $ hide_avatar_temporarily()
    "For some reason, Yu Lin's voice sounded oddly comforting."
    $ set_avatar("yulin","weixiao")
    voice YL_091
    Yulin "God is cruel. In creating humans, God also created the flaws and diseases inherent to us."
    voice YL_092
    Yulin "But humans are stubborn too. We become doctors ourselves, using experience to fight everything we face."
    voice YL_093
    Yulin "Stubbornness and hope always bring miracles. At least, I've seen a miracle happen right before my eyes."
    scene fj 10 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "As she said that, she glanced at me."
    $ set_avatar("yulin","weixiao")
    voice YL_094
    Yulin "You'll be able to run."
    $ set_avatar("chuhebai","jingya")
    voice CHB_177
    Chuhebai "...Huh?"
    $ set_avatar("yulin","miyanxiao")
    voice YL_095
    Yulin "I mean, you will definitely be able to run, just as birds are born to soar across the sky."
    voice YL_096
    Yulin "You'll suddenly wake up, as if from a very, very long dream."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_095
    Diandengren "Ah, so poetic?"
    $ hide_avatar_temporarily()
    "The Lamplighter teased us from the side, but Yulin's words left me confused."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_178
    Chuhebai "Doctor Yulin, did you become a doctor because you love saving lives and healing the sick?"
    scene bg huanghun onlayer background with dissolve
    $ hide_avatar_temporarily()
    "At that, Yulin paused for a moment."
    $ set_avatar("yulin","minzui")
    voice YL_097
    Yulin "At first, it wasn't..."
    $ hide_avatar_temporarily()
    "She thought it over."
    $ set_avatar("yulin","minzui")
    voice YL_098
    Yulin "It isn't now, either."
    $ set_avatar("yulin","tanqi")
    voice YL_099
    Yulin "I simply long for miracles. That's all."
    $ hide_avatar_temporarily()
    "After saying the first thing I didn't understand, she went on to say another thing I didn't understand."
    $ set_avatar("yulin","miyanxiao")
    voice YL_100
    Yulin "Do you think those flowers have bloomed?"
    $ hide_avatar_temporarily()
    "Following Yulin's gaze, I saw the flower bed at the center of the park. For some reason, only the weeds there had grown wild, just like my thoughts."
    scene bg bingfang_dengguang onlayer background with dissolve
    "In the end, I returned to my room and gazed across the distance of an entire building at the lights in the office opposite."
    "A group of young students stretched from her office all the way into the hallway, while she had switched on the projector in the room and seemed to be saying something."
    play sound "audio/effect/qiaomen.ogg"
    "Knock-knock!"
    $ set_avatar("wujie","weixiao")
    voice WJ_034
    Wujie "Second Miss."
    $ hide_avatar_temporarily()
    "And just then, the door happened to knock—very conveniently—and the smell of smoke arrived before the person did."
    show chuheyu ce_weixiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_112
    Chuheyu "How have you been lately? You haven't been so bored out of your mind these past few days, have you?"
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_113
    Chuheyu "Or are you endlessly absorbed in investigating the game?"
    $ hide_avatar_temporarily()
    "She leaned against the windowsill and, with the utmost ease, pulled a cigarette case from her coat, offering me one."
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_114
    Chuheyu "Smoke?"
    show chuhebai nanbeng at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_179
    Chuhebai "...Smoking in a hospital? You're really not afraid that person across the way will catch the smell and come charging over to beat you up?"
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_115
    Chuheyu "Then we'll smoke in secret."
    $ hide_avatar_temporarily()
    "The CEO said this with a perfectly straight face, pulling a bottle of air freshener from her jacket pocket and setting it on the windowsill."
    "At the same time, she reached out again and retrieved an ashtray from behind the window ledge—apparently it had been sitting there for who knows how long."
    show chuheyu ce_miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_116
    Chuheyu "You have to keep this a secret, okay?"
    $ hide_avatar_temporarily()
    "Seriously, how do you manage to sneak around so openly?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_180
    Chuhebai "No thanks. I don't have that habit."
    $ hide_avatar_temporarily()
    "She wasn't shy about it either, lighting up as she leaned against the windowsill. A tiny point of light glowed in the darkness."
    "She took a deep drag, then exhaled."
    $ set_avatar("chuheyu","ce_miyanxiao")
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "The smoke hung in the air like a sigh that refused to dissipate."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_181
    Chuhebai "Things haven't been going well lately?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_118
    Chuheyu "Strictly speaking, nothing ever has."
    voice CHY_119
    Chuheyu "The natural disasters, the treacherous international politics, the enemies lying in wait, and the internal unrest churning like waves."
    voice CHY_120
    Chuheyu "But... how should I put it?"
    $ hide_avatar_temporarily()
    "Chuheyu pointed her cigarette at the night sky, tracing a circle and then a dot, looking every bit like the domineering CEO on TV surveying the world and dictating its fate."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_121
    Chuheyu "None of that worries me as much as you do."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_182
    Chuhebai "……"
    voice CHB_183
    Chuhebai "No, President, tone it down. Pull back a little."
    $ hide_avatar_temporarily()
    "Sometimes I really can't tell whether she's serious or just joking."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_122
    Chuheyu "But it seems to me that my beautiful little flower is a little worried too—"
    $ hide_avatar_temporarily()
    "The cigarette ember flickered in front of me, and her expression suddenly changed."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","")
    voice CHY_123
    Chuheyu "While I've been away these past few days, has Yu Lin said anything to you?"
    $ hide_avatar_temporarily()
    "Before I had fully digested that, Chuheyu tossed the question back to me."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_184
    Chuhebai "Well, no... she hasn't said anything."
    $ set_avatar("chuheyu","yansu")
    voice CHY_124
    Chuheyu "That's good..."
    $ hide_avatar_temporarily()
    "Chuheyu's tone softened, and she seemed a little more at ease."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_185
    Chuhebai "Still, she seemed especially concerned about those flowers."
    show chuheyu jingya onlayer role with dissolve
    $ set_avatar("chuheyu","jingya")
    voice CHY_125
    Chuheyu "Flowers?"
    $ hide_avatar_temporarily()
    "Chuheyu froze for a moment, then gave a somewhat awkward smile."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_126
    Chuheyu "She dug those flowers up herself. Why would she bring them up?"
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_186
    Chuhebai "She dug them up herself?"
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_127
    Chuheyu "……"
    voice CHY_128
    Chuheyu "I bought a lot of seeds. Lavender seeds."
    voice CHY_129
    Chuheyu "I planted them there, thinking I'd be able to see them whenever I wanted, but in the end she still refused. She's always refused."
    $ set_avatar("chuhebai","jingya")
    voice CHB_187
    Chuhebai "So, the person you said you wanted to apologize to back then was Yu Lin?"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_130
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "Chuheyu looked straight at me, then smiled."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_131
    Chuheyu "Forget it, let's not talk about that. Tell me about yourself instead—what are your plans from now on?"
    $ hide_avatar_temporarily()
    "As she spoke, she leaned against the windowsill in the most relaxed pose she could manage."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_188
    Chuhebai "But we haven't finished the topic we were just on—"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_132
    Chuheyu "If you plan to come back to the country, I'll arrange a seat for you on the board of directors. Take your time learning the ropes. Or would you rather go back to Catrilan?"
    $ hide_avatar_temporarily()
    "Chuheyu ignored what I had in mind and kept going."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_133
    Chuheyu "Tell me what you want. With my abilities, I should be able to grant you anything—even a better position for you at Catrilan."
    voice CHY_134
    Chuheyu "The old man said in his will that he didn't want you involved in the company's affairs, yet he still left his shares to you."
    voice CHY_135
    Chuheyu "Since that's the case, I think the path you take should be your own decision."
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_096
    Diandengren "She's hiding something."
    $ hide_avatar_temporarily()
    "The Lamplighter voiced my thoughts."
    $ set_avatar("chuhebai","yansu")
    voice CHB_189
    Chuhebai "You know, I came back for only one thing—I want to recover my memories."
    show chuheyu miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_136
    Chuheyu "No problem. What do you want to know?"
    $ hide_avatar_temporarily()
    "Chuheyu didn't seem surprised by my question, but her answer was another evasion of it."
    "Since I know nothing, there's nothing I can even ask about."
    $ set_avatar("chuhebai","yansu")
    voice CHB_190
    Chuhebai "You know what I care about?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_137
    Chuheyu "Then you should also know what I care about."
    $ hide_avatar_temporarily()
    "There was confusion in her eyes at first, and then it sank into sorrow."
    show chuheyu ce_beishang onlayer role with dissolve
    $ set_avatar("chuheyu","ce_beishang")
    voice CHY_138
    Chuheyu "What I care about is you."
    $ set_avatar("chuhebai","yansu")
    voice CHB_191
    Chuhebai "But what I care about is—"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_139
    Chuheyu "Do you really think this conversation is happening for the first time?"
    $ hide_avatar_temporarily()
    "The sorrow deepened, grew heavier."
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_140
    Chuheyu "Yes, you'll move forward, pressing on without hesitation, just like before."
    voice CHY_141
    Chuheyu "Then disappointment, then hurt, then muttering 'This shouldn't have happened,' before falling into a long sleep like Sleeping Beauty."
    voice CHY_142
    Chuheyu "Finally, after days or even weeks of sleep, she woke up a hollow shell, having to start over from scratch—even who she was and where she was."
    voice CHY_143
    Chuheyu "Of course, you won't remember any of it. All the hurt, the pain, the screaming—you'll forget it all once you wake up."
    voice CHY_144
    Chuheyu "But we remember—only those of us who were there remember..."
    $ hide_avatar_temporarily()
    "At this, she let out a long sigh."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_145
    Chuheyu "Or do you really think that, in the end, your going abroad was the old man's decision alone?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_192
    Chuhebai "No, I don't."
    $ hide_avatar_temporarily()
    "Sending a child who was already in poor health overseas... that can't have been a decision made lightly."
    "But if that's the case, what's the point of my coming back?"
    "……"
    play sound "audio/effect/zhuozi.mp3"
    "Clang!"
    play music bgm_jinzhang fadein 1.0
    $ hide_avatar_temporarily()
    "While I was still thinking, the door was shoved open roughly, and then a basin of water was splashed in."
    show chuheyu ce_miyanxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_146
    Chuheyu "Ah, Yulin, you're here~"
    $ hide_avatar_temporarily()
    "As she spoke, Chuheyu sidestepped the basin of water, not forgetting to stub out the cigarette butt in the ashtray."
    "And then Yulin appeared at the doorway like a zombie."
    show yulin shengqi at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","shengqi")
    voice YL_101
    Yulin "Chuheyu!! Who gave you the nerve to light up in MY hospital?!"
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_147
    Chuheyu "I used to smoke in here all the time, and I never saw you react like this."
    $ set_avatar("yulin","shengqi")
    voice YL_102
    Yulin "It was different when no one was staying in this room; now that Hebai's back, you still— what are you trying to do?"
    $ hide_avatar_temporarily()
    "Chuheyu leaned in close to my ear."
    $ set_avatar("chuheyu","ce_miyanxiao")
    voice CHY_148
    Chuheyu "Hebai, this one's a total buzzkill—no smoking, no dramas—how about coming with me instead? I'll show you something good."
    $ set_avatar("yulin","shengqi")
    voice YL_103
    Yulin "Chuheyu!!!"
    $ hide_avatar_temporarily()
    "In the end, the two of them kept making a racket in my room until well past midnight before finally leaving separately—and they even argued on the way out."
    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    hide yulin onlayer role with dissolve
    scene bg yewan onlayer background with dissolve
    stop music
    $ set_avatar("yulin","shengqi")
    voice YL_104
    Yulin "You always—!! You always do things without warning, leaving people completely unprepared!"
    $ set_avatar("chuheyu","miyanxiao")
    voice CHY_149
    Chuheyu "But when I told you before, you complained that I was being annoying and said I should just decide for myself."
    $ set_avatar("yulin","shengqi")
    voice YL_105
    Yulin "This time is different. This time, it's... it's about Hebai!"
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Slap!"
    "The door was gently pulled shut."
    scene bg bingfang_dengguang onlayer background with dissolve
    "Compared with the chaos just moments ago, the sudden silence left me feeling a little unsettled."
    "The Lamplighter, who had stayed silent the whole time, suddenly spoke up."
    show yuxin weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_097
    Diandengren "Does it feel like you've suddenly become very popular?"
    $ set_avatar("chuhebai","tanqi")
    voice CHB_193
    Chuhebai "But I don't know why I'm so popular. I just feel like everyone keeps holding back whatever they want to say to me."
    show yuxin ce_sikao onlayer role with dissolve
    $ set_avatar("yuxin","ce_sikao")
    voice DDR_098
    Diandengren "That's true, but..."
    $ hide_avatar_temporarily()
    "The Lamplighter tilted their head and thought it over for a moment."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_099
    Diandengren "Or maybe they truly don't dare say anything."
    $ set_avatar("chuhebai","sikao")
    voice CHB_193_1
    Chuhebai "Because they're worried about me?"
    $ set_avatar("yuxin","weixiao")
    voice DDR_100
    Diandengren "Because they love you."
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    hide yuxin onlayer role with dissolve
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yisheng fadein 1.0
    
    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "Late at night, the dream arrived as expected."
    "And I was back in the therapy room, back in that room filled with the scent of pine and the crackle of matches."
    "Watching the doctor read, I shifted slightly in my seat."
    show chuhebai jingya at stand_right onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_194
    Chuhebai "You seem to have been looking forward to meeting me lately."
    $ hide_avatar_temporarily()
    "Before, they basically only came to see me once a month, and before coming, they would ask the Lamplighter to arrange a time with me."
    "But now—"
    show yisheng yisheng at stand_left onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_024
    Yisheng "To keep track of your condition, I did an assessment and think once a week is a very reasonable option."
    $ hide_avatar_temporarily()
    "She seemed to sense something, her brow furrowing as she turned back."
    $ set_avatar("yisheng","yisheng")
    voice Doc_025
    Yisheng "Didn't the Lamplighter tell you?"
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_101
    Diandengren "You tell her yourself~ If I went to tell her, she'd definitely think it was a big hassle, and then complain to me about it."
    $ set_avatar("yisheng","yisheng")
    voice Doc_026
    Yisheng "Fine... I'm always the bad guy."
    $ hide_avatar_temporarily()
    "As she spoke, she tapped the book in her hand."
    $ set_avatar("yisheng","yisheng")
    voice Doc_027
    Yisheng "Let's get straight to the point— what do you think of what Heyu said to you earlier?"
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_195
    Chuhebai "What did she say?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_028
    Yisheng "What do you want to do next?"
    $ hide_avatar_temporarily()
    "The therapist's tone sounded a little disapproving of me."
    $ set_avatar("yisheng","yisheng")
    voice Doc_029
    Yisheng "Xiaoyu gave you time to rest, so you wouldn't stir up an even bigger mess here."
    voice Doc_030
    Yisheng "Heyu gave you a choice, letting you choose what you wanted to do."
    voice Doc_031
    Yisheng "But from what I can see, you still can't seem to make up your mind?"
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_196
    Chuhebai "...Do you think this is my fault?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_032
    Yisheng "I didn't say that."
    $ hide_avatar_temporarily()
    "She immediately lost her steam."
    $ set_avatar("yisheng","yisheng")
    voice Doc_033
    Yisheng "I just don't want to see you like this. You have so many people who love you and care about you. Why can you still be so indifferent to all of it?"
    voice Doc_034
    Yisheng "I also know that it isn't your fault that you're the way you are."
    voice Doc_035
    Yisheng "But I just don't want... you to hurt the person you were supposed to love, and then hurt yourself too."
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_197
    Chuhebai "Is it really that bad?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_036
    Yisheng "Someone can talk about the death of their own family with a blank face and admit they feel nothing about it."
    voice Doc_037
    Yisheng "From the perspective of a normal person, tell me—is there anything wrong with that?"
    voice Doc_038
    Yisheng "Tell me, in these five years, apart from your unconscious cruelty and teasing, how many people have you actually connected with?"
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_198
    Chuhebai "Doctor..."
    $ hide_avatar_temporarily()
    "That left me speechless."
    $ set_avatar("chuhebai","youyu")
    voice CHB_199
    Chuhebai "I think being with you... is enough."
    $ set_avatar("yisheng","yisheng")
    voice Doc_039
    Yisheng "Someday, we'll all leave you."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_200
    Chuhebai "Huh? When?"
    $ hide_avatar_temporarily()
    "I deliberately struck a relaxed pose."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_201
    Chuhebai "Should we hold a banquet that day and give you a proper sendoff?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_040
    Yisheng "Do you really think every parting ends with a proper goodbye?"
    voice Doc_041
    Yisheng "By the time the day comes for them to leave, you might not even remember it—only a heart full of regret will remain."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_202
    Chuhebai "I..."
    $ set_avatar("yisheng","yisheng")
    voice Doc_042
    Yisheng "Do you really not regret it?"
    $ hide_avatar_temporarily()
    "The doctor's tone made me feel like I was supposed to be in pain—or perhaps that I really was in pain."
    $ set_avatar("chuhebai","youyu")
    voice CHB_203
    Chuhebai "...Losing my memory isn't my fault."
    $ set_avatar("yisheng","yisheng")
    voice Doc_043
    Yisheng "But you're exploiting your own innocence."
    voice Doc_044
    Yisheng "Xiaoyu, Heyu, even the Lamplighter—they all know what's wrong with you."
    voice Doc_045
    Yisheng "So everyone handles you with kid gloves, and everyone goes out of their way to accommodate your wishes."
    voice Doc_046
    Yisheng "Of course, I'm not saying you're at fault. It's just that what you're doing right now is dangerous."
    voice Doc_047
    Yisheng "You know there's a pit ahead, yet you march straight into it anyway, forcing everyone else to build a bridge for you."
    voice Doc_048
    Yisheng "Do you realize that?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_204
    Chuhebai "I can't say I haven't..."
    $ hide_avatar_temporarily()
    "At least, I can sense Yu Lin's hesitation to speak her mind around me, and Chu Heyu's dodging and hiding."
    "But sometimes, this evasive attitude stings more than any real harm could."
    $ set_avatar("yisheng","yisheng")
    voice Doc_049
    Yisheng "Lamplighter."
    $ hide_avatar_temporarily()
    "The psychiatrist seemed to sense my conflicted thoughts and turned around."
    $ set_avatar("yisheng","yisheng")
    voice Doc_050
    Yisheng "Could you come over and make a cup of tea, please? Thank you."
    $ set_avatar("yuxin","jingya")
    voice DDR_102
    Diandengren "You actually know how to say 'thank you'? How unusual."
    $ hide_avatar_temporarily()
    "Despite saying that, the Lamplighter still walked over to me with a teapot."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_103
    Diandengren "Floral tea is my preference. If you don't like it, I'm not switching."
    $ hide_avatar_temporarily()
    "The two little suns in the cup swirled and spun, and the fragrance of flowers filled the room."
    "I raised the cup just as one of the lilies dissolved in the water, its fallen petals dancing gracefully inside."
    show chuhebai beishang onlayer role with dissolve
    $ set_avatar("chuhebai","beishang")
    voice CHB_205
    Chuhebai "Those flowers..."
    $ set_avatar("yisheng","yisheng")
    Yisheng "……"
    voice Doc_051
    Yisheng "Lamplighter!!!"
    $ hide_avatar_temporarily()
    "The psychiatrist looked like they really wanted to smash their book over the Lamplighter's head, but ultimately held back."
    $ set_avatar("yisheng","yisheng")
    voice Doc_052
    Yisheng "Anyway... I don't want to see you spend the rest of your life clutching those regrets,"
    voice Doc_053
    Yisheng "But perhaps, before dealing with your own regrets, you should care for those who care about you, so you don't end up regretting it for the rest of your life."
    voice Doc_054
    Yisheng "Try to think of them as if you were them—that's the advice I want to give you."
    voice Doc_055
    Yisheng "Go to them, think about why they became this way, and then, in the end, hold them."
    voice Doc_056
    Yisheng "You weren't the only victim of what happened five years ago."
    voice Doc_057
    Yisheng "Victims shouldn't keep hurting one another. It's time for you to grow up and do what adults do."
    $ hide_avatar_temporarily()
    "The doctor took a sip of the floral tea."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_206
    Chuhebai "Huh???"
    hide yisheng onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    "All I could see was the figure before me growing blurrier, and the doctor's voice growing fainter."
    stop music
    stop sound
    scene bg black onlayer background with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_058
    Yisheng "May everything you've been through become your strength instead of your regret."
    $ hide_avatar_temporarily()
    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0

    window show
    $ quick_menu = True


    $ hide_avatar_temporarily()
    "Without any warning, the earthquake struck."
    "I was reading at the time. I felt a little dizzy, then a wave of weightlessness."
    "The ceiling lights flickered, then went out all at once, leaving the entire ward lit only by the faint green glow of the emergency lights."
    "Then, a message from Sister Wu came through on my phone."
    Wujie "Second Miss! Earthquake!"
    $ hide_avatar_temporarily()
    "Thanks to years of training, I ducked under the desk almost instinctively."
    "After the sharp rise in the frequency of natural disasters observed in 2028, earthquake preparedness drills became a daily routine nearly everywhere."
    "And people with mobility issues like me were given particular attention."
    "It's just that—"
    scene fj 11 onlayer background with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_207
    Chuhebai "I feel kind of nostalgic..."
    $ hide_avatar_temporarily()
    "From under the desk, I watched the green emergency lights on the ceiling, the soft green light flowing through them before spreading outward."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_104
    Diandengren "You've hidden under the desk quite a few times before, haven't you?"
    $ hide_avatar_temporarily()
    "At some point, the Lamplighter wrapped their arms around me from behind."
    $ set_avatar("yuxin","weixiao")
    voice DDR_105
    Diandengren "Do you still feel uneasy about this?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_208
    Chuhebai "I don't know. I'm not sure, it's just... I keep feeling like I've spent time in a small space like this before."
    voice CHB_209
    Chuhebai "The smell of dust and brick, the feel of blood. For so, so long, no one came looking for me. There was no..."
    $ set_avatar("yuxin","weixiao")
    voice DDR_106
    Diandengren "I'm right here. I'm here with you."
    $ hide_avatar_temporarily()
    "Even though I knew the Lamplighter existed only in my imagination, right then I could even feel the warmth of her body."
    $ set_avatar("yuxin","weixiao")
    voice DDR_107
    Diandengren "I will always be by your side."
    $ set_avatar("chuhebai","youyu")
    voice CHB_210
    Chuhebai "...I know."
    $ hide_avatar_temporarily()
    "The earthquake stopped soon, but almost the instant it stopped, the door was pulled open—"
    play sound "audio/effect/kaimensheng.mp3"
    scene bg bingfang_baitian onlayer background
    show yulin huangzhang at stand_left onlayer role with dissolve
    play music bgm_youyu fadein 1.0
    $ set_avatar("yulin","huangzhang")
    voice YL_106
    Yulin "Are you okay????"
    $ hide_avatar_temporarily()
    "On seeing me hiding under the desk, Yulin froze for a moment, then her face shifted to an expression of relief so profound it looked like she was about to cry."
    show yulin beishang onlayer role with dissolve
    $ set_avatar("yulin","beishang")
    voice YL_107
    Yulin "Good, you're okay."
    $ hide_avatar_temporarily()
    "Could she have come up during the earthquake?"
    show wujie jingya at stand_right onlayer role with dissolve
    $ set_avatar("wujie","jingya")
    voice WJ_036
    Wujie "Di—Director?"
    $ hide_avatar_temporarily()
    "Sister Wu appeared shortly after."
    show yulin ce_yansu onlayer role with dissolve
    $ set_avatar("yulin","ce_yansu")
    voice YL_108
    Yulin "Power's switched over to emergency supply. Any word from the city?"
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_037
    Wujie "An aluminum smelter and the power plant both have problems. The situation isn't good."
    $ set_avatar("yulin","ce_yansu")
    voice YL_109
    Yulin "Understood."
    voice YL_110
    Yulin "Sister Wu, keep an eye on her. She's not to leave the top floor for the next three days."
    hide yulin onlayer role with dissolve
    $ hide_avatar_temporarily()
    "With that, Yulin disappeared at the hallway doorway, the sound of her call still trailing behind as she vanished."
    $ set_avatar("yulin","yansu")
    voice YL_111
    Yulin "Facilities, facilities! Haven't you gotten that backup generator running yet?"
    $ set_avatar("yuxin","ce_duzui")
    voice DDR_108
    Diandengren "Ah... this is a problem."
    $ hide_avatar_temporarily()
    "The Lamplighter let out a soft sigh at the windowsill, and I followed her gaze outside."
    hide wujie onlayer role with dissolve
    scene bg huanghun onlayer background with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_211
    Chuhebai "You're right..."
    $ hide_avatar_temporarily()
    "Countless ambulances from the hospital raced into the distance, their sirens wailing one after another."
    "The time that followed was like a dream."
    "It seemed she had been given a strict order. Sister Wu stood guard outside my room door, never leaving her post, not for a moment, twenty-four hours a day."
    "I couldn't even leave my room. The air conditioning ran constantly, and classical music played over the PA on an endless loop."
    "Even so, I could still faintly hear the sounds outside the door."
    Huanzhe "It hurts..."
    Yihurenyuan "Hang in there a little longer. I'll go get you some painkillers."
    "There must have been too many injured patients coming in, so beds had to be set up temporarily in the hallway, with the patients sorted out afterward."
    "During that time, Chu Heyu also called me."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_150
    Chuheyu "Hebai, how are things on your end?"
    $ hide_avatar_temporarily()
    "In the video, she had a bandage wrapped around her forehead, yet wore an expression as if nothing were wrong."
    $ set_avatar("chuheyu","weixiao")
    voice CHY_151
    Chuheyu "Me? I'm fine. Just a scratch."
    voice CHY_152
    Chuheyu "I'll have quite a lot to take care of over the next few days. While you're at the hospital, just listen to Yu Lin for me, okay?"
    $ hide_avatar_temporarily()
    Kongbai_s "过了两天，我总算被允许走出房间，但只被允许在VIP层移动。"
    Kongbai_s "The moment I stepped outside, even though I tried to ignore it, I could smell the air freshener and disinfectant."
    Kongbai_s "I felt severely unwell and dizzy, so I had no choice but to walk back to my room and stare blankly at the windowsill."
    nvl hide
    nvl clear
    scene bg bingfang_baitian onlayer background with dissolve
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_212
    Chuhebai "For this earthquake, how many casualties are there locally?"
    $ hide_avatar_temporarily()
    "Sister Wu seemed to have anticipated that I would ask this question."
    show wujie yansu at stand_right onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_038
    Wujie "Director Yu gave explicit instructions that you are not to have access to information like this."
    $ hide_avatar_temporarily()
    "Besides, someone who faints at the sight of blood would only become a burden if they collapsed at a time like this."
    $ set_avatar("chuhebai","youyu")
    voice CHB_213
    Chuhebai "Sigh..."
    $ set_avatar("wujie","yansu")
    voice WJ_039
    Wujie "You look like you blame yourself?"
    $ hide_avatar_temporarily()
    "The world is in disaster, enjoying so many conveniences myself, yet unable to help in the slightest, like a useless person—that is exactly how I feel right now."
    "Especially when you know that everyone else is throwing themselves into this."
    "At least, if I weren't with the Chu family but in Katrilan, I could control a dozen or so rescue drones by myself right now."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_040
    Wujie "This isn't your fault."
    $ hide_avatar_temporarily()
    "Sister Wu hesitated for a long moment."
    $ set_avatar("wujie","minzui")
    voice WJ_041
    Wujie "No one can blame you."
    $ set_avatar("chuhebai","youyu")
    voice CHB_214
    Chuhebai "I can manage on my own, Sister Wu."
    $ hide_avatar_temporarily()
    "Through the window, I watched Yu Lin's office, packed with people."
    $ set_avatar("chuhebai","youyu")
    voice CHB_215
    Chuhebai "I can manage on my own."
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg gongyuan onlayer background with dissolve
    play music bgm_anjing fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "And, as if to confirm the words I had just spoken..."
    "On the fifth day, when I was allowed to go out for a walk, I overheard two people talking by the flowerbeds."
    show chuheyu ce_kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_153
    Chuheyu "Although the production lines had all been reinforced against earthquakes, the sudden loss of power while the equipment was running at high voltage still caused damage."
    voice CHY_154
    Chuheyu "The factory has suffered roughly ten percent in irreparable losses. Although some people were injured, thankfully, no one died."
    voice CHY_155
    Chuheyu "Even so, the impact of this earthquake will leave us badly weakened for some time—how are things on your end?"
    $ hide_avatar_temporarily()
    "Yu Lin sat hunched over by the flowerbed, while Chu Heyu stood beside her, lighting a cigarette and taking slow drags."
    show yulin yansu at stand_left onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_112
    Yulin "I'm fine, actually. Luckily, I had a few backup generators ready."
    voice YL_113
    Yulin "But the sudden influx of patients still overwhelmed the hospital's capacity to take them in... Thank you."
    $ hide_avatar_temporarily()
    "Chu Heyu held out the cigarette, and Yu Lin took it as naturally as ever."
    "The ember flickered between them, and in its glow were the exhausted expressions neither of them could put into words."
    show chuheyu ce_sikao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_sikao")
    voice CHY_156
    Chuheyu "Yu Lin, have you thought about that?"
    $ set_avatar("yulin","yansu")
    voice YL_114
    Yulin "【Jingwei Project】?"
    $ hide_avatar_temporarily()
    "It seemed the two of them had been thinking about the same thing."
    show chuheyu sikao onlayer role with dissolve
    $ set_avatar("chuheyu","sikao")
    voice CHY_157
    Chuheyu "Look, the chance to unseal 【Patient Zero】 is right in front of us—"
    voice CHY_158
    Chuheyu "Right now, all that's missing is a few data points—the data we stumbled upon by sheer luck back then—"
    voice CHY_159_old
    Chuheyu "If the 【Jingwei Drug】 is successfully developed, these losses will be nothing. I could even double the value of the Chu family."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_115
    Yulin "If the 【Jingwei Drug】 is successfully developed, the survival rate of those affected by the disaster could rise by at least thirty percent."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_160
    Chuheyu "And now, the opportunity is right in front of us."
    $ set_avatar("yulin","minzui")
    voice YL_116
    Yulin "As long as we can get our hands on the 【Jingwei Drug】."
    $ hide_avatar_temporarily()
    Liangren "……"
    "The two of them passed the cigarette back and forth, taking puff after puff. I watched the ember between them visibly shrink, faster and faster."
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_162
    Chuheyu "Forget it..."
    $ hide_avatar_temporarily()
    "Chu Heyu merely sighed, and after a moment of silence, Yu Lin only murmured in agreement."
    show yulin ce_minzui onlayer role with dissolve
    $ set_avatar("yulin","ce_minzui")
    voice YL_118
    Yulin "Yeah, forget it. Things haven't reached the point of no return."
    voice YL_119
    Yulin "It's true that having the 【Jingwei Drug】 would make things far better than they are now, but who can predict what the future holds?"
    voice YL_120
    Yulin "That said, development of the 【Jingwei Drug】 may have to be put on hold for a while."
    $ hide_avatar_temporarily()
    "At that, Yu Lin paused for a moment."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_121
    Yulin "What about you? How are things on your end?"
    show chuheyu ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_163_old
    Chuheyu "The Group's recent report from its Extreme Environment Development Department confirms that many of the designs proved their practical value in this earthquake."
    voice CHY_164
    Chuheyu "If we can work well with the Caterilan Institute of Technology, this could actually be an opportunity to update our equipment and designs."
    show yulin buman onlayer role with dissolve
    $ set_avatar("yulin","buman")
    voice YL_122
    Yulin "What about the money?"
    $ hide_avatar_temporarily()
    "There seemed to be a note of displeasure in Yulin's voice."
    $ set_avatar("yulin","buman")
    voice YL_123
    Yulin "I can already tell you're short on cash."
    voice YL_124
    Yulin "I already told you I'd put the 【Jingwei Program】 on hold. What about you?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_165
    Chuheyu "……"
    voice CHY_166
    Chuheyu "All right! I get it! I'll sell off some of the company's business operations to raise the money."
    $ hide_avatar_temporarily()
    "As he spoke, Chuheyu placed the remaining cigarette butt on the edge of the flowerbed and stubbed it out."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_167
    Chuheyu "Seriously, did you have to make me say it out loud?"
    $ hide_avatar_temporarily()
    "Yulin stood up and patted Chuheyu on the shoulder."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_125
    Yulin "...I know things are hard for you too, but we both have to be on the same page about something like this."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_168
    Chuheyu "That's exactly why I don't like having these little meetings with you—every time, we end up talking about something so heavy."
    $ set_avatar("yulin","yansu")
    voice YL_126
    Yulin "I don't want to either. And if you want to hear complaints, I've got plenty. Look, that 【Patient Zero】 is right over there—"
    $ set_avatar("chuheyu","weixiao")
    voice CHY_169
    Chuheyu "Fine, fine, fine! Stop! I know it's hard for you too! I'm sorry—I shouldn't have just complained to you about all this!"
    $ hide_avatar_temporarily()
    "Just as the atmosphere between the two of them warmed up, the buzz of their phones shattered the calm almost simultaneously."
    play sound "audio/effect/shoujizhendong.mp3"
    "Buzz!!"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_170
    Chuheyu "...Looks like we're both pretty busy, huh?"
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_127
    Yulin "Yeah."
    $ hide_avatar_temporarily()
    "Yulin looked deeply reflective."
    $ set_avatar("yulin","tanqi")
    voice YL_128
    Yulin "Who knows when we'll next meet like this?"
    show chuheyu ce_huaixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_huaixiao")
    voice CHY_171
    Chuheyu "Probably... in Hebai's room."
    show yulin shengqi onlayer role with dissolve
    $ set_avatar("yulin","shengqi")
    voice YL_129
    Yulin "You dare!?"
    $ hide_avatar_temporarily()
    "Yulin kicked toward Chuheyu, but she dodged the blow with effortless grace."
    hide yulin onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    scene bg qingtian onlayer background with dissolve
    "Seeing that there was no point in staying, I chose to leave as well."
    "But the word they had mentioned kept lingering in my mind, refusing to fade, echoing there even in my dreams."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg xinlikaidaoshi_huiyi onlayer background with dissolve

    window show
    $ quick_menu = True
    $ set_avatar("yisheng","yisheng")
    voice Doc_023
    Yisheng "The Flame Emperor had a daughter named Nüwa. Nüwa wandered the Eastern Sea, drowned, and never returned. Thus she became Jingwei, who would forever carry twigs and stones from the Western Hills to fill the Eastern Sea."
    $ hide_avatar_temporarily()
    "For some reason, the word 'Jingwei' inexplicably rippled through my heart, and somewhere deep within, I sensed something."
    $ hide_avatar_temporarily()
    "It feels like as long as I can hold on to it, I won't have to be the way I am now."
    $ set_avatar("yuxin","weixiao")
    voice DDR_109
    Diandengren "But this world doesn't have such miraculous elixirs, and besides, compared to the illness in your body, the illness in your heart is far more serious."
    voice DDR_110
    Diandengren "And perhaps you've noticed already, you're not the only one with an illness of the heart."
    voice DDR_111
    Diandengren "With the events of that year at the center of it all, everyone is sick. Everyone."
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True

    $ hide_avatar_temporarily()
    "When I woke, there was a reassuring warmth against my chest, and the steady sound of breathing in my ear."
    show chuhebai jingya at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_216
    Chuhebai "Yu... Lin...?"
    $ hide_avatar_temporarily()
    "The moment I spoke, I caught sight of Sister Wu sitting in the corner."
    show wujie weixiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_042
    Wujie "Shh—"
    $ hide_avatar_temporarily()
    "Without making a sound, she gestured for me to stay quiet, then stepped forward and adjusted the blanket draped over Yulin."
    $ set_avatar("wujie","weixiao")
    voice WJ_043
    Wujie "Let Boss Yu sleep a little longer. She just wants to listen to the sound of your heart."
    $ set_avatar("chuhebai","jingya")
    voice CHB_217
    Chuhebai "The sound of your heart?"
    $ hide_avatar_temporarily()
    "The remark left me momentarily stunned, and Sister Wu seemed to realize only then what she had just said."
    "She gave a bitter smile, pulled up a chair, and sat down beside the bed."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_044
    Wujie "Sorry, actually, I don't really understand either."
    voice WJ_045
    Wujie "After finishing her rounds last night, Boss Yu said she wanted to stop by your room for one last look."
    voice WJ_046
    Wujie "And then she just collapsed right here."
    $ hide_avatar_temporarily()
    "Wouldn't that be terrifying??"
    show chuhebai huangzhang onlayer role with dissolve
    $ set_avatar("chuhebai","huangzhang")
    voice CHB_218
    Chuhebai "Could it be—"
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_047
    Wujie "倒下后立刻就用房间里的MT20确认过了，只是太累了而已，没有其他问题，不用担心。"
    $ hide_avatar_temporarily()
    "As if sensing my concern, Sister Wu jumped in with the answer."
    $ set_avatar("wujie","yansu")
    voice WJ_048
    Wujie "I was going to at least have her moved somewhere else to rest, but—"
    $ hide_avatar_temporarily()
    "At this point, Sister Wu paused and let out a soft sigh."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_049
    Wujie "Boss Yu refused to let go no matter what, holding you like that, saying she wanted to hear the sound of your heart."
    voice WJ_050
    Wujie "We all talked it over. Since she's sleeping so soundly for once, we decided to let her keep sleeping like this—until you wake up."
    $ hide_avatar_temporarily()
    "At this, Sister Wu turned to look at me."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_051
    Wujie "If the Second Miss finds it inconvenient, it's perfectly fine to wake her up."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_219
    Chuhebai "With things said to this extent, how could I possibly bear to wake her?"
    $ set_avatar("yuxin","duzui")
    voice DDR_112
    Diandengren "If anything, the way she emphasizes all this makes me wonder if there's some favoritism at play."
    $ hide_avatar_temporarily()
    "The Lamplighter had appeared at some point, wearing an indifferent expression as he spoke words that left me deeply pensive."
    "Favoritism..."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_220
    Chuhebai "Sister Wu."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_052
    Wujie "Hm?"
    $ hide_avatar_temporarily()
    "Sister Wu leaned forward slightly, perhaps thinking I wanted to pick something up, but—"
    $ set_avatar("chuhebai","yansu")
    voice CHB_221
    Chuhebai "Although I didn't ask you about it specifically, you're the one who saw me off at the airport back then—you should know me and Yu Lin from five years ago, right?"
    $ hide_avatar_temporarily()
    "Sister Wu paused mid-motion, then sat back down."
    show wujie kuxiao onlayer role with dissolve
    $ set_avatar("wujie","kuxiao")
    voice WJ_053
    Wujie "That's right."
    $ set_avatar("chuhebai","yansu")
    voice CHB_222
    Chuhebai "Has anything like this happened before?"
    $ hide_avatar_temporarily()
    "I paused, then added."
    $ set_avatar("chuhebai","yansu")
    voice CHB_223
    Chuhebai "The time Director Yu fell asleep on me."
    $ hide_avatar_temporarily()
    "A look of sorrow—or was it heartache?—flashed across Sister Wu's face."
    show wujie minzui onlayer role with dissolve
    $ set_avatar("wujie","minzui")
    voice WJ_054
    Wujie "Back then, the Second Miss was the only light for President Yu and President Chu."
    $ hide_avatar_temporarily()
    "The only light..."
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_113
    Diandengren "Looks like she was loved."
    $ hide_avatar_temporarily()
    "And even now, I can still feel that love lingering on me."
    "But it was only a reflection of the past cast upon me—it had nothing to do with me."
    "………………"
    "………"
    show yulin jingya at stand_middle onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_130
    Yulin "...Hebai?"
    $ hide_avatar_temporarily()
    "Just as I was considering whether to ask Sister Wu any more questions, or perhaps do something else, Yu Lin woke up."
    "She looked at me first, then at Sister Wu sitting beside me, and instantly understood the situation."
    show yulin huangzhang onlayer role with dissolve
    $ set_avatar("yulin","")
    voice YL_131
    Yulin "Did I fall asleep here?"
    $ hide_avatar_temporarily()
    "Sister Wu quickly rose."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_055
    Wujie "We all agreed that you'd be best off resting here."
    show yulin ce_tanqi onlayer role with dissolve
    $ set_avatar("yulin","ce_tanqi")
    voice YL_132
    Yulin "Mm..."
    $ hide_avatar_temporarily()
    "Yu Lin rubbed her brow, while the Lamplighter smirked nearby."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_114
    Diandengren "Looks like, at her level, even where to sleep at night requires a group discussion."
    $ hide_avatar_temporarily()
    "That's how it is when someone's position is important enough. Many decisions don't have to be made by her, but they have to make sure she can be found."
    $ set_avatar("yulin","ce_tanqi")
    voice YL_133
    Yulin "While I'm resting, is there anything that needs my decision?"
    $ set_avatar("wujie","yansu")
    voice WJ_056
    Wujie "Everything's fine. There are a few minor issues, but the others can handle them."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_134
    Yulin "All right."
    $ hide_avatar_temporarily()
    "Yulin nodded."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_135
    Yulin "You two seemed to be chatting just now. What were you talking about?"
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_057
    Wujie "I said... back then, the Second Miss was our only light."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_136
    Yulin "Our only light..."
    $ hide_avatar_temporarily()
    "Yulin's brow finally relaxed, and she leaned back against the chair in a very comfortable posture."
    $ set_avatar("yulin","weixiao")
    voice YL_137
    Yulin "No wonder I just had such a warm dream."
    $ hide_avatar_temporarily()
    "Wujie gave a slight bow."
    show wujie yansu onlayer role with dissolve
    $ set_avatar("wujie","yansu")
    voice WJ_058
    Wujie "I'm sorry... I overstepped my bounds."
    $ set_avatar("yulin","weixiao")
    voice YL_138
    Yulin "I understand what you were thinking, but now... isn't the time. Please go outside for now."
    $ hide_avatar_temporarily()
    "Yulin pointed toward the door, but compared with how she was in the office earlier, her attitude could hardly be called anything but gentle."
    $ set_avatar("wujie","yansu")
    voice WJ_059
    Wujie "Yes."
    $ hide_avatar_temporarily()
    "Wujie said nothing, simply stepping outside and closing the door behind her."
    hide wujie onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    "Click!"
    "With a sharp click, only Yu Lin and I remained in the ward."
    "The hands of the wall clock now pointed to half past nine in the morning. The sunlight outside was just right, casting a white halo around the sparrow on the windowsill."
    "Just as I thought this calm would continue, Yu Lin spoke."
    play music bgm_yulin fadein 1.0
    show yulin ce_weixiao onlayer role with dissolve
    $ set_avatar("yulin","ce_weixiao")
    voice YL_139
    Yulin "You're being discharged in two days. I've already talked it over with Heyu."
    voice YL_140
    Yulin "We both agreed that once things have settled down, it'd be safer to send you straight back to Catrinan."
    voice YL_141
    Yulin "Of course, what matters most is what you think."
    $ hide_avatar_temporarily()
    "As she said this, Yu Lin sat up little by little, straightening herself out before looking at me."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_142
    Yulin "What do you think?"
    show chuhebai tanqi onlayer role with dissolve
    $ set_avatar("chuhebai","tanqi")
    voice CHB_224
    Chuhebai "This... came out of nowhere?"
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_115
    Diandengren "You know it isn't really sudden. The company suddenly ran into trouble, and with you here, they can't devote themselves fully to dealing with it."
    $ set_avatar("yuxin","weixiao")
    voice DDR_116
    Diandengren "You're simply unwilling to accept it."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_225
    Chuhebai "What about the 【Jingwei Plan】?"
    $ hide_avatar_temporarily()
    "I truly am unwilling to accept it."
    $ set_avatar("chuhebai","yansu")
    voice CHB_226
    Chuhebai "If I'm not mistaken, the company is currently deadlocked over whether to continue the 【Jingwei Plan】 because of cash-flow problems."
    voice CHB_227
    Chuhebai "The overseas faction and the local faction are almost evenly matched in voting power, and the second vote will be held this month."
    voice CHB_228
    Chuhebai "Are you really not going to try any harder? For the 【Jingwei Plan】."
    show yulin ce_jingya onlayer role with dissolve
    $ set_avatar("yulin","ce_jingya")
    voice YL_142_1
    Yulin "The 【Jingwei Plan】?"
    $ hide_avatar_temporarily()
    "Yu Lin was a little surprised that I would bring up the name, but her surprise lasted only a moment before fading."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_143
    Yulin "Honestly, I'd thought about this before."
    voice YL_144
    Yulin "I thought about how, once you came back, I'd have to do everything in my power to beg you to vote for me before Heyu could get to you, so the plan could go ahead."
    voice YL_145
    Yulin "I thought about a lot of things. A lot."
    voice YL_146
    Yulin "What to wear, what to say, what expression to put on."
    voice YL_147
    Yulin "But on the day you came, the hospital was unusually crowded, so I could only head into the operating room as usual."
    show yulin minzui onlayer role with dissolve
    $ set_avatar("yulin","minzui")
    voice YL_148
    Yulin "Later, I thought about keeping you at the hospital so I could make a better impression on you, but in the end I was as busy with work as ever."
    voice YL_149
    Yulin "Your room was directly across the hall from mine, but even knowing that, I still had no idea what to say, even if I knocked on your door."
    $ hide_avatar_temporarily()
    "At that, Yulin gave a bitter smile."
    show yulin tanqi onlayer role with dissolve
    $ set_avatar("yulin","tanqi")
    voice YL_150
    Yulin "Sorry, I just... I didn't know what to say, so in the end I was talking about nothing but my own affairs."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_229
    Chuhebai "I understand. I have that same troublesome constitution, too."
    $ hide_avatar_temporarily()
    "The sort that makes you faint on the spot, anytime and anywhere, if you don't take care to adjust your mindset."
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_151
    Yulin "Back to the 【Jingwei Project】... now... actually, there's no need to get hung up on all this anymore."
    voice YL_152
    Yulin "As for Jingwei, I've reached an agreement with Heyu. The entire 【Jingwei Project】 is being sealed away."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_230
    Chuhebai "Sealed away? Then what about the business tied to 【Red Sea】—"
    $ set_avatar("yulin","yansu")
    voice YL_153
    Yulin "Heyu will sell off that part of the business as well, to make up for the losses caused by this earthquake."
    voice YL_154
    Yulin "However fiercely we may be at odds, the group is still one family. At a time like this, we can only pull through together."
    show yulin ce_weixiao onlayer role with dissolve
    $ set_avatar("yulin","ce_weixiao")
    voice YL_155
    Yulin "With that, the long-standing rift between her and me is over. Finally, completely over."
    $ hide_avatar_temporarily()
    "She said it in that light, casual tone, but for some reason, I heard something inside her begin to shatter."
    "Like a faint sound from a submarine twenty thousand meters below the surface of the sea."
    show yulin miyanxiao onlayer role with dissolve
    $ set_avatar("yulin","miyanxiao")
    voice YL_156
    Yulin "It's okay..."
    $ hide_avatar_temporarily()
    "As I was still trying to figure out how to comfort her, she reached out and took my hand."
    $ set_avatar("yulin","miyanxiao")
    voice YL_157
    Yulin "Don't worry about us. Everything will be all right."
    voice YL_158
    Yulin "Go to Katerinlan. Study, learn, work. You were born to be a free bird."
    voice YL_159
    Yulin "And we... we'll be here waiting for you to come back—Heybai?"
    hide chuhebai onlayer role with dissolve
    hide yulin onlayer role with dissolve
    scene fj 12 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Clack!"
    "I only felt a single cold drop land on my hand."
    $ set_avatar("yulin","huangzhang")
    voice YL_160
    Yulin "You... cried?"
    $ set_avatar("chuhebai","beishang")
    voice CHB_231
    Chuhebai "I... I'm just—in pain."
    $ set_avatar("yulin","huangzhang")
    voice YL_161
    Yulin "In pain? Where does it hurt? Or...?"
    $ set_avatar("chuhebai","beishang")
    voice CHB_232
    Chuhebai "I'm... I'm fine... I..."
    $ hide_avatar_temporarily()
    "I wanted to emphasize that I was fine, but I distinctly felt something."
    "Something surging, shattered, ruined, broken, utterly uncontained, a wave upon wave of it, pressed down upon me."
    "I had nowhere to escape, but—"
    $ set_avatar("yulin","huangzhang")
    voice YL_162
    Yulin "Shall I examine you?"
    $ set_avatar("chuhebai","beishang")
    voice CHB_233
    Chuhebai "No, I'm fine. It's you, it's—"
    $ hide_avatar_temporarily()
    "My thoughts were a jumble for a moment, but finally I found the words I wanted to say."
    $ set_avatar("chuhebai","beishang")
    voice CHB_234
    Chuhebai "It's you."
    $ set_avatar("yulin","jingya")
    voice YL_163
    Yulin "Me?"
    $ hide_avatar_temporarily()
    "Yulin was momentarily taken aback."
    $ set_avatar("chuhebai","beishang")
    voice CHB_235
    Chuhebai "All these years, how... how have you been getting through?"
    voice CHB_236
    Chuhebai "There was something supporting you, but just now, that thing... was gone."
    voice CHB_237
    Chuhebai "But the road ahead is still so long. What are you going to do?"
    scene CG02_04 onlayer background with dissolve
    $ hide_avatar_temporarily()
    voice YL_164
    Yulin "What am I supposed to do..."
    "Yulin murmured to herself and reached out, placing her hand on my chest—right where my heart was beating."
    "One beat, two beats, three beats. Its rhythm was so steady, so reassuring."
    voice YL_165
    Yulin "As long as it's still beating, that's enough."
    "Yulin simply looked at me, her eyes filled with bright nostalgia and sorrow."
    voice YL_166
    Yulin "As long as it's still beating, that's enough."
    "She repeated it over and over."
    scene bg qingtian onlayer background with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_117
    Diandengren "It will keep beating."
    $ hide_avatar_temporarily()
    "And before I knew it, the Lamplighter had appeared beside Yulin, resting against her shoulder—though she could neither feel nor hear him."

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene zc onlayer background with dissolve
    $ renpy.pause(13,hard  = True)
    scene black onlayer background
    pause 2.0

    scene fj 13 onlayer background with dissolve
    play music bgm_qingsong fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "Two days later, it was time for me to be discharged."
    "Before I left the hospital, Yulin placed a colorful box of candy-like tablets in my hand."
    "I had some recollection of this thing, but it was hazy—"
    $ set_avatar("chuhebai","jingya")
    voice CHB_238
    Chuhebai "What is this?"
    $ set_avatar("yulin","weixiao")
    voice YL_167
    Yulin "Oxalic acid tablets."
    $ hide_avatar_temporarily()
    "Oh!"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_239
    Chuhebai "I took these when I was in the hospital five years ago. Strawberry flavor!"
    $ set_avatar("yulin","ce_minzui")
    voice YL_168
    Yulin "After all, they were originally developed for you. Back then, you were only interested in strawberry-flavored things."
    $ hide_avatar_temporarily()
    "Thinking back now, my memories from that time are actually hazy."
    "I only felt like an empty machine, capable of nothing but input and output, reacting to simple things."
    "Until one day, I suddenly realized—Ah! So this is what it means to be me. Only then did I begin to have any consciousness."
    $ set_avatar("yulin","minzui")
    voice YL_169
    Yulin "Overseas, you have no access to any source of stimulation, so it's fine without this, but if you're coming back to the country, it's better to keep some on hand."
    voice YL_170
    Yulin "Just treat it as something like quick-acting heart medicine."
    $ hide_avatar_temporarily()
    "I'm sure you'll find a use for it!"
    "Yulin's eyes seemed to say as much."
    scene bg yidongzhihuizhongxin onlayer background with dissolve
    play music bgm_chuheyu fadein 1.0
    "After that, I got in Chu Heyu's car."
    "As expected, the car got stuck in traffic on the highway near the factory district. Black smoke could be seen billowing from the factory buildings through the windows."
    show chuhebai youyu at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_240
    Chuhebai "Is the damage severe?"
    show chuheyu ce_kuxiao at stand_right onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_172
    Chuheyu "Not too bad, but if this kind of mistake happens just three more times, the group won't be far from bankruptcy and liquidation."
    $ hide_avatar_temporarily()
    "Three—that number doesn't sound made up."
    show chuhebai jingya onlayer role with dissolve
    $ set_avatar("chuhebai","jingya")
    voice CHB_241
    Chuhebai "This is a natural disaster, but you're calling it a mistake?"
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_173
    Chuheyu "As the head of the Chu family, I have to account for every possible risk."
    voice CHY_174
    Chuheyu "What I need isn't something possible—it's a guarantee of success. Just like this car."
    show chuhebai yansu onlayer role with dissolve
    $ set_avatar("chuhebai","yansu")
    voice CHB_242
    Chuhebai "We can restart our cooperation with Katerin on [Red Sea Technology]."
    show chuheyu ce_weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_weixiao")
    voice CHY_175
    Chuheyu "We can. Katerin also said there's a lot about [Red Sea Technology] they could share with us."
    voice CHY_176
    Chuheyu "When it comes to industrial production equipment, Katerin is indeed the stronger side."
    voice CHY_177
    Chuheyu "Although we have the advantage in exploration equipment research, the protection of large-scale equipment still has to rely on Katerin."
    show chuheyu weixiao onlayer role with dissolve
    $ set_avatar("chuheyu","weixiao")
    voice CHY_178
    Chuheyu "But the problem is, what do we offer in return? We don't have that much cash flow anymore."
    $ set_avatar("chuhebai","yansu")
    voice CHB_243
    Chuhebai "So you sold off the [Red Sea Technology] business?"
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_179
    Chuheyu "So I sold the first project I ever led."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_244
    Chuhebai "But that was my parents'... lifeblood."
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_180
    Chuheyu "True, but it's also the capital we need to make a comeback. In that respect, I'm very grateful to you, Uncle and Auntie."
    $ hide_avatar_temporarily()
    "At that point, Chu Heyu paused for a moment."
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_181
    Chuheyu "Right now, this is the only thing I can do."
    $ hide_avatar_temporarily()
    "That does seem like the safest course of action."
    "Sell off the businesses that were already controversial, in exchange for new technology and cash flow."
    "Halt product development that has already reached a dead end, and redirect the saved resources into more mature businesses."
    "Finally, seek a partnership with one of our competitors, in exchange for having our market position recognized,"
    "This is reasonable—very reasonable. At least, from the standpoint of a major shareholder, I can't find any fault with it."
    "But—"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_245
    Chuhebai "Do you remember what you said to me in the car when I first came back?"
    show chuheyu jingya onlayer role with dissolve
    $ set_avatar("chuheyu","jingya")
    voice CHY_182
    Chuheyu "Came back?"
    $ hide_avatar_temporarily()
    "Chu Heyu blinked, surprised that I would ask such a question."
    show chuhebai sikao onlayer role with dissolve
    $ set_avatar("chuhebai","sikao")
    voice CHB_246
    Chuhebai "You said, \"This place doesn't need me.\""
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_183
    Chuheyu "Yes... I did say that."
    $ hide_avatar_temporarily()
    "A flash of regret crossed Chu Heyu's face."
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_184
    Chuheyu "I... I'm sorry. I just missed you too much."
    $ hide_avatar_temporarily()
    "Did you miss who I used to be, or who I am now?"
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_247
    Chuhebai "I understand. And I realize now that I shouldn't have come back."
    voice CHB_248
    Chuhebai "But people don't live on falsehoods, do they?"
    voice CHB_249
    Chuhebai "Or perhaps... back then, why did you walk into my flower shop and give me a sprig of rosemary?"
    voice CHB_250
    Chuhebai "Why?"
    show chuheyu kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","kuxiao")
    voice CHY_185
    Chuheyu "Why...?"
    $ hide_avatar_temporarily()
    "Chu Heyu muttered to himself for a while, then shook his head."
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_186
    Chuheyu "I didn't really do anything. I just did what I thought I should."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_251
    Chuhebai "But you want to say... I'm sorry... to me and Yu Lin."
    show chuheyu beishang onlayer role with dissolve
    $ set_avatar("chuheyu","beishang")
    voice CHY_187
    Chuheyu "That's because only I can—"
    $ hide_avatar_temporarily()
    "Chu Heyu's pitch suddenly rose, but she seemed to realize it at once and lowered her voice again."
    show chuheyu ce_kuxiao onlayer role with dissolve
    $ set_avatar("chuheyu","ce_kuxiao")
    voice CHY_188
    Chuheyu "—It was a decision I had to make."
    $ hide_avatar_temporarily()
    "With that, she turned her face back toward the window, keeping her expression from me."
    show chuheyu ce_yansu onlayer role with dissolve
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_189
    Chuheyu "I know it would eventually affect you, affect all of you, but... it was a decision I had to make."
    show chuhebai youyu onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_252
    Chuhebai "……"
    voice CHB_253
    Chuhebai "...I'm sorry."
    $ set_avatar("chuheyu","ce_yansu")
    voice CHY_190
    Chuheyu "You didn't do anything wrong."
    $ hide_avatar_temporarily()
    "If anything, I didn't do anything at all."
    $ set_avatar("chuhebai","youyu")
    voice CHB_254
    Chuhebai "But I feel like you're really sad."
    $ hide_avatar_temporarily()
    "I thought it over for a long time, but in the end, I said it on instinct."
    $ set_avatar("chuhebai","youyu")
    voice CHB_255
    Chuhebai "...Can I hug you?"
    $ hide_avatar_temporarily()
    "Hearing that, I could see Chu Heyu's shoulders tremble slightly."
    $ hide_avatar_temporarily()
    "……"
    show chuheyu yansu onlayer role with dissolve
    $ set_avatar("chuheyu","yansu")
    voice CHY_191
    Chuheyu "There's a meeting in the business department this afternoon. It's not that important, but would you like to go listen in?"
    $ hide_avatar_temporarily()
    "Then, she brought up a topic entirely unrelated to what we'd been discussing."
    $ set_avatar("chuheyu","yansu")
    voice CHY_192
    Chuheyu "If you're interested."

    hide chuhebai onlayer role with dissolve
    hide chuheyu onlayer role with dissolve
    $ hide_avatar_temporarily()
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg huiyishi onlayer background with dissolve
    play music bgm_anjing fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    Shangwurenyuan "Judging by the current financial statements, our company isn't at the point of rock bottom."
    "The mood at the company was more one of sorrow than tension."
    Shangwurenyuan "【Red Sea Technologies】 is a quality asset. Although there are some uncertainties, selling it off like this would definitely affect the year-end reports."
    Shangwurenyuan "Could we sell off other assets instead?"
    Shangwurenyuan "Our audit department went over everything again. Compared with our assets in New Rome and elsewhere, 【Red Sea Technologies】 really is the best option."
    $ set_avatar("chuheyu","yansu")
    voice CHY_193
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "Chuheyu didn't speak. She simply sat there, watching the meeting unfold."
    Shangwurenyuan "Most of 【Red Sea Technologies】's assets are testing sites and related research facilities, which don't generate much profit on their own."
    Shangwurenyuan "Once Katrilan comes on board as a shareholder, it will actually provide us with better technical support. Not a bad thing."
    "While the others took notes and shuffled through documents, Chuheyu just kept turning the lighter on her cigarette case, over and over."
    Shangwurenyuan "As for selling battlefield medical supplies, since that isn't Katrilan's area of expertise, we should still be the ones handling it."
    Shangwurenyuan "By that reckoning, our profits wouldn't even take much of a hit."
    Shangwurenyuan "But 【Red Sea Technologies】 is also one of our future directions. The reason it isn't very profitable is that its R&D is only halfway through."
    Shangwurenyuan "As earthquake frequency continues to rise, this will be very valuable technology—we need to look to the future."
    "One turn. Then another."
    Shangwurenyuan "I spoke with someone over at the R&D center, and there might be an interesting proposal."
    Shangwurenyuan "If we're going to halt the development of Jingwei Pharmaceuticals, why not include Jingwei Pharmaceuticals in the deal as well—"
    stop music
    "The sound of the lighter flipping stopped, and the man beside him tugged his sleeve urgently."
    "He glanced at the person beside him, then snapped out of his daze and quickly rose, turning toward Chuheyu."
    Shangwurenyuan "—Sorry."
    "He bowed deeply."
    $ set_avatar("chuheyu","yansu")
    voice CHY_194
    Chuheyu "……"
    $ hide_avatar_temporarily()
    "Chuheyu glanced at him, and only then did the sound of the lighter flipping resume."
    "Over and over."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene fj 14 onlayer background with dissolve
    play music bgm_youyu fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "That night, in the spare room Chuheyu had arranged for me, I dialed Yu Lin."
    $ set_avatar("yulin","yansu")
    voice YL_171
    Yulin "Let me confirm—you want to know what the 【Jingwei Project】 is?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_256
    Chuhebai "Yes."
    $ set_avatar("yulin","ce_yansu")
    voice YL_172
    Yulin "Are you sure you want to ask me?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_257
    Chuhebai "Yes."
    $ hide_avatar_temporarily()
    "Silence was the only answer, and I quietly pulled a pill out of the drawer."
    "Oxalic acid tablets. Every time I look at them, a taste of strawberries inexplicably rises in my mouth."
    "For humans, tastes are probably easier to remember than events, aren't they?"
    $ set_avatar("yulin","ce_tanqi")
    voice YL_173
    Yulin "……A stasis drug."
    $ hide_avatar_temporarily()
    "While I was still lost in my thoughts, Yu Lin spoke, her voice almost inaudible."
    $ set_avatar("chuhebai","jingya")
    voice CHB_258
    Chuhebai "What?"
    $ set_avatar("yulin","tanqi")
    voice YL_174
    Yulin "That's a type of stasis drug."
    $ hide_avatar_temporarily()
    "Yu Lin's voice finally became clear."
    $ set_avatar("yulin","minzui")
    voice YL_175
    Yulin "By injecting it into the heart, it puts all the body's organs into a state of pseudo-death, keeping bodily activity at the lowest possible level."
    voice YL_176
    Yulin "In plain terms, it's the 【hibernation】 often mentioned in science fiction."
    $ set_avatar("yulin","yansu")
    voice YL_177
    Yulin "When treating severe trauma, this invention can buy time for resuscitation."
    $ hide_avatar_temporarily()
    "“Let her sleep a little longer. She just wants to hear your heartbeat.”"
    "Is it related to my heart?"
    $ set_avatar("chuhebai","sikao")
    voice CHB_259
    Chuhebai "Then..."
    $ hide_avatar_temporarily()
    "I rolled a few small pills around in my hand for a while, then asked the most crucial question."
    $ set_avatar("chuhebai","yansu")
    voice CHB_260
    Chuhebai "So, why exactly did this project stall?"
    voice CHB_261
    Chuhebai "I'm not asking about money. I'm asking about that thing you mentioned."
    $ hide_avatar_temporarily()
    "At some point, the Lamplighter appeared as well, sitting on the table in the corner."
    "She didn't say a word, but her eyes seemed to say everything."
    "—Are you sure you want to do this?"
    "My hand tightened, and I said the word."
    $ set_avatar("chuhebai","yansu")
    voice CHB_262
    Chuhebai "About 【Case Zero】."
    $ set_avatar("yulin","minzui")
    voice YL_178
    Yulin "Mm..."
    $ hide_avatar_temporarily()
    "On the other end of the line came the sound of a pen being set down, followed by the creak of a chair."
    "Only then did I remember that the chair in front of the desk in the ward where I'd stayed was a bit unsteady, always creaking when you sat down."
    $ set_avatar("yulin","yansu")
    voice YL_179
    Yulin "Is the medicine at hand?"
    $ set_avatar("chuhebai","yansu")
    voice CHB_263
    Chuhebai "It's right in my hand."
    $ set_avatar("yulin","tanqi")
    voice YL_180
    Yulin "Then—do you still remember the hospital back home?"
    stop music
    play music "audio/effect/ErMing.mp3"
    $ hide_avatar_temporarily()
    "Buzz!!"
    "After hearing the words 'back home,' a faint ringing began in my ears."
    "Was it an illusion? I turned my gaze to the Lamplighter beside me—"
    scene fj 15 onlayer background with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_118
    Diandengren "It's not an illusion."
    $ hide_avatar_temporarily()
    "Like an old television with a poor signal, the Lamplighter warped and broke apart before my eyes."
    $ set_avatar("yulin","huangzhang")
    voice YL_181
    Yulin "Hebai? Can you still hear me? Hebai??"
    scene fj 16 onlayer background with dissolve
    $ hide_avatar_temporarily()
    "Finally twisting into a wash of blood-red, a transparent, red, murky liquid streamed down her face."
    $ set_avatar("yulin","huangzhang")
    voice YL_182
    Yulin "Take the medicine!! I'm sending an ambulance right now!!!"
    $ set_avatar("yuxin","weixiao")
    voice DDR_119
    Diandengren "So—"
    scene bg black onlayer background
    play sound "audio/effect/DaYu.mp3" loop
    $ hide_avatar_temporarily()
    "While I was still at a loss, the Lamplighter jumped down from the table and walked toward me, accompanied by the rustle of rain hitting the ground..."
    $ set_avatar("yuxin","nanguo")
    voice DDR_120
    Diandengren "—It wasn't an illusion."
    $ set_avatar("yulin","huangzhang")
    voice YL_183
    Yulin "Now, take your medicine!"
    stop music
    $ hide_avatar_temporarily()
    "The phone rang once before the call was cut off."
    "After that, I found myself fully immersed in that rain-soaked night, thick with the mingled scents of earth and rust."
    "She walked toward me through the pouring rain, then crouched down before me as if to show me something."
    "Only then did it dawn on me—Wait, is she missing a piece somewhere?"
    "Which piece, though? For some reason, no matter how hard I tried, I couldn't understand something so simple."
    "No matter how I try..."
    $ set_avatar("yuxin","weixiao")
    voice DDR_121
    Diandengren "Don't overthink it."
    $ hide_avatar_temporarily()
    "The Lamplighter vigorously rubbed the top of my head."
    $ set_avatar("yuxin","weixiao")
    voice DDR_122
    Diandengren "It's not your fault."
    voice DDR_123
    Diandengren "Follow the doctor's orders and take your medicine properly."
    $ hide_avatar_temporarily()
    "Then, the world took on the flavor of strawberries."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg xinlikaidaoshi onlayer background with dissolve
    play music bgm_yisheng fadein 1.0

    window show
    $ quick_menu = True

    show yisheng yisheng at stand_left onlayer role with dissolve
    $ set_avatar("yisheng","yisheng")
    voice Doc_059
    Yisheng "Have you thought about the consequences of doing that?!!!"
    $ hide_avatar_temporarily()
    "When I caught that nostalgic scent of incense again, I seemed to hear people arguing."
    $ set_avatar("yisheng","yisheng")
    voice Doc_060
    Yisheng "If something terrible happened to her, what— what would you do?"
    show yuxin ce_nanguo at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_124
    Diandengren "Even if it did... that would still be her own choice."
    $ set_avatar("yisheng","yisheng")
    voice Doc_061
    Yisheng "How many times have I told you? You—"
    $ set_avatar("yuxin","ce_nanguo")
    voice DDR_125
    Diandengren "Deep down, you know I never actually did anything, right? But even doing nothing, it still ended up like this!"
    voice DDR_126
    Diandengren "Have you really never considered that covering things up solves nothing—that the only way to find a cure is to face these things head-on?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_062
    Yisheng "But this... isn't the best way."
    show yuxin nanguo onlayer role with dissolve
    $ set_avatar("yuxin","nanguo")
    voice DDR_127
    Diandengren "Or perhaps I'd like to know where the best way is too, okay?"
    show chuhebai youyu at stand_right onlayer role with dissolve
    $ set_avatar("chuhebai","youyu")
    voice CHB_264_old
    Chuhebai "Doctor..."
    show yuxin huangzhang onlayer role with dissolve
    $ hide_avatar_temporarily()
    voice DR_008
    Liangren "Don't!/Just stay lying there."
    voice DR_009
    Liangren "It's already a miracle you're okay at all./If you really get up, there's no guarantee you'll still remember us next time."
    "Trembling, I tried to sit up, but the doctor and the Lamplighter both moved to stop me."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_265
    Chuhebai "...Is it really that serious?"
    $ hide_avatar_temporarily()
    "Looking a little resigned, the doctor tapped her pen against the notebook in her hand."
    $ hide_avatar_temporarily()
    "To me, she seemed to have thought a great deal, to have so much she wanted to ask—but after a long while, she set her pen down anyway."
    $ set_avatar("yisheng","yisheng")
    voice Doc_065
    Yisheng "...So this is your choice?"
    $ hide_avatar_temporarily()
    "With that, the doctor gave me no time to answer, shaking her head instead."
    $ set_avatar("yisheng","yisheng")
    voice Doc_066
    Yisheng "No. Rather than making a choice, you might not even know what you've chosen, or what the consequences will be."
    voice Doc_067
    Yisheng "But sometimes, life is just like that. We're all forced to make decisions before we understand anything—right up until it's too late."
    voice Doc_068
    Yisheng "And the only thing I can say to you is... I hope you don't regret it."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_266
    Chuhebai "Then... what if I asked you for your advice?"
    $ set_avatar("yisheng","yisheng")
    voice Doc_069
    Yisheng "Then it's this: listen to Yulin and Heyu, and go to Katrilan—the sooner, the better."
    $ set_avatar("yisheng","yisheng")
    voice Doc_070
    Yisheng "But—I also know full well you won't listen to me. Am I right?"
    hide yuxin onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    hide yisheng onlayer role with dissolve
    $ hide_avatar_temporarily()
    #OP
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0

    scene bg bingfang_dengguang onlayer background with dissolve


    $ quick_menu = True
    window show
    show wujie beishang at stand_right onlayer role with dissolve
    $ set_avatar("wujie","beishang")
    voice WJ_060
    Wujie "Second Young Miss, you're awake?"
    $ hide_avatar_temporarily()
    "When I woke up, the room was crammed with instruments, but Sister Wu was the only one there."
    $ set_avatar("wujie","beishang")
    voice WJ_061
    Wujie "Um—"
    $ hide_avatar_temporarily()
    "I could plainly see Sister Wu swallow."
    $ set_avatar("wujie","beishang")
    voice WJ_062
    Wujie "You remember who I am, don't you, Second Young Miss?"
    show chuhebai weixiao at stand_left onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_267
    Chuhebai "I do, Sister Wu."
    $ hide_avatar_temporarily()
    "I said as I sat up on the bed."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_268
    Chuhebai "Are Dr. Yu, Chu Heyu, and the others here too?"
    show wujie jingya onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Sister Wu froze for a moment, then her eyes lit up."
    show wujie weixiao onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_063_old
    Wujie "Wait one moment—I'll go call them over!"
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    "Once Sister Wu had shut the door, I looked toward the windowsill."
    "The moonlight was still that of a foreign land, yet the wanderer in a strange country wanted to follow its glow to find her way home."
    "But where was home?"
    play music bgm_yuxin fadein 1.0
    $ set_avatar("chuhebai","youyu")
    voice CHB_269
    Chuhebai "...Lamplighter."
    show yuxin ce_weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_weixiao")
    voice DDR_130
    Diandengren "I'm here."
    $ hide_avatar_temporarily()
    "In a place even closer than I imagined."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_270
    Chuhebai "...You're not some wronged spirit conjured by the sins of my past self, are you?"
    show yuxin ce_huaixiao onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_131
    Diandengren "Whoever I wronged would never be you, Hebai. Please rest assured."
    $ set_avatar("chuhebai","tanqi")
    voice CHB_271
    Chuhebai "That doesn't sound reassuring at all..."
    $ hide_avatar_temporarily()
    "I must have forgotten something very important—or rather, I forgot everything."
    "It's precisely this feeling of being unable to remember anything while something inside my body aches faintly that bothers me most."
    show yuxin sikao onlayer role with dissolve
    $ set_avatar("yuxin","sikao")
    voice DDR_132
    Diandengren "Actually, I may well be the root of this problem."
    voice DDR_133
    Diandengren "After all, I'm the only thing in your life that could be called a burden."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_272
    Chuhebai "And if one day I forget about you, what will you do?"
    show yuxin nanguo onlayer role with dissolve
    $ hide_avatar_temporarily()
    "At these words, the Lamplighter fell silent for a while."
    $ set_avatar("yuxin","nanguo")
    voice DDR_134
    Diandengren "If anything, I rather hope you do forget me."
    voice DDR_135
    Diandengren "Alas, after all these years, you've always chosen to forget everything else rather than me."
    $ set_avatar("chuhebai","youyu")
    voice CHB_273
    Chuhebai "Is that so?"
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_136
    Diandengren "After all, you can still see me even now, right?"
    hide yuxin onlayer role with dissolve
    play sound "audio/effect/kaimensheng.mp3"
    $ hide_avatar_temporarily()
    "Click!"
    play music bgm_qingsong fadein 1.0
    "While I was still lost in thought over that sentence, the door opened."
    show yulin huangzhang at stand_left onlayer role with dissolve
    show chuheyu jingya at stand_right onlayer role with dissolve
    voice DR_005
    Liangren "Are you okay?/Why would you do something so stupid?!"
    "The two exchanged a glance, then quickly looked away."
    "There was a bruise on Yu Lin's cheek, and she was none of her usual composed, self-assured self."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_137
    Diandengren "Looks like the two of them had a fight."
    $ hide_avatar_temporarily()
    "Yes, I can picture them arguing about me in the hallway, only for Sister Wu to coax them into the meeting room."
    show chuhebai weixiao at stand_middle onlayer role with dissolve
    $ set_avatar("chuhebai","")
    voice CHB_274
    Chuhebai "Don't panic, I'm all right. I still remember you—I remember every single one of you."
    $ hide_avatar_temporarily()
    voice DR_006
    Liangren "Then the checkup—"
    $ set_avatar("chuhebai","weixiao")
    voice CHB_275
    Chuhebai "We'll settle that later. I want to announce... no, I want to make an announcement in my capacity as a shareholder of the company."
    $ hide_avatar_temporarily()
    "Seeing that the two of them seemed to have something else to say, I shifted to more formal wording."
    $ set_avatar("chuheyu","jingya")
    voice CHY_197
    Chuheyu "One thing?"
    $ hide_avatar_temporarily()
    "Chu Heyu was still staring blankly, while Sister Wu had already taken out her notebook."
    show chuhebai miyanxiao onlayer role with dissolve
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_276
    Chuhebai "In the next vote, I will choose to support the continuation of the 【Jingwei Project】."
    show yulin jingya onlayer role with dissolve
    $ set_avatar("yulin","jingya")
    voice YL_186
    Yulin "Wh... what?"
    $ set_avatar("chuhebai","miyanxiao")
    voice CHB_277
    Chuhebai "I said, at the next shareholders' meeting, I will choose to support the 【Jingwei Project】."
    show yulin minzui onlayer role with dissolve
    show chuheyu ce_yansu onlayer role with dissolve
    $ hide_avatar_temporarily()
    "Chu Heyu's face was twitching, Yu Lin clenched her hands tight, and Sister Wu quietly closed her notebook once more."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_138
    Diandengren "You just decide to go after whatever you want. You really do have the attitude of a spoiled heiress."
    $ hide_avatar_temporarily()
    "The Lamplighter spoke in a tone I had never heard before, saying words that made me nostalgic for reasons I couldn't explain."
    $ set_avatar("yuxin","weixiao")
    voice DDR_139
    Diandengren "But I do rather like that about you."
    $ hide_avatar_temporarily()
    "Will they start arguing?—At least, I'm prepared for them to argue right in front of me."
    $ set_avatar("yuxin","weixiao")
    voice DDR_140
    Diandengren "No."
    $ hide_avatar_temporarily()
    "But the Lamplighter answered my question directly."
    $ set_avatar("yuxin","weixiao")
    voice DDR_141
    Diandengren "If it weren't such a serious matter, they'd definitely have argued—but this time, they won't."
    $ hide_avatar_temporarily()
    "Chu Heyu gestured to Yu Lin. After the two of them exchanged a few whispered words in front of me, Chu Heyu left the room first."
    "Before leaving, she glanced at me, as if she wanted to say something, but ultimately said nothing."
    hide chuheyu onlayer role with dissolve
    show yulin yansu onlayer role with dissolve
    $ set_avatar("yulin","yansu")
    voice YL_187
    Yulin "For the week leading up to the shareholders' meeting, to avoid any further health problems for Hebai, let's just let her continue recuperating here."
    $ hide_avatar_temporarily()
    "After saying that, Yu Lin also prepared to leave, but before she did, our eyes met."
    show yulin weixiao onlayer role with dissolve
    $ set_avatar("yulin","weixiao")
    voice YL_188
    Yulin "It'll be fine."
    $ hide_avatar_temporarily()
    "She smiled."
    $ set_avatar("yulin","weixiao")
    voice YL_189
    Yulin "Just wait a little longer."
    hide yulin onlayer role with dissolve
    play sound "audio/effect/guanmen.mp3"
    $ hide_avatar_temporarily()
    "Click."
    "As she spoke, she left the room with Sister Wu."
    show chuhebai nanbeng onlayer role with dissolve
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_278
    Chuhebai "...Did I seem that lonely?"
    hide chuhebai onlayer role with dissolve
    show yuxin ce_huaixiao at stand_middle onlayer role with dissolve
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_142
    Diandengren "Haven't you always been the one most afraid of being lonely?"
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_279
    Chuhebai "What about the others? What about Yu Lin?"
    $ hide_avatar_temporarily()
    "She's obviously dying of loneliness."
    $ set_avatar("yuxin","ce_huaixiao")
    voice DDR_143
    Diandengren "Feeling lonely and being afraid of loneliness aren't necessarily the same thing."
    $ set_avatar("chuhebai","nanbeng")
    voice CHB_280
    Chuhebai "Just say it plainly."
    show yuxin weixiao onlayer role with dissolve
    $ set_avatar("yuxin","weixiao")
    voice DDR_144
    Diandengren "She was thinking of you."
    $ set_avatar("chuhebai","youyu")
    voice CHB_281
    Chuhebai "……"
    $ hide_avatar_temporarily()
    "But the person she was thinking of definitely wasn't me."
    "After all, I only just met her."
    hide yuxin onlayer role with dissolve
    window hide
    $ quick_menu = False
    stop music
    stop sound
    scene bg black onlayer background
    pause 3.0

    scene bg bingfang_baitian onlayer background with dissolve
    play music bgm_youxian fadein 1.0

    window show
    $ quick_menu = True
    $ hide_avatar_temporarily()
    "This is only the second time I've been hospitalized since I came back to the country a month ago, yet somehow, being in the hospital is what puts my mind at ease."
    "As if I were meant to live in a place like this."
    "Unlike Yu Lin and Chu Heyu's revolving-door appearances before, I enjoyed absolute peace and quiet for that entire week."
    "As if nothing had happened at all, I read, ate, and occasionally watched the news."
    $ set_avatar("chuhebai","weixiao")
    voice CHB_282
    Chuhebai "Nothing happened today either?"
    $ hide_avatar_temporarily()
    "When Sister Wu came in with lunch, I asked her just that, and her attitude was, as ever, unchanged."
    $ set_avatar("wujie","yansu")
    voice WJ_063
    Wujie "If there's anything you need to take care of, I can arrange a car for you. Just let me know your schedule."
    $ hide_avatar_temporarily()
    "But where could I possibly go?"
    "So such exchanges usually ended without resolution—though we both knew what the other was waiting for."
    "It wasn't until the fourth day that a formal invitation arrived along with that day's lunch."
    show chuhebai jingya at stand_left onlayer role with dissolve
    "Opening ceremony for the Chu family's Feiniaopo Aquarium?"
    $ hide_avatar_temporarily()
    "On the inside cover was a brief introduction to the building, explaining that it had been modeled after the Feiniaopo Aquarium on Egret Island, which had collapsed in the earthquake."
    "The architectural style, the equipment inside, and the varieties of fish were all exactly as they had been back then."
    show wujie weixiao at stand_right onlayer role with dissolve
    $ set_avatar("wujie","weixiao")
    voice WJ_064
    Wujie "The two of them asked me to tell you that, if the Second Miss is free, they hope you can attend."
    show chuhebai weixiao onlayer role with dissolve
    $ set_avatar("chuhebai","weixiao")
    voice CHB_283
    Chuhebai "How many people will be going, then?"
    $ set_avatar("wujie","weixiao")
    voice WJ_065
    Wujie "Just you, the President, Director Yu, and me."
    $ set_avatar("yuxin","huaixiao")
    voice DDR_145
    Diandengren "It's basically a get-together of old acquaintances."
    $ hide_avatar_temporarily()
    "Yeah."
    "I ran my fingers over the invitation in my hand."
    "It was the cheapest inkjet print—you could even feel a coarse, grainy texture under your fingertips."
    "But—"
    hide wujie onlayer role with dissolve
    hide chuhebai onlayer role with dissolve
    scene bg bingfang_huiyi onlayer background with dissolve
    show sd_04 at sd onlayer role with dissolve
    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_001
    XiaoChuheyu "Look! What is this?!"
    $ set_avatar("yulin","you_jingya")
    voice YL_kid_001
    XiaoYulin "An aquarium flyer?! No way—last time you took Heyu to the arcade, you had to write a twenty-thousand-word self-criticism, and now you're doing this again?"
    $ set_avatar("yulin","you_yansu")
    voice YL_kid_002
    XiaoYulin "We're out in the suburbs; a round trip to the city takes four hours, and the hospital does rounds every six hours. There's just no way to make it in time!"
    $ set_avatar("chuheyu","you_ce_weixiao")
    voice CHY_KID_002
    XiaoChuheyu "So look at the address! The address!"
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_003
    XiaoYulin "In... Feiniaopo?"
    $ set_avatar("chuheyu","you_ce_weixiao")
    voice CHY_KID_003
    XiaoChuheyu "This aquarium is right near our hospital—it's only half an hour each way!"
    $ set_avatar("chuheyu","you_weixiao")
    voice CHY_KID_004
    XiaoChuheyu "It's not like the head nurse does rounds every single time. Just time it right and it'll be fine!"
    $ set_avatar("yulin","you_minzui")
    voice YL_kid_004
    XiaoYulin "But hospital regulations—"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_005
    XiaoChuheyu "He Bai's stuck in the hospital every day and must be bored to death, right?"
    $ set_avatar("chuhebai","you_weixiao")
    voice CHB_kid_001
    XiaoChuhebai "I do want to get out, but if Yulin still feels it's too much trouble—"
    $ set_avatar("chuheyu","you_huaixiao")
    voice CHY_KID_006
    XiaoChuheyu "So, Yulin, go for it!"
    hide sd_04 onlayer role with dissolve
    scene bg bingfang_baitian onlayer background with dissolve
    $ hide_avatar_temporarily()
    "For some reason, when I pick it up, all I can feel is nostalgia."

    window hide
    $ quick_menu = False
    stop music
    stop sound
    pause 2.0
    scene bg black onlayer background

    pause 3.0
    jump shoushu
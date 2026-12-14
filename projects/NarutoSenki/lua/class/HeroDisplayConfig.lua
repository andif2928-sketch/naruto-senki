--[[--
    Centralized character display metadata (Kanji title + Romanized full name)
    for Character Preview labels across the entire roster and future characters.
]]

HeroDisplayConfig = HeroDisplayConfig or {}

-- Form / alias mapping -> canonical base character key
HeroDisplayConfig.BaseAlias = {
    SageNaruto       = 'Naruto',
    RikudoNaruto     = 'Naruto',
    NarutoRikudo     = 'Naruto',
    NarutoHarem      = 'Naruto',
    NarutoClone      = 'Naruto',
    SageNarutoClone  = 'Naruto',
    RikudoNarutoClone = 'Naruto',
    SageJiraiya      = 'Jiraiya',
    JiraiyaSage      = 'Jiraiya',
    SasukeImmortal   = 'ImmortalSasuke',
    SasukeRinnegan   = 'ImmortalSasuke',
    FinalNaruto      = 'NarutoKuramaLink',
    NarutoRikudou    = 'NarutoKuramaLink',
    RockLee          = 'Lee',
    RockLeeBruceLee  = 'LeeBruceLee',
    MadaraUchiha     = 'MadaraEMS',
    MadaraSixPaths   = 'MadaraEMS',
    ETMadara         = 'MadaraEMS',
    HokageMinato     = 'MinatoHokage',
    MinatoEdoKcm     = 'MinatoHokage',
    SageHashirama    = 'Hashirama',
    ObitoZetsu       = 'ObitoRikudou',
    ObitoUnmask      = 'ObitoWar',
    DanzoAwakened    = 'Danzo',
    Anko3            = 'Anko',
    Jugo2            = 'Jugo',
    Kimimaro2        = 'Kimimaro',
    NarutoBaryon     = 'NarutoHokage',
    MenmaUnmasked    = 'Menma',
    MomoshikiImmortal = 'Momoshiki',
    Borushiki        = 'Boruto',
    BorutoTBV        = 'Boruto',
    PainBreakArmor   = 'Pain',
    Dummy1           = 'Dummy',
    Dummy2           = 'Dummy',
}

-- All kanji entries verified against bundled Fonts/fztc.ttf Unicode cmap
HeroDisplayConfig.Entries = {
    -- Page 1: Konoha
    NarutoKuramaLink = { kanji = '九尾鸣人',   name = 'UZUMAKI NARUTO' },
    NarutoSage     = { kanji = '九尾鸣人',   name = 'UZUMAKI NARUTO' },
    NarutoKCM      = { kanji = '九尾鸣人',   name = 'UZUMAKI NARUTO' },
    Naruto         = { kanji = '漩涡鸣人',   name = 'UZUMAKI NARUTO' },
    Sakura         = { kanji = '春野樱',     name = 'HARUNO SAKURA' },
    Sai            = { kanji = '佐井',       name = 'SAI' },
    Kakashi        = { kanji = '旗木卡卡西', name = 'HATAKE KAKASHI' },
    Lee            = { kanji = '李洛克',     name = 'ROCK LEE' },
    LeeBruceLee    = { kanji = '李洛克',     name = 'BRUCE LEE' },
    Neji           = { kanji = '日向宁次',   name = 'HYUGA NEJI' },
    Tenten         = { kanji = '天天',       name = 'TENTEN' },
    Guy            = { kanji = '迈特凯',     name = 'MAITO GAI' },
    Shikamaru      = { kanji = '奈良鹿丸',   name = 'NARA SHIKAMARU' },
    Ino            = { kanji = '山中井野',   name = 'YAMANAKA INO' },
    Choji          = { kanji = '秋道丁次',   name = 'AKIMICHI CHOJI' },
    Asuma          = { kanji = '猿飞阿斯玛', name = 'SARUTOBI ASUMA' },
    Kiba           = { kanji = '犬冢牙',     name = 'INUZUKA KIBA' },
    Hinata         = { kanji = '日向雏田',   name = 'HYUGA HINATA' },
    HinataWar      = { kanji = '日向雏田',   name = 'HYUGA HINATA' },
    Shino          = { kanji = '油女志乃',   name = 'ABURAME SHINO' },
    Kurenai        = { kanji = '夕日红',     name = 'YUHI KURENAI' },
    Hashirama      = { kanji = '千手柱间',   name = 'SENJU HASHIRAMA' },
    Tobirama       = { kanji = '千手扉间',   name = 'SENJU TOBIRAMA' },
    Hiruzen        = { kanji = '猿飞日斩',   name = 'SARUTOBI HIRUZEN' },
    MinatoHokage   = { kanji = '波风水门',   name = 'NAMIKAZE MINATO' },
    Jiraiya        = { kanji = '自来也',     name = 'JIRAIYA' },
    Tsunade        = { kanji = '纲手',       name = 'TSUNADE' },
    Orochimaru     = { kanji = '大蛇丸',     name = 'OROCHIMARU' },
    Kabuto         = { kanji = '药师兜',     name = 'YAKUSHI KABUTO' },

    -- Page 2: Sand, Taka, Akatsuki & Kage
    Gaara          = { kanji = '我爱罗',     name = 'GAARA' },
    Kankuro        = { kanji = '勘九郎',     name = 'KANKURO' },
    Temari         = { kanji = '手鞠',       name = 'TEMARI' },
    Chiyo          = { kanji = '千代婆婆',   name = 'CHIYO' },
    ImmortalSasuke = { kanji = '宇智波佐助', name = 'UCHIHA SASUKE' },
    Sasuke         = { kanji = '宇智波佐助', name = 'UCHIHA SASUKE' },
    Suigetsu       = { kanji = '鬼灯水月',   name = 'HOZUKI SUIGETSU' },
    Karin          = { kanji = '香磷',       name = 'KARIN' },
    Jugo           = { kanji = '重吾',       name = 'JUGO' },
    Itachi         = { kanji = '宇智波鼬',   name = 'UCHIHA ITACHI' },
    Kisame         = { kanji = '干柿鬼鮫',   name = 'KISAME' },
    Deidara        = { kanji = '迪达拉',     name = 'DEIDARA' },
    Sasori         = { kanji = '蝎',         name = 'SASORI' },
    Kakuzu         = { kanji = '角都',       name = 'KAKUZU' },
    Hidan          = { kanji = '飞段',       name = 'HIDAN' },
    Konan          = { kanji = '小南',       name = 'KONAN' },
    Pain           = { kanji = '佩恩 天道',   name = 'PAIN TENDO' },
    Nagato         = { kanji = '长门',       name = 'NAGATO EDO TENSEI' },
    NagatoKid      = { kanji = '长门 (少年)', name = 'NAGATO KID' },
    -- V8 sprite pack batch
    Fugaku         = { kanji = '宇智波富岳', name = 'UCHIHA FUGAKU' },
    Gengetsu       = { kanji = '鬼灯幻月',   name = 'HOZUKI GENGETSU' },
    KinkakuGinkaku = { kanji = '金角银角',   name = 'KINKAKU & GINKAKU' },
    KashinKoji     = { kanji = '果心居士',   name = 'KASHIN KOJI' },
    ObitoRikudou   = { kanji = '宇智波带土', name = 'UCHIHA OBITO' },
    ObitoZetsu     = { kanji = '宇智波带土', name = 'UCHIHA OBITO' },
    Tobi           = { kanji = '阿飞',       name = 'TOBI' },
    Kimimaro       = { kanji = '君麻吕',     name = 'KIMIMARO' },
    Fuu            = { kanji = '风',         name = 'FUU' },
    Anko           = { kanji = '御手洗红豆', name = 'MITARASHI ANKO' },
    Ay             = { kanji = '四代目雷影', name = 'RAIKAGE A' },
    Mei            = { kanji = '照美冥',     name = 'TERUMI MEI' },
    Onoki          = { kanji = '大野木',     name = 'ONOKI' },

    -- Page 3: Edo, Otsutsuki & Sound Four
    MadaraEMS      = { kanji = '宇智波斑',   name = 'UCHIHA MADARA' },
    MadaraUchiha   = { kanji = '宇智波斑',   name = 'UCHIHA MADARA' },
    YugitoEdo      = { kanji = '二位由木人', name = 'NII YUGITO' },
    Yagura         = { kanji = '枸橘矢仓',   name = 'KARATACHI YAGURA' },
    HanJinchuriki  = { kanji = '汉',         name = 'HAN' },
    RoshiEdo       = { kanji = '老紫',       name = 'ROSHI' },
    Toneri         = { kanji = '大筒木舍人', name = 'OTSUTSUKI TONERI' },
    Utakata        = { kanji = '泡沫',       name = 'UTAKATA' },
    Mifune         = { kanji = '三船',       name = 'MIFUNE' },
    Izuna          = { kanji = '宇智波泉奈', name = 'UCHIHA IZUNA' },
    Ashura         = { kanji = '大筒木阿修罗', name = 'OTSUTSUKI ASHURA' },
    Hagoromo       = { kanji = '大筒木羽衣', name = 'OTSUTSUKI HAGOROMO' },
    Kaguya         = { kanji = '大筒木辉夜', name = 'OTSUTSUKI KAGUYA' },
    Isshiki        = { kanji = '大筒木一式', name = 'OTSUTSUKI ISSHIKI' },
    Juzo           = { kanji = '枇杷十藏',   name = 'BIWA JUZO' },
    Shisui         = { kanji = '宇智波止水', name = 'UCHIHA SHISUI' },
    Zabuza         = { kanji = '桃地再不斩', name = 'MOMOCHI ZABUZA' },
    Menma          = { kanji = '漩涡面麻',   name = 'UZUMAKI MENMA' },
    Genma          = { kanji = '不知火玄间', name = 'SHIRANUI GENMA' },
    Danzo          = { kanji = '志村团藏',   name = 'SHIMURA DANZO' },
    Fu             = { kanji = '山中风',     name = 'YAMANAKA FU' },
    Torune         = { kanji = '油女取根',   name = 'ABURAME TORUNE' },
    Jirobo         = { kanji = '次郎坊',     name = 'JIROBO' },
    Kidomaru       = { kanji = '鬼童丸',     name = 'KIDOMARU' },
    ['Sakon&Ukon'] = { kanji = '左近右近',   name = 'SAKON & UKON' },
    Tayuya         = { kanji = '多由也',     name = 'TAYUYA' },
    Zetsu          = { kanji = '绝',         name = 'ZETSU' },

    -- Page 4: 2.01 & Extra
    Muu            = { kanji = '無',         name = 'MUU' },
    PainRoninSamurai = { kanji = '佩恩 浪人', name = 'PAIN RONIN SAMURAI' },
    TobiramaRoninSamurai = { kanji = '千手扉间 浪人', name = 'TOBIRAMA RONIN SAMURAI' },
    Rin            = { kanji = '野原琳', name = 'NOHARA RIN' },
    Raikage3       = { kanji = '三代目雷影', name = 'THIRD RAIKAGE' },
    Rasa           = { kanji = '罗砂', name = 'RASA' },
    ObitoWar       = { kanji = '带土 (面具)', name = 'OBITO (WAR MASK)' },
    ObitoUnmask    = { kanji = '宇智波带土', name = 'OBITO (UNMASKED)' },
    Iruka          = { kanji = '海野伊鲁卡', name = 'UMINO IRUKA' },
    Darui          = { kanji = '达鲁伊',     name = 'DARUI' },
    Chojuro        = { kanji = '长十郎',     name = 'CHOJURO' },
    Kushimaru      = { kanji = '栗霰串丸',   name = 'KURIARARE KUSHIMARU' },
    Ibiki          = { kanji = '森乃伊比喜', name = 'MORINO IBIKI' },
    Yamato         = { kanji = '大和',       name = 'YAMATO' },
    NarutoHokage   = { kanji = '七代火影鸣人', name = 'UZUMAKI NARUTO' },
    Boruto         = { kanji = '漩涡博人',   name = 'UZUMAKI BORUTO' },
    Borushiki      = { kanji = '漩涡博人',   name = 'UZUMAKI BORUTO' },
    KonohamaruAdult = { kanji = '猿飞木叶丸', name = 'SARUTOBI KONOHAMARU' }, -- fztc.ttf draws these as 猿飛木葉丸 (no glyphs for 飛 葉 ノ)
    KillerBee      = { kanji = '奇拉比',     name = 'KILLER BEE' },
    Hamura         = { kanji = '大筒木羽村', name = 'OTSUTSUKI HAMURA' },
    Momoshiki      = { kanji = '大筒木桃式', name = 'OTSUTSUKI MOMOSHIKI' },
    -- V6 (katakana as on the Select/<Hero>_font.png plates)
    Kawaki         = { kanji = 'カワキ',     name = 'KAWAKI' },
    Mitsuki        = { kanji = 'ミツキ',     name = 'MITSUKI' },
    SasukeHebi = { kanji = '宇智波佐助 蛇', name = 'SASUKE HEBI' },
    ShindenSasuke  = { kanji = '宇智波佐助', name = 'SHINDEN SASUKE' },
    Indra          = { kanji = '大筒木因陀罗', name = 'OTSUTSUKI INDRA' },
    Kinshiki       = { kanji = '大筒木金式', name = 'OTSUTSUKI KINSHIKI' },
    Code           = { kanji = '考德', name = 'CODE' },
    Eida           = { kanji = 'エイダ', name = 'EIDA' },
    MechaNaruto    = { kanji = '机甲鸣人', name = 'MECHA NARUTO' },
    ObitoKid       = { kanji = '宇智波带土', name = 'UCHIHA OBITO (KID)' },
    KakashiKid     = { kanji = '旗木卡卡西', name = 'HATAKE KAKASHI (KID)' },
    Kurotsuchi     = { kanji = '黑土', name = 'KUROTSUCHI' },
    Mangetsu       = { kanji = '鬼灯满月', name = 'HOZUKI MANGETSU' },
    Shibi          = { kanji = '油女志微', name = 'ABURAME SHIBI' },
    UzumakiMito    = { kanji = '漩涡水户',   name = 'UZUMAKI MITO' },
    Sarada         = { kanji = '宇智波佐良娜', name = 'UCHIHA SARADA' },
    Kushina        = { kanji = '漩涡玖辛奈', name = 'UZUMAKI KUSHINA' },
    Pakura         = { kanji = '叶仓',       name = 'PAKURA' },
    Akatsuchi      = { kanji = '赤土',       name = 'AKATSUCHI' },
    Hanzo          = { kanji = '半藏',       name = 'HANZO' },
    Haku           = { kanji = '白',         name = 'HAKU' },
    KabutoSageMode = { kanji = '药师兜',     name = 'KABUTO SAGE MODE' },
    -- V10 sprite pack batch
    Urashiki       = { kanji = '大筒木浦式', name = 'OTSUTSUKI URASHIKI' },
    BorutoTBV      = { kanji = '漩涡博人',   name = 'UZUMAKI BORUTO' },
    PainBreakArmor = { kanji = '佩恩 天道',   name = 'PAIN TENDO' },
    TobiExtermination = { kanji = '宇智波带土', name = 'TOBI EXTERMINATION' },
    Hizashi        = { kanji = '日向日差',   name = 'HYUGA HIZASHI' },
    Delta          = { kanji = 'デルタ',     name = 'DELTA' },
    -- V12 batch
    Hiruko         = { kanji = '卑留呼',     name = 'HIRUKO' },
    JinpachiMunashi = { kanji = '无梨甚八',  name = 'JINPACHI MUNASHI' },
    MenmaUnmasked  = { kanji = '漩涡面麻',   name = 'UZUMAKI MENMA' },
    Dummy          = { kanji = '木桩傀儡',   name = 'DUMMY' },
}

local function formatFallbackName(rawId)
    if not rawId or rawId == '' then return '' end
    local s = string.gsub(rawId, '&', ' & ')
    s = string.gsub(s, '(%l)(%u)', '%1 %2')
    s = string.gsub(s, '(%u)(%u%l)', '%1 %2')
    return string.upper(s)
end

function HeroDisplayConfig.resolve(heroId)
    if not heroId or heroId == '' or heroId == 'None' or heroId == 'None2' then
        return nil
    end
    local canonical = HeroDisplayConfig.BaseAlias[heroId] or heroId
    local entry = HeroDisplayConfig.Entries[heroId] or HeroDisplayConfig.Entries[canonical]
    if entry then
        return entry.kanji, entry.name
    end
    return nil, formatFallbackName(canonical)
end

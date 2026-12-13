--[[--
	Basic Types & Centralized Roster Layout
]]

Team = {
    Akatsuki    = 'Akatsuki',
    Konoha      = 'Konoha'
}

local _None = 'None'

-- Five 24-slot pages. Empty diamonds stay visible and cannot be selected.
ns.CharactersLayout = {
    -- Page 1: Konoha
    'NarutoKuramaLink', 'Sakura',   'Sai',          'Kakashi',      'Lee',          'Neji',         'Tenten',       'Guy',
    'Shikamaru',    'Ino',          'Choji',        'Asuma',        'Kiba',         'Hinata',       'Shino',        'Kurenai',
    'Hashirama',    'Tobirama',     'Hiruzen',      'MinatoHokage', 'Jiraiya',      'Tsunade',      'Orochimaru',   'Kabuto',

    -- Page 2: Akatsuki, Obito forms, Sunagakure & Team Taka
    'Itachi',       'Kisame',       'Deidara',      'Sasori',       'Kakuzu',       'Hidan',        'Konan',        'Pain',
    'ObitoWar', 'ObitoRikudou', 'Zetsu', 'Juzo', 'PainChikusudo', 'Nagato', 'Hanzo', 'Hiruko',
    'Kankuro', 'Temari', 'Chiyo', 'Rasa', 'ImmortalSasuke', 'Suigetsu', 'Karin', 'Jugo',

    -- Page 3
    'Gaara', 'YugitoEdo', 'Yagura', 'RoshiEdo', 'HanJinchuriki', 'Utakata', 'Fuu', 'KillerBee',
    'Raikage3', 'Ay', 'Darui', 'KinkakuGinkaku', 'Mei', 'Gengetsu', 'Onoki', 'Muu',
    'Zabuza', 'Haku', 'Kushimaru', 'JinpachiMunashi', 'Mangetsu', 'Chojuro', 'Kurotsuchi', 'Akatsuchi',

    -- Page 4
    'Iruka', 'Genma', 'Ibiki', 'Yamato', 'Fugaku', 'Hizashi', 'Shibi', 'Anko',
    'Danzo', 'Fu', 'Torune', 'Mifune', 'Pakura', 'Menma', 'UzumakiMito', 'Kushina',
    'Kimimaro', 'Jirobo', 'Kidomaru', 'Sakon&Ukon', 'Tayuya', 'MadaraEMS', 'Izuna', 'Shisui',

    -- Page 5
    'Borushiki', 'Sarada', 'Mitsuki', 'Kawaki', 'KonohamaruAdult', 'NarutoHokage', 'ShindenSasuke', 'KashinKoji',
    'Kaguya', 'Hagoromo', 'Hamura', 'Indra', 'Ashura', 'Toneri', 'Momoshiki', 'Kinshiki',
    'Urashiki', 'Isshiki', 'Delta', 'KakashiKid', 'ObitoKid', 'Rin', _None, _None,
}

-- Centralized section & label metadata per page for SelectLayer UI
ns.RosterPages = {
    {
        tab = '1',
        title = 'KONOHA',
        sections = {
            { row = 0, col = 0, cols = 4, label = 'TEAM 7' },
            { row = 0, col = 4, cols = 4, label = 'TEAM GUY' },
            { row = 1, col = 0, cols = 4, label = 'TEAM 10' },
            { row = 1, col = 4, cols = 4, label = 'TEAM 8' },
            { row = 2, col = 0, cols = 4, label = 'HOKAGE' },
            { row = 2, col = 4, cols = 4, label = 'SANNIN' },
        },
    },
    {
        tab = '2',
        title = 'AKATSUKI & ALLIES',
        sections = {
            { row = 0, col = 0, cols = 8, label = 'AKATSUKI' },
            { row = 1, col = 0, cols = 8, label = 'OBITO & THE PATHS' },
            { row = 2, col = 0, cols = 4, label = 'SUNAGAKURE' },
            { row = 2, col = 4, cols = 4, label = 'TEAM TAKA' },
        },
    },
    {
        tab = '3',
        title = 'JINCHURIKI & KAGE',
        sections = {
            { row = 0, col = 0, cols = 8, label = 'JINCHURIKI' },
            { row = 1, col = 0, cols = 8, label = 'KUMO & KAGE' },
            { row = 2, col = 0, cols = 8, label = 'KIRI & IWA' },
        },
    },
    {
        tab = '4',
        title = 'SHINOBI',
        sections = {
            { row = 0, col = 0, cols = 8, label = 'KONOHA' },
            { row = 1, col = 0, cols = 8, label = 'ROOT & ALLIES' },
            { row = 2, col = 0, cols = 8, label = 'SOUND FIVE & UCHIHA' },
        },
    },
    {
        tab = '5',
        title = 'NEW ERA & LEGENDS',
        sections = {
            { row = 0, col = 0, cols = 8, label = 'NEW ERA' },
            { row = 1, col = 0, cols = 8, label = 'OTSUTSUKI' },
            { row = 2, col = 0, cols = 3, label = 'OTSUTSUKI & KARA' },
            { row = 2, col = 3, cols = 3, label = 'TEAM MINATO' },
        },
    },
}

export const HEX_R = 2.02;
export const HEX_SPACING = 2.34;

export const ISLANDS = [
  {
    id: 'skm',
    num: '01',
    name: '新光三越 台中中港店',
    subtitle: 'SHIN KONG MITSUKOSHI',
    district: '西屯區・七期',
    category: '百貨商場',
    q: 0,
    r: 0,
    accentColor: '#db6a41',
    deckColor: '#ece4d3',
    transit: '台灣大道三段（新光/遠百站）、台74線市政匝道、捷運市政府站步行10分',
    summary: '全台單店業績長年稱霸的「百貨店王」，匯聚一線國際精品、新光影城與七期旗艦美食，位於台灣大道黃金中軸。',
    items: [
      { title: '1F–2F 國際精品大道', tag: '核心旗艦', desc: '集結全球一線奢華品牌旗艦店與挑高迎賓大廳。' },
      { title: '13F–14F 新光影城', tag: '視聽娛樂', desc: '配備杜比影廳與舒適沙發座位的七期經典影城。' },
      { title: 'B2F 美食廣場與伴手禮', tag: '人潮熱點', desc: '全台中最密集的人氣名店與節慶排隊禮盒聚集地。' }
    ]
  },
  {
    id: 'topcity',
    num: '02',
    name: 'Top City 台中大遠百',
    subtitle: 'FAR EASTERN TOP CITY',
    district: '西屯區・七期',
    category: '百貨商場',
    q: -1,
    r: 0,
    accentColor: '#4888b8',
    deckColor: '#e4e8ec',
    transit: '台灣大道三段（新光/遠百站）、鄰接台74線快速道路',
    summary: '以巨型玻璃帆船建築立面聞名七期，擁有台中唯一的 IMAX 威秀影城、復古 1950 年代大食代與威尼斯異國餐廳區。',
    items: [
      { title: '巨型帆船玻璃立面', tag: '城市地標', desc: '面向台灣大道的流線帆船外牆，入夜後呈現璀璨光帶。' },
      { title: '12F 大食代 & 11F 威尼斯區', tag: '主題餐飲', desc: '懷舊台灣老街造景與水都貢多拉主題景觀餐廳。' },
      { title: '13F–14F 威秀影城 IMAX', tag: '台中唯一', desc: '大台中地區唯一搭載 IMAX 巨幕系統的旗艦影城。' }
    ]
  },
  {
    id: 'mitsui_port',
    num: '03',
    name: 'MITSUI OUTLET 台中港',
    subtitle: 'MITSUI OUTLET PARK',
    district: '梧棲區・台中港海線',
    category: '百貨商場',
    q: -2,
    r: 0,
    accentColor: '#3a9ea5',
    deckColor: '#e5e0cc',
    transit: '台灣大道十段終點（308 / 310 海線快線公車）、台61線西濱快速道路',
    summary: '台灣首座海港型 Outlet，以 60 公尺「台中之星」海景摩天輪、繽紛海港貨櫃屋與 SNOWTOWN 雪樂地著稱。',
    items: [
      { title: '60m 台中之星海景摩天輪', tag: '海線地標', desc: '坐擁台中港夕陽與台灣海峽全景的透明車廂摩天輪。' },
      { title: '海港貨櫃屋文創市集', tag: '開放空間', desc: '橘、黃、藍繽紛貨櫃餐廳與海風木棧觀景步道。' },
      { title: 'SNOWTOWN 雪樂地', tag: '親子體驗', desc: '台灣首座恆溫室內戲雪樂園，全年都能體驗雪景。' }
    ]
  },
  {
    id: 'tiger_city',
    num: '04',
    name: '老虎城 Tiger City',
    subtitle: 'TIGER CITY SHOPPING MALL',
    district: '西屯區・七期',
    category: '百貨商場',
    q: -1,
    r: 1,
    accentColor: '#e07a38',
    deckColor: '#ebe1d5',
    transit: '河南路三段 × 台灣大道（秋紅谷站）、鄰近臺中國家歌劇院',
    summary: '日本建築師倉持光男設計的都會流線商場，擁有標誌性下沉式戶外廣場、威秀影城及 B1F 唐吉訶德。',
    items: [
      { title: '下沉式戶外廣場', tag: '街頭舞台', desc: '緊鄰秋紅谷與歌劇院，常舉辦市集、音樂演出與夜間派對。' },
      { title: 'B1F DON DON DONKI', tag: '人氣名店', desc: '引進日本直送零食、美妝與熟食的唐吉訶德中部首店。' },
      { title: '4F–7F 威秀影城 Gold Class', tag: '頂級觀影', desc: '主打頂級躺椅包廂與餐飲隨叫服務的都會影城。' }
    ]
  },
  {
    id: 'sogo',
    num: '05',
    name: '廣三 SOGO 百貨',
    subtitle: 'KUANG SAN SOGO',
    district: '西區・台灣大道二段',
    category: '百貨商場',
    q: 1,
    r: 0,
    accentColor: '#d99a2b',
    deckColor: '#ece4cf',
    transit: '台灣大道二段 × 美村路口（忠明國小 / 科博館站）',
    summary: '深耕台中三十載的經典日系百貨，一樓外牆保留全球最後一座運作中的 SEIKO × 迪士尼「小小世界鐘」。',
    items: [
      { title: '1F 小小世界音樂鐘', tag: '世界唯一', desc: '整點開啟機關演奏樂曲，是跨世代台中人的共同回憶。' },
      { title: '14F 室內水幕噴泉廣場', tag: '經典造景', desc: '全台首座室內水幕音樂噴泉舞台，結合主題美食街。' },
      { title: '17F–18F 王牌映畫影城', tag: '高空觀影', desc: '高樓層精品戲院搭配景觀休憩空間。' }
    ]
  },
  {
    id: 'parklane',
    num: '06',
    name: '勤美 誠品綠園道',
    subtitle: 'PARK LANE BY CMP',
    district: '西區・草悟道',
    category: '百貨商場',
    q: 1,
    r: 1,
    accentColor: '#569a5c',
    deckColor: '#cde2be',
    transit: '草悟道步行綠廊、台灣大道二段（科博館站）轉乘 YouBike',
    summary: '以 11 萬株立體植生牆包覆建築外觀的生態文創商場，緊鄰市民廣場與勤美術館，是草悟道生活圈靈魂節點。',
    items: [
      { title: '11.8 萬株立體植生牆', tag: '綠建築標竿', desc: '環繞建築外牆與挑高 20 公尺室內的垂直綠色生態牆。' },
      { title: '3F 誠品書店生活聚落', tag: '閱讀空間', desc: '結合設計選物、黑膠音樂與咖啡香的城市閱讀客廳。' },
      { title: '市民廣場草悟道串聯', tag: '慢活綠廊', desc: '週末野餐、街頭藝人與文創市集最密集的城市綠洲。' }
    ]
  },
  {
    id: 'chungyo',
    num: '07',
    name: '中友百貨',
    subtitle: 'CHUNG YO DEPT. STORE',
    district: '北區・一中商圈',
    category: '百貨商場',
    q: 1,
    r: -1,
    accentColor: '#c95c65',
    deckColor: '#ebe0dd',
    transit: '三民路三段公車樞紐、串聯一中夜市與臺中車站',
    summary: '台中歷史最悠久的現役大型百貨，以 A／B／C 三棟空橋連通建築、世界知名 15 座主題廁所與圓形誠品書店聞名。',
    items: [
      { title: 'A／B／C 三棟連通空橋', tag: '建築特色', desc: '三棟塔樓透過多層透明空橋串起一中街最強潮流動線。' },
      { title: '15 座世界級主題廁所', tag: '必訪亮點', desc: '海底總動員、可口可樂、綠野仙蹤等曾獲國際評選的藝術廁所。' },
      { title: '10F–11F 環形誠品書店', tag: '空間美學', desc: '挑高兩層樓的英倫圓弧書牆設計，一中商圈知識地標。' }
    ]
  },
  {
    id: 'hanshin',
    num: '08',
    name: '漢神洲際購物廣場',
    subtitle: 'HANSHIN INTERCONTINENTAL',
    district: '北屯區・洲際園區',
    category: '百貨商場',
    q: 0,
    r: -1,
    accentColor: '#9b6bc9',
    deckColor: '#e4dff0',
    transit: '台74線崇德匝道直達、崇德路／環中路接駁捷運綠線文心崇德站',
    summary: '2026 年 4 月全新開幕的北台中旗艦大店，採發光「巨型珠寶盒」建築語彙，緊鄰臺中洲際棒球場與迷你蛋。',
    items: [
      { title: '巨型珠寶盒立面建築', tag: '2026 新開幕', desc: '總面積 6.6 萬坪，多切面玻璃帷幕夜間閃耀科技珠寶光澤。' },
      { title: '洲際棒球場 × 迷你蛋鄰接', tag: '運動娛樂', desc: '看完職棒賽與演唱會直接步行進館用餐逛街的複合園區。' },
      { title: '500+ 品牌與超大型停車場', tag: '北屯核心', desc: '匯集 LOPIA、島語 Buffet 與中部首發潮流旗艦品牌。' }
    ]
  },
  {
    id: 'lalaport',
    num: '09',
    name: 'LaLaport 台中',
    subtitle: 'MITSUI SHOPPING PARK',
    district: '東區・臺中火車站',
    category: '百貨商場',
    q: 2,
    r: 0,
    accentColor: '#d9693f',
    deckColor: '#ece1d2',
    transit: '台鐵臺中車站步行約 6 分鐘、大智路／復興路轉乘核心',
    summary: '日本三井不動產打造約 300 家店鋪的雙館生活中心，由橫跨道路的南北館空橋串聯，緊鄰星泉湖與帝國製糖廠。',
    items: [
      { title: '南北館雙層空中連通道', tag: '日系雙館', desc: '北館主打親子日系品牌與美食街，南館集結 LOPIA 與大型量販。' },
      { title: '帝國製糖廠 × 星泉湖', tag: '歷史綠帶', desc: '逛街動線無縫延伸至百年古蹟與湖濱生態散步道。' },
      { title: '300+ 日系首發品牌聚落', tag: '東區再生', desc: '包含阿卡將本鋪、GiGO 與日系連鎖餐飲，帶動舊城區復興。' }
    ]
  },
  {
    id: 'showtime',
    num: '10',
    name: '秀泰生活 台中文心店',
    subtitle: 'SHOWTIME LIVE WENXIN',
    district: '南屯區・八期文心',
    category: '百貨商場',
    q: 0,
    r: 1,
    accentColor: '#3f84bd',
    deckColor: '#dde6ee',
    transit: '台中捷運綠線「豐樂公園站」直達出口、鄰近台鐵大慶站',
    summary: '南台中捷運綠線旁的大型影城生活商場，擁有 16 廳巨幕影城、5F 高顏值「小書房」與鄰接豐樂雕塑公園。',
    items: [
      { title: '捷運豐樂公園站直達', tag: '軌道百貨', desc: '搭乘台中捷運綠線出站即達，南屯與烏日生活圈首選。' },
      { title: '16 廳秀泰巨幕影城', tag: '南區影廳王', desc: '7F–8F 超大型影城配置，結合丹普廳與家庭觀影設施。' },
      { title: '5F 小書房 Petite Library', tag: '質感選書', desc: '宛如歐式沙龍的複合閱讀與咖啡空間，鄰接豐樂雕塑公園。' }
    ]
  },
  {
    id: 'ocean_museum',
    num: '11',
    name: '台中海洋館（海生館）',
    subtitle: 'TAICHUNG AQUARIUM',
    district: '清水區・高美濕地旁',
    category: '景點地標',
    q: -2,
    r: -1,
    accentColor: '#2996b8',
    deckColor: '#d9eae9',
    transit: '台灣大道海線公車（309 / 688）、緊鄰梧棲觀光漁港與高美濕地',
    summary: '2025 年 8 月正式開館的中台灣首座市立海洋生態館，由余曉嵐建築師以「大甲溪基石」折板岩石造型打造。',
    items: [
      { title: '大甲溪基石折板建築', tag: '2025 新開幕', desc: '石材邊料拼貼粗獷岩塊外牆與水晶採光縫，展現港灣礁石意象。' },
      { title: '全台最大夢幻水母展區', tag: '網美打卡', desc: '大規模水母展示缸搭配深海光影變化，以及半開放企鵝展區。' },
      { title: '室內人工濕地潮汐區', tag: '全台首創', desc: '把高美濕地潮汐生態搬進室內，體驗從大甲溪流向黑潮之海。' }
    ]
  },
  {
    id: 'fengjia',
    num: '12',
    name: '逢甲夜市',
    subtitle: 'FENGJIA NIGHT MARKET',
    district: '西屯區・逢甲商圈',
    category: '觀光夜市',
    q: -1,
    r: -1,
    accentColor: '#e2683b',
    deckColor: '#efe1cf',
    transit: '福星路／逢甲路／文華路公車樞紐、近國道1號中港交流道與福星停車場',
    summary: '全台最具指標性的超大型觀光夜市，發源眾多台灣創意小吃，與逢甲大學、逢甲歡樂星與潮流服飾街融為一體。',
    items: [
      { title: '逢甲大學側門 × 逢甲歡樂星', tag: '商圈心臟', desc: '匯聚多層複合式美食霓虹商場與學區夜市人潮入口。' },
      { title: '創意小吃發源一條街', tag: '必吃美食', desc: '大腸包小腸、明倫蛋餅、起司馬鈴薯、日船章魚小丸子起源地。' },
      { title: '文華路與福星路流行街區', tag: '宵夜購物', desc: '數百攤紅白條紋棚架一路延伸至深夜，兼具潮牌小物與遊戲攤。' }
    ]
  },
  {
    id: 'yizhong',
    num: '13',
    name: '一中夜市（一中商圈）',
    subtitle: 'YIZHONG NIGHT MARKET',
    district: '北區・一中街',
    category: '觀光夜市',
    q: 2,
    r: -1,
    accentColor: '#d95b5b',
    deckColor: '#f0dfd9',
    transit: '三民路三段「臺中一中站」、臺中車站轉乘公車 5–10 分鐘',
    summary: '環繞臺中一中、中科大與台體大的青春學區夜市，以銅板小吃、I-PLAZA 愛廣場與平價潮流文化著稱。',
    items: [
      { title: '臺中一中紅磚校門意象', tag: '學區地標', desc: '承載台中百年名校記憶的街區核心入口，緊鄰一中街與育才街。' },
      { title: 'I-PLAZA 愛廣場 × 益民商圈', tag: '潮流聚落', desc: '青年次文化、平價服飾、夾娃娃機與品牌旗艦店雲集。' },
      { title: '一中豐仁冰與排隊大雞排', tag: '青春美味', desc: '豪大雞排、一中豐仁冰、滷味與地瓜球等超高 CP 值學生美食。' }
    ]
  },
  {
    id: 'taichung_park',
    num: '14',
    name: '台中公園（湖心亭）',
    subtitle: 'TAICHUNG PARK',
    district: '中區・百年古蹟',
    category: '景點地標',
    q: 3,
    r: -1,
    accentColor: '#4c945c',
    deckColor: '#cee3c0',
    transit: '雙十路／公園路口「臺中公園站」、臺中火車站步行約 12 分鐘',
    summary: '建於 1903 年的台中最古老公園，擁有市定古蹟「和洋折衷」雙拼尖頂湖心亭、日月湖游船與紅欄中山橋。',
    items: [
      { title: '市定古蹟「湖心亭」', tag: '城市象徵', desc: '1908 年為慶祝縱貫鐵路通車建於日月湖島上，赤銅雙尖頂與鱷魚眼窗聞名。' },
      { title: '日月湖與湖畔划船體驗', tag: '百年水景', desc: '雙池連通湖面環繞百年老樹，情侶與親子最愛的木船遊湖勝地。' },
      { title: '紅色古典中山橋', tag: '古蹟橋樑', desc: '優雅紅欄拱橋連接岸邊與湖心島，夜間倒映湖面極具詩意。' }
    ]
  },
  {
    id: 'zhonghua',
    num: '15',
    name: '中華路夜市',
    subtitle: 'ZHONGHUA RD. NIGHT MARKET',
    district: '中區・中華路一段',
    category: '觀光夜市',
    q: 3,
    r: 0,
    accentColor: '#c8603a',
    deckColor: '#e8dcd0',
    transit: '臺灣大道中華路口站、緊鄰台中公園與柳川水岸景觀步道',
    summary: '擁有超過 40 年歷史的台中老牌夜市，串聯日新大戲院懷舊霓虹、柳川水岸與道地台中肉圓、炒鱔魚深夜食堂。',
    items: [
      { title: '日新大戲院懷舊霓虹', tag: '老城地標', desc: '保留經典老戲院大型看板與騎樓夜景，散發濃厚昭和／台味風情。' },
      { title: '40 年老店深夜食堂', tag: '庶民老味', desc: '台中肉圓、炒鱔魚麵、當歸鴨麵線與潭子臭豆腐飄香至凌晨。' },
      { title: '柳川水岸 × 中華街燈籠', tag: '夜遊散步', desc: '鄰近台中公園與柳川水岸，體驗最地道的中區夜間庶民風景。' }
    ]
  },
  {
    id: 'zhongxiao',
    num: '16',
    name: '忠孝路夜市',
    subtitle: 'ZHONGXIAO RD. NIGHT MARKET',
    district: '南區・忠孝路',
    category: '觀光夜市',
    q: 2,
    r: 1,
    accentColor: '#cf7438',
    deckColor: '#ebd9c5',
    transit: '復興路／國光路／忠孝路口公車站、臺中火車站後站步行 10 分鐘',
    summary: '台中在地人公認「純美食零廢話」的常態街型夜市，也是鼎王發跡地，數十年傳統老店沿路熱炒飄香。',
    items: [
      { title: '「忠孝路觀光夜市」橫跨燈箱', tag: '街型夜市', desc: '常態性街道兩側皆為老字號店家，汽機車穿行其中充滿生活煙火氣。' },
      { title: '在地老饕純美食陣容', tag: '口碑老店', desc: '正老牌麵線糊、筒仔米糕、排骨酥麵、忠孝豆花與木瓜牛奶。' },
      { title: '中興大學學區宵夜聚落', tag: '南區食堂', desc: '緊鄰中興大學與臺中高工，營業至深夜的高密度在地美食街。' }
    ]
  },
  {
    id: 'daqing',
    num: '17',
    name: '大慶夜市',
    subtitle: 'DAQING NIGHT MARKET',
    district: '南區・建國南路',
    category: '觀光夜市',
    q: 0,
    r: 2,
    accentColor: '#d44c54',
    deckColor: '#efe2ce',
    transit: '台中捷運綠線「大慶站」& 台鐵「大慶站」雙鐵步行約 5 分鐘',
    summary: '佔地千坪的南區超人氣傳統廣場型夜市，入口設有醒目紅金大牌樓，整齊方陣集結彩色遮陽棚小吃與親子遊戲攤。',
    items: [
      { title: '大慶夜市紅金入口牌樓', tag: '醒目門面', desc: '建國南路旁的大型傳統夜市牌樓，入夜燈籠亮起氣勢十足。' },
      { title: '千坪方陣彩色帆布攤位', tag: '廣場夜市', desc: '每周三、五、六、日開市，走道寬敞整齊、攤位種類多元好逛。' },
      { title: '雙鐵共構大慶站直連', tag: '捷運夜市', desc: '捷運綠線與台鐵大慶站旁，輕鬆串聯文心秀泰與烏日高鐵生活圈。' }
    ]
  },
  {
    id: 'pu',
    num: '18',
    name: '靜宜大學',
    subtitle: 'PROVIDENCE UNIVERSITY',
    district: '沙鹿區・台灣大道七段',
    category: '大專院校',
    q: -3,
    r: 0,
    accentColor: '#4888b8',
    deckColor: '#dfeae2',
    transit: '台灣大道七段「靜宜大學站」（300–310 雙節公車直達）、沙鹿車站轉乘',
    summary: '位於大肚山麓海線門戶的天主教綜合大學，以造型宛如方舟的主顧聖母堂、蓋夏圖書館與優美綠蔭校園聞名。',
    items: [
      { title: '主顧聖母堂', tag: '建築美學', desc: '由洪清安建築師設計的竹筍與魚形意象白牆教堂，海線必拍地標。' },
      { title: '蓋夏圖書館與任垣樓', tag: '學術核心', desc: '沙鹿校區中軸線書香建築，連接思源樓與文興樓。' },
      { title: '台灣大道海線大學城', tag: '交通節點', desc: '門前台灣大道專用道公車密集，緊鄰弘光與台中港生活圈。' }
    ]
  },
  {
    id: 'hku',
    num: '19',
    name: '弘光科技大學',
    subtitle: 'HUNGKUANG UNIVERSITY',
    district: '沙鹿區・台灣大道六段',
    category: '大專院校',
    q: -3,
    r: 1,
    accentColor: '#d45a6a',
    deckColor: '#ece0e0',
    transit: '台灣大道六段「弘光科技大學站」（300–310 公車專用道）、近國道3號龍井交流道',
    summary: '以醫護、食品營養、美髮造型與餐旅實習聞名的海線科大，依大肚山坡興建出層次分明的階梯式紅白校園。',
    items: [
      { title: '醫護暨民生實習大樓', tag: '實作重鎮', desc: '中部指標級護理、物理治療與烘焙實習基地。' },
      { title: '依山階梯紅白校舍', tag: '海線山景', desc: '順著台灣大道山坡地形展開，高處可遠眺台中港夕陽。' },
      { title: '弘櫻館與校園美食街', tag: '學生活動', desc: '學生自營烘焙坊、咖啡館與社團展演匯聚。' }
    ]
  },
  {
    id: 'thu',
    num: '20',
    name: '東海大學',
    subtitle: 'TUNGHAI UNIVERSITY',
    district: '西屯區・大肚山',
    category: '大專院校',
    q: -2,
    r: 1,
    accentColor: '#db6a41',
    deckColor: '#d7e6cb',
    transit: '台灣大道四段「東海別墅 / 榮總站」、緊鄰東海夜市與台中工業區',
    summary: '台灣最美大學校園之一，擁有貝聿銘與陳其寬設計的國定古蹟「路思義教堂」、文理大道古木與東海牧場乳品小棧。',
    items: [
      { title: '路思義教堂（國定古蹟）', tag: '世界名作', desc: '貝聿銘與陳其寬打造的雙曲拋物面薄殼教堂，屋脊採光震撼人心。' },
      { title: '文理大道與約農路樹蔭', tag: '林蔭軸線', desc: '日系合院式系館沿坡道排開，百年相思林與鳳凰木環繞。' },
      { title: '東海牧場與乳品小棧', tag: '校園經典', desc: '自產鮮奶、鮮奶冰淇淋與東海雞腳凍陪伴無數遊客記憶。' }
    ]
  },
  {
    id: 'fcu',
    num: '21',
    name: '逢甲大學',
    subtitle: 'FENG CHIA UNIVERSITY',
    district: '西屯區・逢甲商圈',
    category: '大專院校',
    q: -1,
    r: -2,
    accentColor: '#b94e48',
    deckColor: '#eae3d6',
    transit: '逢甲路／福星路多線公車、緊鄰水湳經貿園區與逢甲夜市',
    summary: '緊依全台最大逢甲夜市的綜合大學，以工科、商學、建築與 AI 創新著稱，2025 年啟用隈研吾設計「共善樓」。',
    items: [
      { title: '共善樓（隈研吾設計）', tag: '建築新地標', desc: '木格柵與自然曲線融合成的城市校園美學場域。' },
      { title: '人言大樓與積學堂', tag: '創新教學', desc: '融合跨領域設計思考與智慧圖書館的校園樞紐。' },
      { title: '逢甲大門與體育場', tag: '夜市鄰接', desc: '走出校門即達文華路與逢甲夜市，全台最熱鬧的學區門口。' }
    ]
  },
  {
    id: 'cmu',
    num: '22',
    name: '中國醫藥大學',
    subtitle: 'CHINA MEDICAL UNIVERSITY',
    district: '北屯區・水湳校本部',
    category: '大專院校',
    q: 0,
    r: -2,
    accentColor: '#3a9ea5',
    deckColor: '#deeaec',
    transit: '水湳經貿園區經貿路、鄰接中央公園與台74線中清匝道',
    summary: '台灣中醫藥與生醫研究重鎮，水湳新校本部採純白與青藍玻璃立面的現代生醫園區設計，緊鄰中央公園綠海。',
    items: [
      { title: '水湳生醫研究大樓', tag: '現代校區', desc: '科技感曲面玻璃帷幕與開放式綠意中庭串聯各學院。' },
      { title: '立夫中醫藥博物館', tag: '文化典藏', desc: '珍藏歷代中醫藥文物與藥用植物標本的特色校史館。' },
      { title: '精準醫學與AI研發中心', tag: '生醫旗艦', desc: '結合附設醫院臨床資源，推動智慧醫療與新藥開發。' }
    ]
  },
  {
    id: 'ntcust',
    num: '23',
    name: '國立臺中科技大學',
    subtitle: 'NTCUST',
    district: '北區・一中商圈',
    category: '大專院校',
    q: 2,
    r: -2,
    accentColor: '#d96e47',
    deckColor: '#ece1d8',
    transit: '三民路三段「臺中科大站」、步行 1 分鐘即達中友百貨與一中夜市',
    summary: '坐落於一中商圈正核心的百年商科與設計名校，前身為台中商專與台中護專，中正大樓與三民校區人潮川流不息。',
    items: [
      { title: '中正大樓校門廣場', tag: '百年商科', desc: '面向三民路一中街的醒目標誌，學生創意市集常駐點。' },
      { title: '設計與資訊應用學院', tag: '創意人才', desc: '商業設計、多媒體與資管培育中部大量數位與品牌人才。' },
      { title: '三民校區×一中街無縫接軌', tag: '市心學區', desc: '過條馬路就是中友百貨與一中夜市，生活機能全台中頂尖。' }
    ]
  },
  {
    id: 'ntus',
    num: '24',
    name: '國立臺灣體育運動大學',
    subtitle: 'NTUS',
    district: '北區・台中公園旁',
    category: '大專院校',
    q: 3,
    r: -2,
    accentColor: '#d45a46',
    deckColor: '#d5e4cc',
    transit: '雙十路一段「臺灣體大體育場站」、緊鄰一中商圈與台中公園',
    summary: '台灣培育奧運與職棒國手的體育最高學府之一，坐擁百年紅土跑道與大型臺中體育場，緊鄰台中公園與一中街。',
    items: [
      { title: '臺中體育場紅色田徑場', tag: '國家級場館', desc: '可容納兩萬餘人的大型露天田徑場與綠茵足球場。' },
      { title: '棒壘球與運動科學中心', tag: '國手搖籃', desc: '孕育無數職棒名將與田徑、游泳好手的專業訓練基地。' },
      { title: '雙十路文教綠帶', tag: '歷史街區', desc: '串聯台中一中、台中公園與放送局的百年文教廊道。' }
    ]
  },
  {
    id: 'ncut',
    num: '25',
    name: '國立勤益科技大學',
    subtitle: 'NCUT',
    district: '太平區・坪林',
    category: '大專院校',
    q: 4,
    r: -1,
    accentColor: '#4e8c6f',
    deckColor: '#dbe8d5',
    transit: '中山路二段「勤益科技大學站」、近台74線太平匝道與坪林森林公園',
    summary: '東台中最具代表性的國立科技大學，由張明王國秀創辦後捐贈國家，以工程、機械、綠能科技與青永館著稱。',
    items: [
      { title: '青永館與工程太陽能屋頂', tag: '綠能校園', desc: '結合智慧製造、電機電子實習與太陽能光電的永續建築。' },
      { title: '坪林森林公園鄰接', tag: '東區綠肺', desc: '校旁即為 11 公頃濕地森林公園，兼具休憩與生態教育。' },
      { title: '工具機與智慧製造基地', tag: '產業連結', desc: '深度對接大台中精密機械聚落，培育關鍵工程實務人才。' }
    ]
  },
  {
    id: 'ltu',
    num: '26',
    name: '嶺東科技大學',
    subtitle: 'LING TUNG UNIVERSITY',
    district: '南屯區・春安路',
    category: '大專院校',
    q: -2,
    r: 2,
    accentColor: '#e07a38',
    deckColor: '#ece0d4',
    transit: '嶺東路／永春南路公車、緊鄰高鐵台中站、精密園區與彩虹眷村',
    summary: '以設計學院、數位媒體、時尚與商管聞名的南屯特色科大，校門旁即是世界知名彩繪景點「彩虹眷村」。',
    items: [
      { title: '聖益樓與設計藝術學院', tag: '設計名校', desc: '視傳、數媒、服設與創意商品設計在國際設計大獎屢獲殊榮。' },
      { title: '緊鄰彩虹眷村彩繪屋', tag: '觀光彩繪', desc: '緊挨校園圍牆的繽紛童趣彩繪屋聚落，吸引各國旅人造訪。' },
      { title: '精密機械園區產學基地', tag: '南屯門戶', desc: '鄰接台中高鐵站與精密科學園區，交通與產學資源豐富。' }
    ]
  },
  {
    id: 'ntcu',
    num: '27',
    name: '國立臺中教育大學',
    subtitle: 'NTCU',
    district: '西區・民生路',
    category: '大專院校',
    q: -1,
    r: 2,
    accentColor: '#c45642',
    deckColor: '#ebe0d5',
    transit: '民生路／五權路公車樞紐、鄰近草悟道、美術館與臺中醫院',
    summary: '創校於 1899 年的百年師範學府，保留典雅日治時期紅磚「行政大樓」與綠意校庭，為中部中小學師資搖籃。',
    items: [
      { title: '百年紅磚行政大樓', tag: '歷史建築', desc: '對稱巴洛克語彙與紅磚白飾帶立面，見證台中百年教育史。' },
      { title: '求真樓與英語／幼教基地', tag: '人文底蘊', desc: '融合師資培育、數位內容與人文藝術的西區靜謐校園。' },
      { title: '草悟道×國美館步行圈', tag: '藝術聚落', desc: '步行即可接軌國立臺灣美術館與審計新村文創聚落。' }
    ]
  },
  {
    id: 'csmu',
    num: '28',
    name: '中山醫學大學',
    subtitle: 'CHUNG SHAN MEDICAL UNIV.',
    district: '南區・建國北路',
    category: '大專院校',
    q: 1,
    r: 2,
    accentColor: '#3f84bd',
    deckColor: '#dfeaf0',
    transit: '台中捷運綠線「大慶站」& 台鐵「大慶站」步行 3 分鐘、緊鄰大慶夜市',
    summary: '台灣口腔醫學、護理與臨床醫學重鎮，校區與中山醫學大學附設醫院緊密結合，出大慶站即達校園與大慶夜市。',
    items: [
      { title: '正心樓與口腔醫學大樓', tag: '醫學核心', desc: '以口腔醫學院與醫療照護體系聞名的專業醫學大學。' },
      { title: '中山附醫急重症中心', tag: '南區醫療', desc: '守護南台中與中彰投地區的醫學中心，與校園一街相連。' },
      { title: '雙鐵大慶站×大慶夜市', tag: '軌道校園', desc: '捷運綠線與台鐵雙鐵出站即達，生活與通勤極為便利。' }
    ]
  },
  {
    id: 'nchu',
    num: '29',
    name: '國立中興大學',
    subtitle: 'NCHU',
    district: '南區・興大路',
    category: '大專院校',
    q: 2,
    r: 2,
    accentColor: '#4c945c',
    deckColor: '#cde3bf',
    transit: '興大路綠園道公車、國光路／五權南路，鄰接忠孝路夜市與綠川水岸',
    summary: '中台灣歷史最悠久的頂尖國立研究型大學，以秋海棠造型「中興湖」、萬人集會「惠蓀堂」與萬坪森林系林蔭聞名。',
    items: [
      { title: '中興湖與湖心小島', tag: '校園名景', desc: '生態豐富的湖泊與鵝群棲息地，興大康堤接軌綠川散步廊道。' },
      { title: '惠蓀堂大禮堂', tag: '經典地標', desc: '中部最大型大學集會與藝文展演廳堂，前方大草坪視野開闊。' },
      { title: '生農資工與忠孝路宵夜', tag: '頂尖學府', desc: '農資、獸醫與工程研究首屈一指，出校門即享忠孝路美食。' }
    ]
  },
  {
    id: 'cyut',
    num: '30',
    name: '朝陽科技大學',
    subtitle: 'CHAOYANG UNIV. OF TECH.',
    district: '霧峰區・吉峰東路',
    category: '大專院校',
    q: 1,
    r: 3,
    accentColor: '#c95c48',
    deckColor: '#ebded5',
    transit: '吉峰路「朝陽科技大學站」（151 / 158 / 201 公車）、近台74線霧峰交流道',
    summary: '台灣首間私立科技大學，依霧峰山坡而建，以紅磚鐘樓「波錠紀念圖書館」及夜間俯瞰台中盆地百萬夜景聞名。',
    items: [
      { title: '波錠紀念圖書館鐘樓', tag: '紅磚地標', desc: '典雅紅磚高塔與圓弧階梯廣場，是霧峰山腰最醒目的學府象徵。' },
      { title: '航空學院與設計理工系所', tag: '跨界特色', desc: '設有全台科大罕見的航空維修與飛行相關學院，產學表現亮眼。' },
      { title: '霧峰後山百萬夜景視野', tag: '浪漫夜景', desc: '入夜後校園高點可俯瞰霧峰與大台中燈火，學生約會秘境。' }
    ]
  },
  {
    id: 'au',
    num: '31',
    name: '亞洲大學',
    subtitle: 'ASIA UNIVERSITY',
    district: '霧峰區・柳豐路',
    category: '大專院校',
    q: 0,
    r: 3,
    accentColor: '#d99a2b',
    deckColor: '#ece4d1',
    transit: '柳豐路「亞洲大學安藤館站」（151 台灣高鐵直達車）、近霧峰交流道',
    summary: '以花園式羅馬巴洛克圓頂行政大樓，以及日本大師安藤忠雄設計的「亞洲現代美術館」成為全台最熱門建築朝聖大學。',
    items: [
      { title: '羅馬巴洛克圓頂行政大樓', tag: '宮殿校園', desc: '宏偉綠金圓頂與羅馬列柱，宛如置身歐洲古典宮殿與圖書館。' },
      { title: '亞洲現代美術館（安藤忠雄）', tag: '大師建築', desc: '由三個正三角形交錯而成的清水模美術館，享譽國際建築界。' },
      { title: '阿勃勒黃金大道與蓮花池', tag: '四季花海', desc: '春夏阿勃勒與鳳凰花綻放，校園即是一座大型戶外雕塑公園。' }
    ]
  }
];

export const FLOWS = [
  {
    id: 'F1',
    from: 'topcity',
    to: 'skm',
    role: '精品採買客',
    resource: '精品購物袋',
    color: '#db6a41',
    title: '七期雙雄精品連逛線',
    description: '台灣大道三段相鄰的兩座百貨龍頭，從大遠百逛完精品直接步行跨入新光三越。'
  },
  {
    id: 'F2',
    from: 'mitsui_port',
    to: 'topcity',
    role: '海線旅人',
    resource: '海港伴手禮',
    color: '#3a9ea5',
    title: '310 海線摩天輪直達廊道',
    description: '沿台灣大道公車專用道從台中港 Outlet 摩天輪一路直奔七期大遠百。'
  },
  {
    id: 'F3',
    from: 'skm',
    to: 'tiger_city',
    role: '夜場影迷',
    resource: '午夜場爆米花',
    color: '#e07a38',
    title: '七期歌劇院夜經濟動線',
    description: '傍晚由新光三越散步至老虎城下沉廣場、秋紅谷與唐吉訶德延續夜生活。'
  },
  {
    id: 'F4',
    from: 'skm',
    to: 'sogo',
    role: '台中老饕',
    resource: '紀念甜點盒',
    color: '#d99a2b',
    title: '台灣大道新舊經典連線',
    description: '順著台灣大道從七期現代商場一路連接西區經典廣三 SOGO 與小小世界鐘。'
  },
  {
    id: 'F5',
    from: 'sogo',
    to: 'parklane',
    role: '草悟道文青',
    resource: '誠品選書',
    color: '#569a5c',
    title: '草悟道綠廊慢活散步',
    description: '從廣三 SOGO 步行轉入草悟道綠蔭，前往勤美誠品植生牆與市民廣場野餐。'
  },
  {
    id: 'F6',
    from: 'skm',
    to: 'hanshin',
    role: '職棒球迷',
    resource: '應援戰利品',
    color: '#9b6bc9',
    title: '74 快速道路雙核走廊',
    description: '經台 74 線快速串聯西屯七期與 2026 新開幕的北屯漢神洲際購物廣場。'
  },
  {
    id: 'F7',
    from: 'hanshin',
    to: 'chungyo',
    role: '潮流玩家',
    resource: '潮牌購物袋',
    color: '#c95c65',
    title: '崇德×一中北台中潮流線',
    description: '從北屯洲際園區順著崇德路與三民路接軌中友百貨三棟空橋。'
  },
  {
    id: 'F8',
    from: 'chungyo',
    to: 'lalaport',
    role: '鐵道旅人',
    resource: '日系生鮮禮盒',
    color: '#d9693f',
    title: '一中×火車站東區再生線',
    description: '從中友百貨搭乘公車經台中火車站前往東區 LaLaport 雙館與星泉湖。'
  },
  {
    id: 'F9',
    from: 'sogo',
    to: 'lalaport',
    role: '美食探店客',
    resource: '日式伴手禮',
    color: '#eb8349',
    title: '台灣大道東進火車站軸線',
    description: '沿台灣大道一路向東貫穿市中心，直達台鐵台中站旁 LaLaport 生活聚落。'
  },
  {
    id: 'F10',
    from: 'tiger_city',
    to: 'showtime',
    role: '捷運通勤族',
    resource: '電影雙人票',
    color: '#3f84bd',
    title: '南屯八期捷運綠線生活圈',
    description: '串聯七期南側與捷運綠線豐樂公園站旁的秀泰生活台中文心店。'
  },
  {
    id: 'F11',
    from: 'ocean_museum',
    to: 'mitsui_port',
    role: '海線親子客',
    resource: '水母紀念品',
    color: '#2996b8',
    title: '清水海洋館×三井港灣一日遊',
    description: '白天在台中海洋館看水母與濕地潮汐，傍晚搭海線接駁車赴三井摩天輪看夕陽。'
  },
  {
    id: 'F12',
    from: 'skm',
    to: 'fengjia',
    role: '宵夜大學生',
    resource: '明倫蛋餅盒',
    color: '#e2683b',
    title: '七期百貨→逢甲宵夜美食線',
    description: '逛完七期百貨後轉進逢甲大學與文華路，大啖大腸包小腸與創意夜市小吃。'
  },
  {
    id: 'F13',
    from: 'chungyo',
    to: 'yizhong',
    role: '一中高校客',
    resource: '一中豐仁冰',
    color: '#d95b5b',
    title: '中友百貨×一中夜市步行圈',
    description: '穿過中友空橋走下三民路即可直達臺中一中校門、I-PLAZA 與一中街小吃。'
  },
  {
    id: 'F14',
    from: 'yizhong',
    to: 'taichung_park',
    role: '城市漫步者',
    resource: '湖心亭明信片',
    color: '#4c945c',
    title: '一中商圈×百年湖心亭散步',
    description: '從熱鬧的一中街沿雙十路漫步至台中公園，在日月湖畔與中山橋欣賞古蹟。'
  },
  {
    id: 'F15',
    from: 'taichung_park',
    to: 'zhonghua',
    role: '深夜老饕',
    resource: '古早味肉圓',
    color: '#c8603a',
    title: '百年公園→中華路深夜食堂',
    description: '入夜離開公園湖心亭後跨入中華路一段，在日新大戲院霓虹下吃肉圓、炒鱔魚。'
  },
  {
    id: 'F16',
    from: 'lalaport',
    to: 'zhongxiao',
    role: '南區吃貨',
    resource: '排骨酥外帶',
    color: '#cf7438',
    title: '東區火車站→忠孝路老饕線',
    description: '從 LaLaport 與火車站出發直奔南區忠孝路夜市，品嚐筒仔米糕與忠孝豆花。'
  },
  {
    id: 'F17',
    from: 'showtime',
    to: 'daqing',
    role: '夜市玩家',
    resource: '夜市雞排袋',
    color: '#d44c54',
    title: '捷運文心秀泰→大慶夜市線',
    description: '搭乘台中捷運綠線從豐樂公園站一站直達大慶站，走進千坪彩色棚架大慶夜市。'
  },
  {
    id: 'F18',
    from: 'thu',
    to: 'topcity',
    role: '東海大學生',
    resource: '東海鮮奶盒',
    color: '#db6a41',
    title: '東海大學→七期大遠百台灣大道線',
    description: '順著台灣大道專用道從大肚山東海大學直下七期，逛大遠百與新光三越。'
  },
  {
    id: 'F19',
    from: 'pu',
    to: 'hku',
    role: '海線同學',
    resource: '實習烘焙盒',
    color: '#4888b8',
    title: '沙鹿大學城・靜宜×弘光接駁線',
    description: '緊鄰於台灣大道六、七段的沙鹿雙大學，300–310 公車串起兩校美食與生活圈。'
  },
  {
    id: 'F20',
    from: 'fcu',
    to: 'fengjia',
    role: '逢甲學子',
    resource: '建築模型袋',
    color: '#b94e48',
    title: '逢甲大學→逢甲夜市下課宵夜線',
    description: '從共善樓下課走出校門即無縫接軌逢甲夜市，學生族群每日必經美食走廊。'
  },
  {
    id: 'F21',
    from: 'ntcust',
    to: 'yizhong',
    role: '中科大學生',
    resource: '設計作品集',
    color: '#d96e47',
    title: '中科大→一中夜市步行 1 分鐘',
    description: '跨出中正大樓校門立即融入一中街、I-PLAZA 與中友百貨潮流三角區。'
  },
  {
    id: 'F22',
    from: 'nchu',
    to: 'zhongxiao',
    role: '興大學生',
    resource: '康堤咖啡杯',
    color: '#4c945c',
    title: '中興大學→忠孝路夜市晚餐線',
    description: '傍晚沿著興大路與國光路走出校園，直達忠孝路夜市品嚐排骨酥麵與豆花。'
  },
  {
    id: 'F23',
    from: 'csmu',
    to: 'daqing',
    role: '醫學院生',
    resource: '醫學筆記本',
    color: '#3f84bd',
    title: '中山醫→大慶夜市雙鐵步行圈',
    description: '中山醫大與大慶站相依，下班下課後沿建國南路散步進大慶夜市紓壓覓食。'
  },
  {
    id: 'F24',
    from: 'au',
    to: 'cyut',
    role: '霧峰藝文客',
    resource: '美術館畫冊',
    color: '#d99a2b',
    title: '霧峰雙大學・亞大美術館×朝陽線',
    description: '白天參觀安藤忠雄亞洲現代美術館與羅馬圓頂，傍晚轉往朝陽科大後山看夜景。'
  }
];

export const DAY_PRESETS = {
  dawn: {
    label: '清晨',
    zenith: '#6488b8',
    horizon: '#f7c59f',
    ground: '#e9c7b0',
    sunPos: [30, 12, 16],
    sunColor: '#ffbe82',
    sunIntensity: 1.45,
    hemiSky: '#ffd9b8',
    hemiGround: '#7e6d68',
    hemiIntensity: 0.95,
    waterColor: '#5c9aa8',
    nightFactor: 0.15
  },
  day: {
    label: '白天',
    zenith: '#7ab9d9',
    horizon: '#f7efe3',
    ground: '#e7d9cd',
    sunPos: [20, 28, 16],
    sunColor: '#fff5e4',
    sunIntensity: 2.15,
    hemiSky: '#fffaf0',
    hemiGround: '#8b7b70',
    hemiIntensity: 1.15,
    waterColor: '#5db1b6',
    nightFactor: 0.0
  },
  dusk: {
    label: '黃昏',
    zenith: '#464d7a',
    horizon: '#ee8b68',
    ground: '#9d6a64',
    sunPos: [-28, 10, 14],
    sunColor: '#ff8e5c',
    sunIntensity: 1.55,
    hemiSky: '#ff9d78',
    hemiGround: '#51414e',
    hemiIntensity: 0.85,
    waterColor: '#48798e',
    nightFactor: 0.45
  },
  night: {
    label: '夜晚',
    zenith: '#11192e',
    horizon: '#263455',
    ground: '#161c2c',
    sunPos: [-14, 20, -16],
    sunColor: '#9ab6ff',
    sunIntensity: 0.72,
    hemiSky: '#435a8a',
    hemiGround: '#1b2030',
    hemiIntensity: 0.58,
    waterColor: '#214559',
    nightFactor: 1.0
  }
};

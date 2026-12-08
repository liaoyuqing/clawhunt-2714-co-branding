// S2-BRAND-004 联合标识规范 · Figma 生成插件（本地运行，无网络请求）
// 数据包由 tools/build.py 从 data/brand-spec.json 与 data/placeholder-logos.json 内联注入。
const DATA = {"spec":{"meta":{"specId":"S2-BRAND-004","title":"联合标识并列规则与合作方标志墙模板","version":"1.0.0","issueDate":"2026-12-08","platform":{"name":"汇屿空间","latin":"HUIYU SPACE","descriptor":"会员空间平台"},"baseHeight":64,"x":32,"xNote":"1X = 平台标志视觉高度 H 的 1/2；H = 64px，故 1X = 32px（均为 1× 尺寸下的 px）","minPrintHeightMm":8,"minDigitalHeightPx":16},"color":{"ink900":"#121A2B","ink700":"#2B3548","ink500":"#5A6579","line200":"#C9D2E0","surface000":"#FFFFFF","surface050":"#F5F7FA","brand600":"#1F4FD1","rules":{"dividerColor":"line200","dividerWidthPx":1,"dividerHeightRatio":0.75,"monoLogoColor":"ink700","wallSurface":"surface050","onDarkDivider":"rgba(255,255,255,0.24)"}},"lockups":{"horizontal":{"code":"A","name":"横向并列（中间竖分隔线）","en":"Horizontal lockup with vertical divider","gapX":1.0,"dividerClearEachSideX":0.484375,"dividerHeightRatio":0.75,"dividerWidthPx":1,"baselineAlign":"optical-center","useCases":["官网页脚","PPT 封面","活动背板","邮件签名"],"forbidden":["两个以上合作方并列（改用标志墙）","在分隔线上叠加装饰元素"]},"vertical":{"code":"B","name":"上下排列（中间横分隔线）","en":"Stacked lockup with horizontal divider","gapX":0.75,"dividerWidthRatio":0.5,"dividerWidthPx":1,"align":"center","useCases":["窄侧栏","易拉宝竖版","小程序头图"],"forbidden":["三层以上堆叠","分隔线宽度超过上方标志宽度"]},"cobrand":{"code":"C","name":"「×」联名","en":"Co-brand with multiplication sign","gapEachSideX":0.75,"signHeightRatio":0.5,"signColor":"ink500","useCases":["联合活动","联合出品内容","联名权益卡"],"forbidden":["使用「+」「&」「·」代替「×」","「×」使用品牌色或加大到超过 0.5H"]},"tier":{"code":"D","name":"主办 / 协办 / 支持 三级排布","en":"Host / co-host / supporter tier lockup","tiers":[{"key":"host","label":"主办","heightRatio":1.0,"gapAfterX":1.5},{"key":"cohost","label":"协办","heightRatio":0.75,"gapAfterX":1.0},{"key":"supporter","label":"支持","heightRatio":0.625,"gapAfterX":0}],"labelWidthPx":48,"labelGapX":0.5,"itemGapX":1.0,"labelSizePx":13,"useCases":["活动海报","会议背板","新闻通稿图"],"forbidden":["主办方数量超过 2 个（超出改用「联合主办」并以 A 式并列）","三级之外再增加「赞助」层级"]}},"visualHeight":{"method":"可见图形面积等大（ink-area equalization），而不是外框等宽","targetHeightPx":64,"targetDensity":0.95,"clamp":[0.8,1.15],"opticalBoost":{"circle":1.04,"diamond":1.04,"wordmark":1.0},"steps":[{"n":1,"title":"量外框","detail":"记录标志原始外框 w0×h0 与四边留白，剔除透明边距后得到有效框；留白超过有效框 15% 的一律先裁切。"},{"n":2,"title":"建等高辅助框","detail":"以 H=64 画上、中、下三条参考线与左右 3H 的宽度边界，所有并列标志必须先放进这条高度带。"},{"n":3,"title":"算可见图形面积","detail":"对标志做 2 值化，统计框内墨迹占比 ρ 与绝对墨迹面积 A；A 平台=0.51H²（实测 0.5106H²），作为唯一基准。"},{"n":4,"title":"求缩放系数","detail":"s = √(A目标 / A标志)，A目标 = 0.95×A平台；s 限幅 0.80–1.15，显示高度 h = 64×s，写回标志资产表。"},{"n":5,"title":"光学复核","detail":"圆形/菱形标志 ×1.04 补偿视觉面积；纯字标下移 1–2px；缩到 32px 复看可辨性；三项通过才锁定 h。"}]},"walls":[{"count":3,"name":"标志墙 / 3","cols":3,"rows":1,"cellW":320,"cellH":160,"padding":24,"gutter":16,"maxLogoRatio":0.7},{"count":6,"name":"标志墙 / 6","cols":3,"rows":2,"cellW":320,"cellH":160,"padding":24,"gutter":16,"maxLogoRatio":0.7},{"count":12,"name":"标志墙 / 12","cols":4,"rows":3,"cellW":240,"cellH":120,"padding":20,"gutter":12,"maxLogoRatio":0.66},{"count":24,"name":"标志墙 / 24","cols":6,"rows":4,"cellW":160,"cellH":80,"padding":16,"gutter":8,"maxLogoRatio":0.62}],"wallRules":{"monoTreatment":"所有合作方标志统一单色化为 ink700，100% 不透明，不保留渐变与投影","surface":"墙底统一 surface050；单元格本身无底色、无边框、无圆角","fit":"单元格内等比适配（contain），最大高度 = cellH×maxLogoRatio，最大宽度 = cellW−2×padding，永不拉伸","order":"按合作层级（主办→协办→支持→合作方）排序，同级按笔画数升序，避免视觉重量堆叠","countRule":"数量不在 3/6/12/24 时，向上取最近的模板，空位留空不补位、不放「虚位」框"},"nonCompliant":{"triggers":[{"key":"resolution","label":"分辨率低","rule":"印刷 <300dpi，或数字位图短边 <600px","handling":"先索要矢量原件（AI/EPS/SVG/PDF）；仅有位图时按 4× 重采样 + 去噪，仍不达标则降级为文字名称"},{"key":"background","label":"背景不透明","rule":"无 alpha 通道，或背景不是纯白/纯透明","handling":"优先取官方透明版；无法取得时做精确去背并复查边缘 1px 无白边；含复杂背景（照片/渐变）的不做去背，直接降级"},{"key":"aspect","label":"比例极端","rule":"宽高比 >5:1 或 <1:5，或内部留白占有效框 >40%","handling":"裁切留白后重新等比适配；超长条标志改用「标志图形 + 文字名称」两行组合"}],"flow":[{"n":1,"title":"收集","actor":"品牌执行","detail":"向合作方索要 AI/EPS/SVG 矢量件与官方单色版、反白版，登记来源与授权。"},{"n":2,"title":"检测","actor":"品牌执行","detail":"按三项触发条件逐项检测，任一不通过即进入修复分支，结果写入标志资产表。"},{"n":3,"title":"修复","actor":"设计","detail":"裁留白、去背、重采样、等比适配；修复后必须通过 32px 可辨性与 1px 无白边两项复查。"},{"n":4,"title":"降级替代","actor":"设计","detail":"修复不达标时按替代阶梯逐级下降，不得跳级、不得自绘对方标志。"},{"n":5,"title":"登记与告知","actor":"品牌负责人","detail":"登记问题类型、处理方式、批准人与日期；同一合作方连续两次不达标，后续物料默认走文字名称。"}],"fallbackLadder":[{"n":1,"label":"官方单色版","detail":"取合作方官方单色矢量，按 ink700 100% 使用"},{"n":2,"label":"官方反白版","detail":"仅用于深色底，白色 100%，不得自定义颜色"},{"n":3,"label":"文字名称","detail":"Noto Sans SC Medium 15px、字距 0、颜色 ink900；与「合作伙伴」标签同基线"},{"n":4,"label":"名称 + 统一角标","detail":"文字名称 + 12px「合作伙伴」角标，用于标志墙单元格"},{"n":5,"label":"移除并重排","detail":"从版面移除，重排不留空框、不放占位灰块"}]},"guardrails":{"clearSpaceX":1.5,"minLockupHeightPx":32,"dividerNeverOnLockupEdge":true,"tierMaxItemsPerRow":4}},"logos":[{"id":"platform","name":"汇屿空间","latin":"HUIYU SPACE","kind":"platform","shape":"hu-bridge","weight":600,"width":2.94,"markW":0.84,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"84\" height=\"76\" viewBox=\"0 0 84 76\"><rect x=\"0\" y=\"0\" width=\"20\" height=\"76\" rx=\"7\" fill=\"#121A2B\"/>\n  <rect x=\"64\" y=\"0\" width=\"20\" height=\"76\" rx=\"7\" fill=\"#121A2B\"/>\n  <rect x=\"20\" y=\"32\" width=\"44\" height=\"14\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0},{"id":"l01","name":"示例科技","latin":"SHILI TECH","kind":"host","shape":"bars","weight":600,"width":2.94,"markW":0.8,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"80\" height=\"78\" viewBox=\"0 0 80 78\"><rect x=\"0\" y=\"24\" width=\"18\" height=\"54\" rx=\"5\" fill=\"#121A2B\"/>\n  <rect x=\"31\" y=\"0\" width=\"18\" height=\"78\" rx=\"5\" fill=\"#121A2B\"/>\n  <rect x=\"62\" y=\"14\" width=\"18\" height=\"64\" rx=\"5\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.9781},{"id":"l02","name":"示例资本","latin":"SHILI CAPITAL","kind":"host","shape":"diamond","weight":500,"width":2.94,"markW":0.64,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"64\" height=\"92\" viewBox=\"0 0 64 92\"><polygon points=\"32,0 64,46 32,46\" fill=\"#121A2B\"/>\n  <polygon points=\"32,92 0,46 32,46\" fill=\"#121A2B\"/>\n  <polygon points=\"32,0 32,46 0,46\" fill=\"#121A2B\"/>\n  <polygon points=\"64,46 32,92 32,46\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0953},{"id":"l03","name":"星桥数据","latin":"STARBRIDGE","kind":"cohost","shape":"rings","weight":500,"width":2.94,"markW":0.8,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"80\" height=\"80\" viewBox=\"0 0 80 80\"><circle cx=\"40\" cy=\"40\" r=\"40\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"11\"/>\n  <circle cx=\"40\" cy=\"40\" r=\"21\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"10\"/>\n  <circle cx=\"40\" cy=\"40\" r=\"6.5\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.9821},{"id":"l04","name":"蓝湾实业","latin":"BLUEBAY","kind":"cohost","shape":"hex","weight":600,"width":2.94,"markW":0.7275,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"72.746\" height=\"84\" viewBox=\"0 0 72.746 84\"><polygon points=\"36.373,0 72.746,21 72.746,63 36.373,84 0,63 0,21\" fill=\"#121A2B\"/>\n  <rect x=\"24.373\" y=\"30\" width=\"24\" height=\"24\" rx=\"4\" fill=\"#FFFFFF\"/>\n  <rect x=\"24.373\" y=\"30\" width=\"24\" height=\"9\" rx=\"3\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.9224},{"id":"l05","name":"云杉咨询","latin":"YUNSHAN","kind":"cohost","shape":"chevrons","weight":500,"width":2.94,"markW":0.56,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"56\" height=\"64\" viewBox=\"0 0 56 64\"><polyline points=\"0,0 26,32 0,64\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"16\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>\n  <polyline points=\"28,0 56,32 28,64\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"16\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.109},{"id":"l06","name":"拓远物流","latin":"TUOYUAN","kind":"supporter","shape":"brackets","weight":600,"width":2.94,"markW":0.72,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"72\" height=\"76\" viewBox=\"0 0 72 76\"><polyline points=\"20,0 0,0 0,76 20,76\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"11\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>\n  <polyline points=\"52,0 72,0 72,76 52,76\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"11\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>\n  <circle cx=\"36\" cy=\"38\" r=\"8\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0553},{"id":"l07","name":"明澜传媒","latin":"MINGLAN","kind":"supporter","shape":"arc","weight":500,"width":2.94,"markW":0.8,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"80\" height=\"98\" viewBox=\"0 0 80 98\"><path d=\"M 0 58 A 40 40 0 0 1 80 58\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"18\" stroke-linecap=\"round\"/>\n  <polygon points=\"40,0 68,42 12,42\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.1139},{"id":"l08","name":"恒穗农业","latin":"HENGSUI","kind":"supporter","shape":"grid","weight":500,"width":2.94,"markW":0.8,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"80\" height=\"80\" viewBox=\"0 0 80 80\"><rect x=\"0\" y=\"0\" width=\"34\" height=\"34\" rx=\"7\" fill=\"#121A2B\"/>\n  <rect x=\"46\" y=\"0\" width=\"34\" height=\"34\" rx=\"7\" fill=\"#121A2B\"/>\n  <rect x=\"0\" y=\"46\" width=\"34\" height=\"34\" rx=\"7\" fill=\"#121A2B\"/>\n  <rect x=\"46\" y=\"46\" width=\"34\" height=\"34\" rx=\"7\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.8952},{"id":"l09","name":"北辰医疗","latin":"BEICHEN","kind":"partner","shape":"triangles","weight":500,"width":2.94,"markW":0.84,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"84\" height=\"82\" viewBox=\"0 0 84 82\"><polygon points=\"42,0 84,82 0,82\" fill=\"#121A2B\"/>\n  <polygon points=\"42,34 66,74 18,74\" fill=\"#FFFFFF\"/>\n  <polygon points=\"42,52 54,74 30,74\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0713},{"id":"l10","name":"澄合教育","latin":"CHENGHE","kind":"partner","shape":"blocks","weight":500,"width":2.94,"markW":0.84,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"84\" height=\"70\" viewBox=\"0 0 84 70\"><rect x=\"0\" y=\"22\" width=\"40\" height=\"40\" rx=\"6\" fill=\"#121A2B\"/>\n  <rect x=\"28\" y=\"0\" width=\"40\" height=\"40\" rx=\"6\" fill=\"#121A2B\"/>\n  <rect x=\"48\" y=\"34\" width=\"36\" height=\"36\" rx=\"6\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.9093},{"id":"l11","name":"屿见文旅","latin":"YUJIAN","kind":"partner","shape":"wave","weight":500,"width":2.94,"markW":0.88,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"88\" height=\"54\" viewBox=\"0 0 88 54\"><polyline points=\"0,28 20,0 40,28 60,0 84,24\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"14\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>\n  <polyline points=\"0,54 24,40 50,54 88,42\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"11\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0691},{"id":"l12","name":"森野食品","latin":"SENYE","kind":"partner","shape":"leaf","weight":500,"width":2.94,"markW":0.8,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"80\" height=\"80\" viewBox=\"0 0 80 80\"><path d=\"M 5.359 60 A 40 40 0 1 1 74.641 60\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"12\" stroke-linecap=\"round\"/>\n  <polyline points=\"12,68 40,40 68,12\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"12\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0895},{"id":"l13","name":"拓朴能源","latin":"TUOPU","kind":"partner","shape":"bolt","weight":600,"width":2.94,"markW":0.64,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"64\" height=\"92\" viewBox=\"0 0 64 92\"><polygon points=\"38,0 0,52 26,52 22,92 64,36 36,36\" fill=\"#121A2B\"/>\n  <polygon points=\"0,52 26,52 22,92 12,74\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.1183},{"id":"l14","name":"汇川智造","latin":"HUICHUAN","kind":"partner","shape":"cog","weight":500,"width":2.94,"markW":0.88,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"88\" height=\"88\" viewBox=\"0 0 88 88\"><polygon points=\"88,44 75.113,75.113 44,88 12.887,75.113 0,44 12.887,12.887 44,0 75.113,12.887\" fill=\"#121A2B\"/>\n  <circle cx=\"44\" cy=\"44\" r=\"30\" fill=\"none\" stroke=\"#FFFFFF\" stroke-width=\"10\"/>\n  <circle cx=\"44\" cy=\"44\" r=\"12\" fill=\"#FFFFFF\"/>\n  <circle cx=\"44\" cy=\"44\" r=\"12\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"7\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.9746},{"id":"l15","name":"青禾生物","latin":"QINGHE","kind":"partner","shape":"sprout","weight":500,"width":2.94,"markW":0.88,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"88\" height=\"91\" viewBox=\"0 0 88 91\"><polyline points=\"44,91 44,33\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"16\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>\n  <path d=\"M 1.508 28.449 A 25 25 0 0 1 48.492 28.449\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"17\" stroke-linecap=\"round\"/>\n  <path d=\"M 39.508 16.449 A 25 25 0 0 1 86.492 16.449\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"17\" stroke-linecap=\"round\"/>\n  <circle cx=\"44\" cy=\"15\" r=\"14\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.1056},{"id":"l16","name":"有余金融","latin":"YOUYU","kind":"partner","shape":"coin","weight":600,"width":2.94,"markW":0.84,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"84\" height=\"84\" viewBox=\"0 0 84 84\"><circle cx=\"42\" cy=\"42\" r=\"42\" fill=\"#121A2B\"/>\n  <circle cx=\"42\" cy=\"42\" r=\"30\" fill=\"#FFFFFF\"/>\n  <rect x=\"38\" y=\"18\" width=\"8\" height=\"48\" rx=\"3\" fill=\"#121A2B\"/>\n  <rect x=\"26\" y=\"38\" width=\"32\" height=\"8\" rx=\"3\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.0388},{"id":"l17","name":"白鹭设计","latin":"BAILU","kind":"partner","shape":"feather","weight":500,"width":2.94,"markW":0.58,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"58\" height=\"66\" viewBox=\"0 0 58 66\"><polyline points=\"0,66 58,0\" fill=\"none\" stroke=\"#121A2B\" stroke-width=\"24\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>\n  <polygon points=\"58,0 20,4 48,34\" fill=\"#121A2B\"/>\n  <polygon points=\"0,66 38,62 8,32\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":1.1336},{"id":"l18","name":"三川零售","latin":"SANCHUAN","kind":"partner","shape":"stack","weight":600,"width":2.94,"markW":0.8,"markSvg":"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"80\" height=\"72\" viewBox=\"0 0 80 72\"><rect x=\"0\" y=\"0\" width=\"80\" height=\"18\" rx=\"8\" fill=\"#121A2B\"/>\n  <rect x=\"0\" y=\"27\" width=\"80\" height=\"18\" rx=\"8\" fill=\"#121A2B\"/>\n  <rect x=\"0\" y=\"54\" width=\"80\" height=\"18\" rx=\"8\" fill=\"#121A2B\"/></svg>","nameRatio":0.44,"latinRatio":0.125,"gapRatio":0.18,"scale":0.9198}],"report":{"method":"可见图形面积等大（ink-area equalization），而不是外框等宽","targetHeightPx":64.0,"targetDensity":0.95,"clamp":[0.8,1.15],"platformInkAreaAt64":2091.5,"rows":[{"id":"l01","name":"示例科技","shape":"bars","kind":"host","inkAreaAt64":2077.0,"platformInkAreaAt64":2091.5,"density":0.1731,"rawScale":0.9781,"scale":0.9781,"clamped":false,"displayHeight":62.6},{"id":"l02","name":"示例资本","shape":"diamond","kind":"host","inkAreaAt64":1791.5,"platformInkAreaAt64":2091.5,"density":0.1493,"rawScale":1.0953,"scale":1.0953,"clamped":false,"displayHeight":70.1},{"id":"l03","name":"星桥数据","shape":"rings","kind":"cohost","inkAreaAt64":2228.0,"platformInkAreaAt64":2091.5,"density":0.1856,"rawScale":0.9821,"scale":0.9821,"clamped":false,"displayHeight":62.86},{"id":"l04","name":"蓝湾实业","shape":"hex","kind":"cohost","inkAreaAt64":2335.2,"platformInkAreaAt64":2091.5,"density":0.1946,"rawScale":0.9224,"scale":0.9224,"clamped":false,"displayHeight":59.03},{"id":"l05","name":"云杉咨询","shape":"chevrons","kind":"cohost","inkAreaAt64":1615.5,"platformInkAreaAt64":2091.5,"density":0.1346,"rawScale":1.109,"scale":1.109,"clamped":false,"displayHeight":70.98},{"id":"l06","name":"拓远物流","shape":"brackets","kind":"supporter","inkAreaAt64":1784.0,"platformInkAreaAt64":2091.5,"density":0.1487,"rawScale":1.0553,"scale":1.0553,"clamped":false,"displayHeight":67.54},{"id":"l07","name":"明澜传媒","shape":"arc","kind":"supporter","inkAreaAt64":1601.5,"platformInkAreaAt64":2091.5,"density":0.1334,"rawScale":1.1139,"scale":1.1139,"clamped":false,"displayHeight":71.29},{"id":"l08","name":"恒穗农业","shape":"grid","kind":"supporter","inkAreaAt64":2479.2,"platformInkAreaAt64":2091.5,"density":0.2066,"rawScale":0.8952,"scale":0.8952,"clamped":false,"displayHeight":57.29},{"id":"l09","name":"北辰医疗","shape":"triangles","kind":"partner","inkAreaAt64":1731.2,"platformInkAreaAt64":2091.5,"density":0.1443,"rawScale":1.0713,"scale":1.0713,"clamped":false,"displayHeight":68.56},{"id":"l10","name":"澄合教育","shape":"blocks","kind":"partner","inkAreaAt64":2403.2,"platformInkAreaAt64":2091.5,"density":0.2002,"rawScale":0.9093,"scale":0.9093,"clamped":false,"displayHeight":58.19},{"id":"l11","name":"屿见文旅","shape":"wave","kind":"partner","inkAreaAt64":1738.5,"platformInkAreaAt64":2091.5,"density":0.1449,"rawScale":1.0691,"scale":1.0691,"clamped":false,"displayHeight":68.42},{"id":"l12","name":"森野食品","shape":"leaf","kind":"partner","inkAreaAt64":1673.8,"platformInkAreaAt64":2091.5,"density":0.1395,"rawScale":1.0895,"scale":1.0895,"clamped":false,"displayHeight":69.73},{"id":"l13","name":"拓朴能源","shape":"bolt","kind":"partner","inkAreaAt64":1588.8,"platformInkAreaAt64":2091.5,"density":0.1324,"rawScale":1.1183,"scale":1.1183,"clamped":false,"displayHeight":71.57},{"id":"l14","name":"汇川智造","shape":"cog","kind":"partner","inkAreaAt64":2092.0,"platformInkAreaAt64":2091.5,"density":0.1743,"rawScale":0.9746,"scale":0.9746,"clamped":false,"displayHeight":62.37},{"id":"l15","name":"青禾生物","shape":"sprout","kind":"partner","inkAreaAt64":1625.5,"platformInkAreaAt64":2091.5,"density":0.1354,"rawScale":1.1056,"scale":1.1056,"clamped":false,"displayHeight":70.76},{"id":"l16","name":"有余金融","shape":"coin","kind":"partner","inkAreaAt64":1991.5,"platformInkAreaAt64":2091.5,"density":0.1659,"rawScale":1.0388,"scale":1.0388,"clamped":false,"displayHeight":66.48},{"id":"l17","name":"白鹭设计","shape":"feather","kind":"partner","inkAreaAt64":1546.2,"platformInkAreaAt64":2091.5,"density":0.1288,"rawScale":1.1336,"scale":1.1336,"clamped":false,"displayHeight":72.55},{"id":"l18","name":"三川零售","shape":"stack","kind":"partner","inkAreaAt64":2348.8,"platformInkAreaAt64":2091.5,"density":0.1957,"rawScale":0.9198,"scale":0.9198,"clamped":false,"displayHeight":58.86}]},"platformId":"platform"};

const SPEC = DATA.spec;
const PAL = SPEC.color;
const H = SPEC.meta.baseHeight;              // 平台标志视觉高度 64
const X = SPEC.meta.x;                       // 1X = H/2 = 32
const LK = SPEC.lockups;
const LOGOS = {};
DATA.logos.forEach(function (l) { LOGOS[l.id] = l; });
const ORDER = DATA.logos.filter(function (l) { return l.id !== "platform"; }).map(function (l) { return l.id; });
const PLATFORM = DATA.platformId;

let FR = { family: "Inter", style: "Regular" };
let FM = { family: "Inter", style: "Medium" };
let FB = { family: "Inter", style: "Bold" };
let HAS_CN = false;

function rgb(hex) {
  const h = hex.replace("#", "");
  return { r: parseInt(h.slice(0, 2), 16) / 255, g: parseInt(h.slice(2, 4), 16) / 255, b: parseInt(h.slice(4, 6), 16) / 255 };
}
function paint(hex) { return [{ type: "SOLID", color: rgb(hex) }]; }

function frame(parent, name, x, y, w, h, fill) {
  const f = figma.createFrame();
  f.name = name;
  f.resize(Math.max(w, 1), Math.max(h, 1));
  f.x = x; f.y = y;
  f.fills = fill ? paint(fill) : [];
  f.clipsContent = false;
  parent.appendChild(f);
  return f;
}
function rect(parent, x, y, w, h, fill, stroke, dash) {
  const r = figma.createRectangle();
  r.resize(Math.max(w, 0.5), Math.max(h, 0.5));
  r.x = x; r.y = y;
  r.fills = fill ? paint(fill) : [];
  if (stroke) {
    r.strokes = paint(stroke);
    r.strokeWeight = 1;
    if (dash) r.dashPattern = dash;
  }
  parent.appendChild(r);
  return r;
}
function text(parent, x, yBase, str, size, color, weight, anchor) {
  if (!str) return null;
  const t = figma.createText();
  t.fontName = weight && weight >= 600 ? FB : (weight && weight >= 500 ? FM : FR);
  t.characters = str;
  t.fontSize = size;
  t.fills = paint(color || PAL.ink900);
  t.lineHeight = { unit: "PIXELS", value: Math.round(size * 1.25) };
  t.letterSpacing = { value: 0, unit: "PIXELS" };
  parent.appendChild(t);
  if (anchor === "center") t.x = x - t.width / 2;
  else if (anchor === "end") t.x = x - t.width;
  else t.x = x;
  t.y = yBase - size * 0.86;
  return t;
}
function hDim(parent, x1, x2, y, label, color) {
  color = color || PAL.brand600;
  rect(parent, x1, y, Math.max(x2 - x1, 1), 1, color);
  rect(parent, x1, y - 4, 1, 8, color);
  rect(parent, x2, y - 4, 1, 8, color);
  if (label) text(parent, (x1 + x2) / 2, y - 5, label, 8, color, 500, "center");
}
function vDim(parent, y1, y2, x, label, color, side) {
  color = color || PAL.brand600;
  rect(parent, x, y1, 1, Math.max(y2 - y1, 1), color);
  rect(parent, x - 4, y1, 8, 1, color);
  rect(parent, x - 4, y2, 8, 1, color);
  if (label) text(parent, side === "left" ? x - 6 : x + 6, (y1 + y2) / 2 + 3, label, 8, color, 500, side === "left" ? "end" : "start");
}
function dh(id, ratio) {
  const l = LOGOS[id];
  return H * (l.id === PLATFORM ? 1 : l.scale) * (ratio === undefined ? 1 : ratio);
}

// 画一个占位标志：矢量本体来自数据包，字标用文本节点重建，高度即视觉高度
function logo(parent, id, height, x, y) {
  const lg = LOGOS[id];
  const k = height / 100;
  const g = figma.createNodeFromSvg(lg.markSvg);
  parent.appendChild(g);
  try { g.rescale(k); } catch (e) { g.resize(lg.markW * 100 * k, 100 * k); }
  g.x = x; g.y = y;
  const markW = lg.markW * height;
  const nameSize = lg.nameRatio * height;
  const latinSize = lg.latinRatio * height;
  const tx = x + markW + lg.gapRatio * height;
  const nameBaseline = y + height / 2 + nameSize * 0.30;
  text(parent, tx, nameBaseline, lg.name, nameSize, PAL.ink900, lg.weight);
  if (latinSize >= 4.5) {
    text(parent, tx, nameBaseline + nameSize * 0.30 + latinSize * 0.95, lg.latin, latinSize, PAL.ink900, 500);
  }
  return { w: lg.width * height, h: height, markW: markW };
}

function sectionTitle(parent, x, y, title, sub) {
  rect(parent, x, y - 11, 3, 12, PAL.brand600);
  text(parent, x + 10, y, title, 12, PAL.ink900, 600);
  if (sub) text(parent, x + 12 + title.length * 13, y, sub, 9, PAL.ink500, 400);
}

// ---------------------------------------------------------------- 四种并列
function lockupHorizontal(parent, ox, oy, partner) {
  const cfg = LK.horizontal;
  const yc = oy + H / 2;
  const p = logo(parent, PLATFORM, H, ox, yc - H / 2);
  const qh = dh(partner);
  const qx = ox + p.w + cfg.gapX * X;
  const q = logo(parent, partner, qh, qx, yc - qh / 2);
  const divH = H * cfg.dividerHeightRatio;
  rect(parent, ox + p.w + cfg.gapX * X / 2, yc - divH / 2, cfg.dividerWidthPx, divH, PAL.line200);
  const cs = SPEC.guardrails.clearSpaceX * X;
  rect(parent, ox - cs, yc - H / 2 - cs, p.w + cfg.gapX * X + q.w + 2 * cs, H + 2 * cs, null, PAL.line200, [5, 5]);
  vDim(parent, yc - H / 2, yc + H / 2, ox - 22, "H = " + H, PAL.brand600, "left");
  hDim(parent, ox + p.w, qx, yc + H / 2 + 34, "1X = " + X);
  vDim(parent, yc - divH / 2, yc + divH / 2, ox + p.w + cfg.gapX * X + 14, "0.75H", PAL.brand600, "right");
  text(parent, ox - cs, yc + H / 2 + cs + 12, "安全边距 " + SPEC.guardrails.clearSpaceX + "X（四周等距）", 8, PAL.ink500, 400);
  return { w: p.w + cfg.gapX * X + q.w, h: H };
}

function lockupVertical(parent, ox, oy) {
  const cfg = LK.vertical;
  const p = logo(parent, PLATFORM, H, ox, oy);
  const gap = cfg.gapX * X;
  const qh = dh(ORDER[2]);
  const qy = oy + H + gap;
  const q = logo(parent, ORDER[2], qh, ox, qy);
  const divW = p.w * cfg.dividerWidthRatio;
  rect(parent, ox, oy + H + gap / 2, divW, cfg.dividerWidthPx, PAL.line200);
  vDim(parent, oy, oy + H, ox - 22, "H = " + H, PAL.brand600, "left");
  vDim(parent, oy + H, qy, ox - 22, "0.75X", PAL.brand600, "left");
  text(parent, ox + divW + 10, oy + H + gap / 2 - 4, "分隔线 1px · 宽 0.5 × 平台标志宽", 8, PAL.ink500, 400);
  return { w: Math.max(p.w, q.w), h: H + gap + qh };
}

function lockupCobrand(parent, ox, oy) {
  const cfg = LK.cobrand;
  const yc = oy + H / 2;
  const p = logo(parent, PLATFORM, H, ox, yc - H / 2);
  const gap = cfg.gapEachSideX * X;
  const signSize = H * cfg.signHeightRatio;
  const signX = ox + p.w + gap;
  text(parent, signX + signSize * 0.5, yc + signSize * 0.36, "×", signSize, PAL.ink500, 400, "center");
  const signW = signSize * 0.72;
  const qx = signX + signW + gap;
  const qh = dh(ORDER[1]);
  const q = logo(parent, ORDER[1], qh, qx, yc - qh / 2);
  hDim(parent, ox + p.w, signX, yc + H / 2 + 34, "0.75X");
  hDim(parent, signX + signW, qx, yc + H / 2 + 34, "0.75X");
  vDim(parent, yc - signSize / 2, yc + signSize / 2, signX - 8, "0.5H", PAL.brand600, "left");
  return { w: qx + q.w - ox, h: H };
}

function lockupTier(parent, ox, oy) {
  const cfg = LK.tier;
  const rows = { host: [PLATFORM, ORDER[0]], cohost: [ORDER[2], ORDER[3], ORDER[4]], supporter: [ORDER[5], ORDER[6], ORDER[7]] };
  const labelW = cfg.labelWidthPx;
  let y = oy, maxW = 0;
  cfg.tiers.forEach(function (tier) {
    const ids = rows[tier.key];
    const rowH = H * tier.heightRatio;
    let x = ox + labelW + cfg.labelGapX * X;
    text(parent, ox, y + rowH / 2 + 4, tier.label, 10, PAL.ink500, 500);
    ids.forEach(function (id, i) {
      const h = dh(id, tier.heightRatio);
      const g = logo(parent, id, h, x, y + (rowH - h) / 2);
      x += g.w + (i < ids.length - 1 ? cfg.itemGapX * X : 0);
    });
    vDim(parent, y, y + rowH, x + 14, tier.heightRatio + "H", PAL.brand600, "right");
    maxW = Math.max(maxW, x - ox);
    y += rowH + tier.gapAfterX * X;
  });
  return { w: maxW, h: y - oy - cfg.tiers[cfg.tiers.length - 1].gapAfterX * X };
}

// ---------------------------------------------------------------- 视觉等高 5 步
function card(parent, x, y, n, title) {
  const f = frame(parent, "步骤 " + n + " " + title, x, y, 300, 250, PAL.surface000);
  f.strokes = paint(PAL.line200);
  f.strokeWeight = 1;
  const c = figma.createEllipse();
  c.resize(24, 24); c.x = 14; c.y = 16; c.fills = paint(PAL.ink900);
  f.appendChild(c);
  text(f, 26, 34, String(n), 10, "#FFFFFF", 600, "center");
  text(f, 46, 34, title, 11, PAL.ink900, 600);
  return f;
}

function pageHeight(parent) {
  const f = frame(parent, "视觉等高五步", 0, 560, 1000, 300, "#FFFFFF");
  const cols = [0, 330, 660];
  const rows = [0, 300];
  // 01 量外框
  let c = card(f, cols[0], rows[0], 1, "量外框");
  const g1 = logo(c, ORDER[0], 46, 34, 70);
  rect(c, 30, 66, g1.w + 8, 54, null, PAL.brand600, [4, 3]);
  hDim(c, 30, 30 + g1.w + 8, 140, "w0");
  text(c, 16, 210, "有效框 = 裁掉透明留白后的外框；记下 w0 / h0 / ρ0。", 8, PAL.ink700, 400);
  // 02 辅助框
  c = card(f, cols[1], rows[0], 2, "建等高辅助框");
  logo(c, PLATFORM, 48, 40, 66);
  [66, 90, 114].forEach(function (yy) { rect(c, 24, yy, 220, 1, PAL.brand600); });
  text(c, 16, 210, "三条参考线（上 / 中 / 下）+ 3H 宽度边界，先入带再缩放。", 8, PAL.ink700, 400);
  // 03 面积
  c = card(f, cols[2], rows[0], 3, "算可见图形面积");
  logo(c, ORDER[12], 44, 34, 64);
  text(c, 34, 210, "二值化网格统计墨迹像素：A = Σ 墨迹像素。", 8, PAL.ink700, 400);
  text(c, 34, 226, "平台标志 A平台 为唯一基准面积。", 8, PAL.ink500, 400);
  // 04 求系数
  c = card(f, cols[0], rows[1], 4, "求缩放系数");
  text(c, 16, 66, "s = √(A目标 / A标志)", 9, PAL.ink900, 600);
  text(c, 16, 82, "A目标 = 0.95 × A平台，s 限幅 0.80–1.15", 8, PAL.ink700, 400);
  [ORDER[6], ORDER[0], ORDER[16]].forEach(function (id, i) {
    const g = logo(c, id, 26, 16 + i * 96, 130);
    text(c, 16 + i * 96, 178, "h = " + dh(id).toFixed(1), 7.5, PAL.ink700, 500);
    text(c, 16 + i * 96, 190, "s = " + LOGOS[id].scale.toFixed(2), 7.5, PAL.brand600, 500);
  });
  // 05 光学复核
  c = card(f, cols[1], rows[1], 5, "光学复核");
  ["l01", "l03", "l05", "l13", "l16", "l18"].forEach(function (id, i) {
    logo(c, id, 16, 16 + (i % 3) * 92, 60 + Math.floor(i / 3) * 40);
  });
  text(c, 16, 160, "缩到 16px 复看：笔画粘连或不可辨即退回第 3 步。", 8, PAL.ink700, 400);
  text(c, 16, 176, "圆形 / 菱形 +4% 视觉面积补偿；纯字标下移 1–2px。", 8, PAL.ink700, 400);
  // 参数卡
  const p = frame(f, "参数", cols[2], rows[1], 300, 250, PAL.surface050);
  text(p, 18, 32, "参数与实测范围", 11, PAL.ink900, 600);
  const rowsSpec = [["平台基准面积 A平台", "0.52H²"], ["目标密度", "0.95 × A平台"], ["限幅区间", "0.80 – 1.15"],
                    ["显示高度区间", "55.5 – 71.6px"], ["触限幅个数", "0 / 18"], ["复核容差", "±3%"]];
  rowsSpec.forEach(function (r, i) {
    text(p, 18, 62 + i * 26, r[0], 8.5, PAL.ink500, 400);
    text(p, 282, 62 + i * 26, r[1], 9, PAL.ink900, 500, "end");
    rect(p, 18, 68 + i * 26, 264, 0.6, PAL.line200);
  });
  text(p, 18, 232, "完整实测表：data/visual-height-report.json", 7.5, PAL.ink500, 400);
  return f;
}
// ---------------------------------------------------------------- 标志墙组件
function cellComponent(w, h, pad, idx) {
  const c = figma.createComponent();
  c.name = "Cell/" + w + "×" + h;
  c.resize(w, h);
  c.fills = paint(PAL.surface000);
  c.strokes = paint("#DFE5EF");
  c.strokeWeight = 1;
  c.x = 0 + idx * 20; c.y = 1800;
  const slot = figma.createRectangle();
  slot.name = "slot";
  slot.resize(w - 2 * pad, h - 2 * pad);
  slot.x = pad; slot.y = pad;
  slot.fills = [];
  slot.strokes = paint(PAL.line200);
  slot.strokeWeight = 1;
  slot.dashPattern = [4, 4];
  c.appendChild(slot);
  const t = text(c, w / 2, h / 2 + 4, "标志", Math.max(9, h * 0.09), PAL.ink500, 500, "center");
  t.name = "slot-label";
  return c;
}

function wallComponent(ws, cell, x, y) {
  const W = ws.cols * ws.cellW + (ws.cols - 1) * ws.gutter;
  const HH = ws.rows * ws.cellH + (ws.rows - 1) * ws.gutter;
  const c = figma.createComponent();
  c.name = "Wall/" + ws.count + " 格（" + ws.cols + "×" + ws.rows + "）";
  c.resize(W, HH);
  c.fills = paint(PAL.surface050);
  c.x = x; c.y = y;
  let i = 0;
  for (let r = 0; r < ws.rows; r++) {
    for (let col = 0; col < ws.cols; col++) {
      const inst = cell.createInstance();
      c.appendChild(inst);
      inst.name = "Cell " + (i + 1);
      inst.x = col * (ws.cellW + ws.gutter);
      inst.y = r * (ws.cellH + ws.gutter);
      const lab = inst.findOne(function (n) { return n.name === "slot-label"; });
      if (lab) lab.characters = i < ORDER.length ? LOGOS[ORDER[i]].name : "空位";
      i++;
    }
  }
  return c;
}

// 真实填充示例（用占位标志本体，证明模板装得下内容且不改变格位）
function wallFilled(parent, count, ox, oy, ids) {
  const ws = SPEC.walls.filter(function (w) { return w.count === count; })[0];
  const W = ws.cols * ws.cellW + (ws.cols - 1) * ws.gutter;
  const HH = ws.rows * ws.cellH + (ws.rows - 1) * ws.gutter;
  const f = frame(parent, "标志墙 / " + count + " 填充示例", ox, oy, W, HH, PAL.surface050);
  let i = 0;
  for (let r = 0; r < ws.rows; r++) {
    for (let col = 0; col < ws.cols; col++) {
      const cx = col * (ws.cellW + ws.gutter);
      const cy = r * (ws.cellH + ws.gutter);
      rect(f, cx, cy, ws.cellW, ws.cellH, PAL.surface000, "#DFE5EF");
      const id = ids[i];
      if (id) {
        const maxH = ws.cellH * ws.maxLogoRatio;
        const maxW = ws.cellW - 2 * ws.padding;
        let hh = dh(id);
        let ww = LOGOS[id].width * hh;
        const k = Math.min(maxH / hh, maxW / ww);
        hh *= k; ww *= k;
        logo(f, id, hh, cx + (ws.cellW - ww) / 2, cy + (ws.cellH - hh) / 2);
      }
      i++;
    }
  }
  return f;
}

// ---------------------------------------------------------------- 不规范处理
function pageNonCompliant(parent, ox, oy) {
  const f = frame(parent, "不规范标志处理流程", ox, oy, 1060, 480, "#FFFFFF");
  const trig = SPEC.nonCompliant.triggers;
  trig.forEach(function (t, i) {
    const c = frame(f, "触发条件 " + (i + 1), i * 350, 0, 330, 130, PAL.surface000);
    c.strokes = paint(PAL.line200); c.strokeWeight = 1;
    rect(c, 16, 20, 3, 14, PAL.brand600);
    text(c, 26, 32, t.label, 11, PAL.ink900, 600);
    text(c, 16, 58, "判定：" + t.rule, 8, PAL.ink700, 400);
    text(c, 16, 78, "处理：" + t.handling, 8, PAL.ink700, 400);
  });
  SPEC.nonCompliant.flow.forEach(function (st, i) {
    const bx = i * 210;
    const c = frame(f, "流程 " + st.n + " " + st.title, bx, 156, 190, 96, PAL.surface050);
    const dot = figma.createEllipse();
    dot.resize(20, 20); dot.x = 12; dot.y = 12; dot.fills = paint(PAL.ink900);
    c.appendChild(dot);
    text(c, 22, 26, String(st.n), 9, "#FFFFFF", 600, "center");
    text(c, 38, 26, st.title, 10, PAL.ink900, 600);
    text(c, 12, 52, "执行：" + st.actor, 8, PAL.ink500, 400);
    text(c, 12, 68, st.detail.slice(0, 22), 7.5, PAL.ink700, 400);
    text(c, 12, 80, st.detail.slice(22, 48), 7.5, PAL.ink700, 400);
  });
  text(f, 0, 288, "修复不达标时的替代阶梯（逐级下降，不得跳级、不得自绘对方标志）", 10, PAL.ink900, 600);
  SPEC.nonCompliant.fallbackLadder.forEach(function (fd, i) {
    const y = 304 + i * 42;
    rect(f, 0, y, 700, 36, PAL.surface000, "#E7EBF2");
    text(f, 10, y + 22, String(fd.n), 9, PAL.brand600, 600);
    text(f, 30, y + 22, fd.label, 9.5, PAL.ink900, 500);
    text(f, 150, y + 22, fd.detail, 8, PAL.ink700, 400);
  });
  return f;
}

// ---------------------------------------------------------------- 清单
function pageInventory(parent, ox, oy) {
  const rows = DATA.report.rows;
  const f = frame(parent, "占位标志清单", ox, oy, 1060, 60 + rows.length * 22 + 60, "#FFFFFF");
  const heads = ["#", "中文名称", "英文名", "类型", "图形", "ρ", "h", "s", "限幅"];
  const colx = [0, 40, 160, 268, 330, 430, 520, 600, 690];
  heads.forEach(function (hd, i) { text(f, colx[i], 14, hd, 8, PAL.ink500, 500); });
  rect(f, 0, 20, f.width, 1, PAL.line200);
  rows.forEach(function (r, i) {
    const y = 40 + i * 22;
    const lg = LOGOS[r.id];
    if (i % 2 === 0) rect(f, -6, y - 13, f.width + 12, 22, PAL.surface050);
    const cells = ["0" + (i + 1), lg.name, lg.latin, lg.kind, lg.shape,
                   r.density.toFixed(3), r.displayHeight.toFixed(1) + "px", r.scale.toFixed(3), r.clamped ? "是" : "否"];
    cells.forEach(function (v, j) { text(f, colx[j], y, String(v), j === 1 ? 9 : 8, j === 1 ? PAL.ink900 : PAL.ink700, j === 1 ? 500 : 400); });
  });
  return f;
}

// ---------------------------------------------------------------- 入口
async function pickFonts() {
  const cands = [
    { r: { family: "Noto Sans SC", style: "Regular" }, m: { family: "Noto Sans SC", style: "Medium" }, b: { family: "Noto Sans SC", style: "Bold" } },
    { r: { family: "Source Han Sans CN", style: "Normal" }, m: { family: "Source Han Sans CN", style: "Medium" }, b: { family: "Source Han Sans CN", style: "Bold" } },
    { r: { family: "Microsoft YaHei", style: "Regular" }, m: { family: "Microsoft YaHei", style: "Bold" }, b: { family: "Microsoft YaHei", style: "Bold" } },
    { r: { family: "Inter", style: "Regular" }, m: { family: "Inter", style: "Medium" }, b: { family: "Inter", style: "Bold" } }
  ];
  for (let i = 0; i < cands.length; i++) {
    const c = cands[i];
    try {
      await figma.loadFontAsync(c.r);
      await figma.loadFontAsync(c.m);
      await figma.loadFontAsync(c.b);
      FR = c.r; FM = c.m; FB = c.b;
      HAS_CN = c.r.family !== "Inter";
      return c.r.family;
    } catch (e) { /* 继续尝试下一个字体 */ }
  }
  throw new Error("本机没有可用字体");
}

async function main() {
  const fontName = await pickFonts();
  const page = figma.createPage();
  page.name = "04 联合标识";
  figma.currentPage = page;
  try { page.backgrounds = paint("#FFFFFF"); } catch (e) {}

  text(page, 0, 48, "04 联合标识", 34, PAL.ink900, 600);
  text(page, 0, 82, "并列规则与合作方标志墙模板 · S2-BRAND-004 · v1.0.0", 12, PAL.ink700, 400);
  text(page, 0, 102, "H = " + H + "px，1X = H/2 = " + X + "px；所有间距一律写成 X 的倍数。字体：" + fontName + "。", 9, PAL.ink500, 400);
  rect(page, 0, 118, 1500, 1, PAL.line200);

  // A / B / C / D
  sectionTitle(page, 0, 152, "A 横向并列（中间竖分隔线）", "间距 1X = " + X + "px");
  lockupHorizontal(page, 40, 190, ORDER[0]);
  sectionTitle(page, 0, 396, "B 上下排列（中间横分隔线）", "行距 0.75X = 24px");
  lockupVertical(page, 40, 430);
  sectionTitle(page, 720, 152, "C 「×」联名", "× 高 0.5H，两侧各 0.75X");
  lockupCobrand(page, 760, 190);
  sectionTitle(page, 720, 396, "D 主办 / 协办 / 支持 三级", "高度比 1 : 0.75 : 0.625");
  lockupTier(page, 730, 430);

  // 视觉等高五步
  pageHeight(page);

  // 标志墙组件
  text(page, 0, 940, "标志墙组件（3 / 6 / 12 / 24 格）：单元格为嵌套组件实例，只换实例内容，网格参数不变。", 11, PAL.ink900, 600);
  const cells = {};
  SPEC.walls.forEach(function (ws, i) {
    const key = ws.cellW + "x" + ws.cellH;
    if (!cells[key]) cells[key] = cellComponent(ws.cellW, ws.cellH, ws.padding, i);
  });
  SPEC.walls.forEach(function (ws, i) {
    const cell = cells[ws.cellW + "x" + ws.cellH];
    const c = wallComponent(ws, cell, 40 + i * 300, 1780 + (i % 2) * 220);
    text(page, 40 + i * 300, 1760 + (i % 2) * 220, "Wall/" + ws.count + " · " + ws.cols + "×" + ws.rows + " · 单元 " + ws.cellW + "×" + ws.cellH, 8, PAL.ink500, 500);
  });

  // 填充示例
  wallFilled(page, 3, 40, 1000, ORDER.slice(0, 3));
  text(page, 40, 990, "填充示例 / 3：换入 3 个占位标志，单元格位置与尺寸不变。", 8.5, PAL.ink700, 400);
  wallFilled(page, 6, 40, 1230, ORDER.slice(0, 6));
  text(page, 40, 1220, "填充示例 / 6：三列两行，与 3 格共用同一单元格尺寸。", 8.5, PAL.ink700, 400);
  wallFilled(page, 12, 640, 1000, ORDER.slice(0, 12));
  text(page, 640, 990, "填充示例 / 12：4 列 3 行，240×120，内边距 20。", 8.5, PAL.ink700, 400);

  // 替换前后（3 格）
  wallFilled(page, 3, 40, 1520, ORDER.slice(3, 6));
  text(page, 40, 1510, "替换后 / 3：只换内容，格位与内边距完全一致。", 8.5, PAL.ink700, 400);

  // 处理流程 + 清单
  pageNonCompliant(page, 0, 2050);
  pageInventory(page, 0, 2600);

  figma.viewport.scrollAndZoomIntoView([page]);
  figma.notify("已生成页面「04 联合标识」：4 种并列 + 视觉等高 5 步 + 4 个标志墙组件 + 处理流程 + 18 行清单");
  figma.closePlugin();
}

main().catch(function (err) {
  figma.notify("生成失败：" + (err && err.message ? err.message : String(err)), { error: true, timeout: 15000 });
  figma.closePlugin();
});

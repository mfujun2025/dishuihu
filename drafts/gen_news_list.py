# -*- coding: utf-8 -*-
"""把新闻中心卡片预渲染为静态 HTML（无 JS 也可见，SEO 友好）"""
import os

BASE = r"D:\.workbuddy\2026-10-30-19-29-21\dishuihu"

NEWS = [
    (1, "dishuihu-fangwu-gonglue", "2026年滴水湖买房攻略：临港新片区置业全流程指南", "置业攻略", "2026-10-28", "预算、资格、选房、贷款、过户全流程拆解，首次置业临港必看。"),
    (2, "lingang-gouxian-zhengce", "临港新片区限购政策详解：外地人能在滴水湖买房吗？", "政策解读", "2026-10-25", "社保年限、人才引进、首套二套认定，一文看懂临港购房资格。"),
    (3, "dishuihu-ershoufang-liucheng", "滴水湖二手房交易流程：从看房到过户的完整指南", "交易指南", "2026-10-22", "签约、网签、资金监管、贷款、过户每一步要点与避坑提示。"),
    (4, "dishuihu-fangjia-zoushi", "临港新片区房价走势分析：滴水湖板块还有升值空间吗？", "市场分析", "2026-10-20", "从交通、产业、人口三维度分析滴水湖房价走势与置业窗口期。"),
    (5, "dishuihu-zufang-gonglue", "滴水湖租房指南：地铁16号线沿线高性价比租房攻略", "租房指南", "2026-10-15", "滴水湖、临港大道、芦潮港各板块租金对比与租房防骗技巧。"),
    (6, "shanghai-zhongxue-dongxiao-xuequfang", "上海中学东校周边学区房：临港教育配套全解析", "学区房", "2026-10-12", "临港新片区学校清单、学区划分规则与学区房选购建议。"),
    (7, "dishuihu-gaijin-zhiyuan", "滴水湖改善置业指南：三房四房怎么选？", "置业攻略", "2026-10-08", "户型、楼层、朝向、小区对比，改善置换的六个决策要点。"),
    (8, "nanhuizer-haijingfang", "南汇嘴海景房值得买吗？滨海置业优缺点全分析", "市场分析", "2026-10-05", "景观、配套、流动性与持有成本，海景房投资前必读。"),
    (9, "dishuihu-xinfang-ershoufang", "滴水湖买房选新房还是二手房？一文讲透两者的真实差异", "置业攻略", "2026-12-08", "价格、户型、配套、交付、贷款、学区六大维度对比，帮你理性决策。"),
    (10, "dishuihu-daikuan-yuegong", "滴水湖买房贷款全攻略：首付、利率、月供一次算清楚", "置业攻略", "2026-12-05", "首付比例、LPR利率、等额本息与本金、组合贷，附300万房源测算。"),
    (11, "lingang-rencai-luohu-goufang", "临港新片区人才引进与落户购房指南：新市民如何获得购房资格", "政策解读", "2026-12-02", "居转户缩短年限、人才引进、应届生打分落户与购房资格的关系。"),
    (12, "dishuihu-yanfang-zhuangxiu", "滴水湖收房验房与装修避坑指南：从拿到钥匙到安心入住", "交易指南", "2026-11-28", "验房清单、装修预算、施工避坑、环保验收，交付后的完整实操指南。"),
    (13, "dishuihu-shangpu-gongyu-touzi", "滴水湖商铺与公寓投资分析：租金回报、风险与选购要点", "市场分析", "2026-11-25", "租金回报率、空置风险、产权年限、流动性四维分析，附选购建议。"),
    (14, "dishuihu-maifang-shuifei", "滴水湖买房税费全解析：契税、增值税、个税到底交多少", "交易指南", "2026-12-10", "满五唯一、满二免征怎么算？一文讲清临港买房各项税费。"),
    (15, "lingang-jiaotong-tongqin", "临港新片区交通通勤全指南：16号线、两港快线与自驾路线", "置业攻略", "2026-12-08", "临港到市区通勤要多久？地铁、高速、通勤时间一次讲清。"),
    (16, "dishuihu-xinfang-yaohao", "滴水湖新房摇号认筹全攻略：积分怎么算、流程怎么走", "政策解读", "2026-12-05", "积分制、认筹、摇号、选房流程全拆解，临港打新族必看。"),
    (17, "lingang-jiaoyu-peitao", "临港新片区教育配套全景：从幼儿园到高中的学校资源梳理", "学区房", "2026-12-01", "临港学校资源、入学政策与购房择校要点一次讲清。"),
    (18, "dishuihu-kanjia-yijia", "滴水湖二手房砍价议价技巧：从挂牌价到成交价的谈判实战", "交易指南", "2026-11-28", "议价时机、话术与底线全解析，二手房谈判实战指南。"),
    (19, "dishuihu-guapai-chushou", "滴水湖二手房挂牌出售全攻略：定价、包装与快速成交技巧", "交易指南", "2026-12-11", "挂牌价怎么定才不贱卖？估值、房源包装、中介选择到议价签约全流程。"),
    (20, "dishuihu-zufang-hetong", "滴水湖租房合同与押金避坑全指南：签约前必看的15个细节", "租房指南", "2026-12-09", "押金退还条件、产权核验、维修责任，租房签约不踩雷。"),
    (21, "lingang-gongjijin-daikuan", "临港公积金贷款与组合贷完全攻略：额度、利率、办理流程一次讲清", "置业攻略", "2026-12-06", "公积金额度怎么算、组合贷怎么办、异地缴存能否用，一文讲透。"),
    (22, "dishuihu-louceng-chaoxiang", "滴水湖买房楼层与朝向怎么选？采光、通风、噪音一次讲透", "置业攻略", "2026-12-03", "中间楼层真的最好吗？南北通透差在哪？湖景房选高选低全解析。"),
    (23, "dishuihu-yanglao-zhiye", "滴水湖养老置业指南：适老化配套、就医便利与宜居板块选择", "市场分析", "2026-11-30", "退休后住临港合适吗？医疗、交通、适老化改造与宜居板块对比。"),
    (24, "lingang-chanye-renkou", "临港新片区产业与人口发展全景：读懂滴水湖房价背后的底层逻辑", "市场分析", "2026-12-12", "产业布局、人口结构与就业分布，看懂临港楼市的需求端。"),
    (25, "dishuihu-shangye-peitao", "滴水湖商业配套与商圈生活指南：购物、餐饮、休闲全解析", "置业攻略", "2026-12-10", "临港商业格局、菜场买菜、餐饮外卖与未来规划全盘点。"),
    (26, "dishuihu-fengshui-xuanfang", "滴水湖买房选房风水指南：楼层、朝向、户型禁忌理性解析", "置业攻略", "2026-12-08", "用居住科学解析选房民俗，分清哪些讲究值得重视。"),
    (27, "lingang-gongzufang-shenqing", "临港公租房与人才住房申请指南：新市民如何解决住房问题", "政策解读", "2026-12-05", "申请条件、材料流程、租期租金与从租到买的过渡路径。"),
    (28, "dishuihu-chanquan-hecha", "滴水湖二手房产权核查与交易风险防范：签约前必查的12项", "交易指南", "2026-12-02", "抵押查封、共有产权、户口学区、凶宅排查，签约前逐项核对。"),
    (29, "dishuihu-defanglv-gongtan", "滴水湖买房得房率与公摊面积全解析：套内面积一次算明白", "交易指南", "2026-12-18", "同样100平为何套内差10平？公摊包含哪些？附临港四大板块对比与收房复核方法。"),
    (30, "dishuihu-wuyefei-fuwu", "滴水湖物业费与小区物业服务指南：持有成本与选房判断", "置业攻略", "2026-12-16", "物业费包含什么？临港收费标准多少？物业公司如何影响房价与居住品质。"),
    (31, "lingang-tiqian-huandai", "临港房贷提前还款全攻略：缩期还是减月供？LPR时代怎么算", "政策解读", "2026-12-14", "提前还款能省多少利息？缩期还是减月供？附操作全流程与决策测算。"),
    (32, "dishuihu-zijin-jianguan", "滴水湖二手房资金监管与交易安全指南：全流程风控", "交易指南", "2026-12-12", "资金监管怎么运作？定金与订金有何区别？附常见资金诈骗套路识别。"),
    (33, "dishuihu-chewei-goumai", "滴水湖车位车库选购指南：产权与人防车位怎么选？买还是租", "市场分析", "2026-12-10", "产权车位和人防车位区别？临港车位行情？买车位还是租划算？附充电桩安装。"),
]

CATS = ["全部", "置业攻略", "政策解读", "交易指南", "市场分析", "租房指南", "学区房"]

cards = ""
for nid, slug, title, cat, date, desc in NEWS:
    cards += f'''      <a class="news-card" href="articles/{slug}.html" data-cat="{cat}">
        <div class="news-thumb"><img src="" data-img="news-{nid}" alt="{title}" loading="lazy"></div>
        <span class="news-cat">{cat}</span>
        <div class="news-body">
          <h3>{title}</h3>
          <p>{desc}</p>
          <div class="news-meta"><span>📅 {date}</span><span>💬 点击阅读全文</span></div>
        </div>
      </a>'''

filter_btns = "".join(
    f'<button data-c="{c}" class="{i == 0 and "on" or ""}">{c}</button>' for i, c in enumerate(CATS))

SCRIPT = '''<script src="js/common.js"></script>
<script>
initPage("news");

/* 图片占位图 */
document.querySelectorAll('[data-img]').forEach(img => {
  img.src = svgImage(img.dataset.img, "资讯", "");
});

/* 分类筛选（静态卡片，无 JS 时全部可见） */
var filter = document.getElementById("newsFilter");
filter.addEventListener("click", function(e) {
  var btn = e.target.closest("button");
  if (!btn) return;
  filter.querySelectorAll("button").forEach(function(b) { b.classList.remove("on"); });
  btn.classList.add("on");
  var cat = btn.dataset.c;
  document.querySelectorAll("#newsGrid .news-card").forEach(function(card) {
    card.style.display = (cat === "全部" || card.dataset.cat === cat) ? "" : "none";
  });
});
</script>
</body>
</html>
'''

html = (
    '<!DOCTYPE html>\n'
    '<html lang="zh-CN">\n'
    '<head>\n'
    '<meta charset="UTF-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    '<title>新闻中心 | 滴水湖房产网 - 临港新片区房产资讯、政策解读、置业攻略</title>\n'
    '<meta name="description" content="滴水湖房产新闻中心：临港新片区限购政策解读、滴水湖房价走势分析、二手房交易流程攻略、租房指南、学区房解析、海景房置业分析，专业房产资讯助您安心置业。">\n'
    '<meta name="keywords" content="滴水湖新闻,临港新片区政策,临港限购,滴水湖房价,二手房交易流程,滴水湖租房,学区房,海景房">\n'
    '<script type="application/ld+json">\n'
    '{\n'
    '  "@context": "https://schema.org",\n'
    '  "@type": "NewsAPISectionPage",\n'
    '  "name": "滴水湖房产新闻中心",\n'
    '  "description": "临港新片区房产资讯、政策解读与置业攻略",\n'
    '  "url": "https://xn--1rwm9brn.cn/news.html",\n'
    '  "publisher": {"@type": "Organization", "name": "滴水湖房产", "url": "https://xn--1rwm9brn.cn/"}\n'
    '}\n'
    '</script>\n'
    '</head>\n'
    '<body>\n'
    '<header id="site-header"></header>\n'
    '\n'
    '<div class="container">\n'
    '  <div class="breadcrumb"><a href="index.html">首页</a><span>/</span>新闻中心</div>\n'
    '</div>\n'
    '\n'
    '<section class="section" style="padding-top:18px">\n'
    '  <div class="container">\n'
    '    <div class="section-head">\n'
    '      <div class="eyebrow">NEWS CENTER</div>\n'
    '      <h2>新闻中心 · 置业资讯</h2>\n'
    '      <p>临港新片区政策解读、市场分析、交易攻略，专业内容助您安心买房卖房</p>\n'
    '    </div>\n'
    '\n'
    '    <div class="news-filter" id="newsFilter">' + filter_btns + '</div>\n'
    '    <div class="house-grid" id="newsGrid">\n'
    + cards +
    '\n    </div>\n'
    '  </div>\n'
    '</section>\n'
    '\n'
    '<footer id="site-footer"></footer>\n'
    '\n'
    '<style>\n'
    '.news-card{background:#fff;border-radius:14px;overflow:hidden;box-shadow:var(--shadow);transition:transform .22s,box-shadow .22s;display:flex;flex-direction:column}\n'
    '.news-card:hover{transform:translateY(-4px);box-shadow:var(--shadow-lg)}\n'
    '.news-thumb{aspect-ratio:16/9;background:var(--lake-200)}\n'
    '.news-thumb img{width:100%;height:100%;object-fit:cover}\n'
    '.news-cat{display:inline-block;font-size:12px;font-weight:700;color:var(--lake-700);background:var(--lake-100);border:1px solid var(--lake-200);padding:3px 10px;border-radius:6px;margin:14px 0 0 16px}\n'
    '.news-body{padding:0 16px 18px;flex:1;display:flex;flex-direction:column}\n'
    '.news-card h3{font-size:16px;color:var(--lake-900);line-height:1.5;margin-top:10px}\n'
    '.news-card:hover h3{color:var(--lake-700)}\n'
    '.news-card p{font-size:13px;color:var(--ink-2);margin-top:8px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}\n'
    '.news-meta{display:flex;gap:12px;margin-top:auto;padding-top:12px;font-size:12.5px;color:var(--ink-3)}\n'
    '.news-filter button{padding:7px 16px;border-radius:999px;border:1.5px solid var(--line);background:#fff;cursor:pointer;font-size:14px;font-family:inherit;color:var(--ink-2)}\n'
    '.news-filter button.on{background:var(--lake-600);border-color:var(--lake-600);color:#fff}\n'
    '</style>\n'
    '\n'
    + SCRIPT
)

with open(os.path.join(BASE, "news.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("news.html regenerated with static cards:", len(NEWS), "articles")

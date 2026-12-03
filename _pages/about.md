---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@google-scholar-stats/gs_data_shieldsio.json" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/google-scholar-stats/gs_data_shieldsio.json" %}
{% endif %}

<span class='anchor' id='about-me'></span>

<h1><span class="i18n-en">About Me</span><span class="i18n-zh">关于我</span></h1>

<div class="i18n-en-block" markdown="1">

I am an Associate Professor / Associate Research Fellow at the [College of Transportation, Tongji University](https://tjjt.tongji.edu.cn/). My research lies at the intersection of **road engineering** and **intelligent computing**, with a focus on **Infrastructures Enable Automated-driving (IEA)** and the resilient, safe perception and proactive protection of transportation infrastructure in integrated ground-air mobility scenarios.

I was selected for the National Postdoctoral Fellowship Program and the Shanghai Super Postdoctoral Program. I currently serve as a Youth Committee Member of the Smart Highway Committee of the World Transport Convention (WTC), a technical committee member of the Transportation Research Board (TRB), and a Guest Editor for *Applied Sciences*. I also serve as a reviewer for more than 20 leading journals, including *Automation in Construction*, *Computer-Aided Civil and Infrastructure Engineering*, *Transportation Research Part C*, *International Journal of Pavement Engineering*, and *China Journal of Highway and Transport*.

I have published more than 40 papers in high-impact journals and conferences, including *Automation in Construction*, *Transportation Research Part C*, and *IEEE Transactions on Intelligent Transportation Systems*. Several papers have been selected as an IEEE ITSM cover paper, an ESI Highly Cited Paper (top 1%), and an ESI Hot Paper (top 0.1%). My research has been recognized as a major scientific and technological achievement by the Ministry of Transport of China, and a global open dataset jointly developed with Stanford University was published in *Scientific Data*, a Nature Portfolio journal.

My work has led to more than 20 authorized patents in China, the United States, the United Kingdom, and under the PCT system, with technology transfer and industrial applications exceeding RMB 10 million. Related achievements have received major provincial, ministerial, and industry awards, including the Shanghai Municipal Science and Technology Progress Award (First Prize), Shaanxi Provincial Science and Technology Progress Award (Second Prize), China Highway Society Science and Technology Awards (First and Second Prizes), China Highway Construction Industry Association Science and Technology Award (Special Prize), China Intelligent Transportation Systems Association Science and Technology Award (Second Prize), and China Industry-University-Research Cooperation Innovation Award (Second Prize).

In student training, I have supervised undergraduate and graduate students who won honors including the First Prize in the National Transportation Science and Technology Competition, the SODIC Global Open Data Application Challenge championship in the inspection algorithm track, the First Prize in the China Graduate Smart City Technology and Creative Design Competition, and the Silver Award in the China International College Students' Innovation Competition.

</div>
<div class="i18n-zh-block" markdown="1">

我是同济大学交通运输工程学院副教授 / 副研究员，主要从事**道路工程与智能计算交叉研究**，聚焦**基础设施使能自动驾驶**（IEA, Infrastructures Enable Automated-driving）以及陆空协同场景下交通基础设施韧性安全认知与主动保障。

入选国家资助博士后研究人员计划、上海市“超级博士后”。现担任世界交通运输大会（WTC）智慧公路委员会青年委员、美国交通运输研究委员会（TRB）技术委员、《Applied Sciences》期刊客座编辑，并受邀担任 *Automation in Construction*、*Computer-Aided Civil and Infrastructure Engineering*、*Transportation Research Part C*、*International Journal of Pavement Engineering*、《中国公路学报》等 20 余种国内外高水平期刊审稿人。

在 *Automation in Construction*、*Transportation Research Part C*、*IEEE Transactions on Intelligent Transportation Systems* 等高水平期刊与会议发表论文 40 余篇。多项研究成果入选 IEEE ITSM 封面论文、ESI 全球前 1% 高被引论文、前 0.1% 热点论文，并获交通运输部重大科技成果认定；联合斯坦福大学在 Nature 旗下期刊 *Scientific Data* 发布全球公开数据集。

相关成果已获中国、美国、英国及 PCT 国际专利授权 20 余项，完成科技成果转化与产业化应用超千万元。研究成果获上海市科技进步一等奖、陕西省科技进步二等奖、中国公路学会科学技术一等奖 / 二等奖、中国公路建设行业协会科学技术特等奖、中国智能交通协会科学技术二等奖、中国产学研合作创新二等奖等省部级与行业重要奖励。

在人才培养方面，指导本科生和研究生多次获得全国交通科技大赛一等奖、SODIC 全球开放数据应用巡查算法分赛道冠军、中国研究生智慧城市技术与创意设计大赛一等奖、全国“互联网+”大学生创新创业大赛银奖等荣誉。

</div>

<a href="mailto:13liys@tongji.edu.cn">✉️ 13liys@tongji.edu.cn</a> &nbsp;|&nbsp;
<a href="https://scholar.google.com/citations?user=LcK-Ic0AAAAJ">Google Scholar</a> &nbsp;|&nbsp;
<a href="https://orcid.org/0000-0002-7424-1937">ORCID</a>

---

<h1 id="-news">🔥 <span class="i18n-en">News</span><span class="i18n-zh">新闻动态</span></h1>

<div class="i18n-en-block" markdown="1">

<div class="news-feature-grid">
  {% assign featured_news = site.data.news | where: "featured", true %}{% for item in featured_news %}{% include news-card.html lang="en" %}{% endfor %}
</div>

### More Updates

{% assign updates = site.data.news | where: "featured", false %}{% for item in updates %}
- {{ item.text.en }}
{% endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

<div class="news-feature-grid">
  {% assign featured_news = site.data.news | where: "featured", true %}{% for item in featured_news %}{% include news-card.html lang="zh" %}{% endfor %}
</div>

### 更多动态

{% assign updates = site.data.news | where: "featured", false %}{% for item in updates %}
- {{ item.text.zh }}
{% endfor %}

</div>

---

<h1 id="-publications">📝 <span class="i18n-en">Publications</span><span class="i18n-zh">发表论文</span></h1>

<div class="i18n-en-block" markdown="1">
*\* = corresponding author; † = equal contribution. Full list on [Google Scholar](https://scholar.google.com/citations?user=LcK-Ic0AAAAJ).*
</div>
<div class="i18n-zh-block" markdown="1">
*\* = 通讯作者；† = 共同第一作者。完整列表见 [Google Scholar](https://scholar.google.com/citations?user=LcK-Ic0AAAAJ)。*
</div>

<style>
.page__content .pub-a-list {display:block;--pub-blue:#214e89;--pub-muted:#43586c;--pub-line:#dce5ee}
.page__content .pub-a-list .pub-a-card {display:grid;grid-template-columns:minmax(0,42%) minmax(0,1fr);gap:clamp(12px,2.4vw,34px);align-items:center;border-bottom:1px solid var(--pub-line);padding:clamp(12px,1.6vw,23px) 6px;margin:0;background:none}
.page__content .pub-a-list figure {margin:0;position:relative;min-width:0;display:block}
.page__content .pub-a-list .pub-figure {display:block;text-decoration:none}
.page__content .pub-a-list img {width:100%;height:auto;display:block;background:#f2f7fc;border:1px solid #dce6ef;border-radius:6px;box-shadow:0 3px 9px #183e6626}
.page__content .pub-a-list figcaption {margin-top:.28rem;font-size:.71rem;line-height:1.35;color:#516477}
.page__content .pub-a-list .pub-year {position:absolute;left:-7px;top:-.3rem;background:#104783;color:white;font-weight:750;line-height:1.1;padding:.25em .62em;font-size:.82rem;pointer-events:none}
.page__content .pub-a-list .pub-journal {color:#395b7c;font-size:.88rem;font-weight:675}
.page__content .pub-a-list .pub-title {margin:.32em 0 .33em;font:700 clamp(1rem,1.55vw,1.31rem)/1.3 "Source Sans 3",system-ui,sans-serif}
.page__content .pub-a-list .pub-title a {color:var(--pub-blue);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:2px}
.page__content .pub-a-list .pub-authors {color:#3b4c5a;font-size:.87rem;line-height:1.4}
.page__content .pub-a-list .pub-summary {color:var(--pub-muted);font-size:.85rem;line-height:1.42;margin:.35em 0 0}
.page__content .pub-a-list .pub-notes {font-size:.68rem;line-height:1.42;display:flex;flex-wrap:wrap;align-items:center;column-gap:.65em;row-gap:.2em;margin:.55em 0 0;color:#516477}
.page__content .pub-new {display:inline-flex;align-items:center;gap:.19em;color:#a6410c;background:#fff0e4;border:1px solid #f1d3b7;border-radius:6px;padding:.12em .4em;font:780 .66rem/1.35 system-ui,sans-serif;letter-spacing:.04em;white-space:nowrap;vertical-align:.15em;margin-right:.35em}
.page__content .pub-new[hidden]{display:none!important}
@media(max-width:650px){.page__content .pub-a-list .pub-a-card{grid-template-columns:minmax(0,35%) minmax(0,1fr);gap:10px;align-items:start;padding:12px 3px}.page__content .pub-a-list .pub-title{font-size:.9rem}.page__content .pub-a-list .pub-journal,.page__content .pub-a-list .pub-authors,.page__content .pub-a-list .pub-summary{font-size:.73rem}.page__content .pub-a-list figcaption,.page__content .pub-a-list .pub-year{font-size:.62rem}.page__content .pub-a-list .pub-year{left:-3px}.page__content .pub-new{font-size:.54rem}}


.page__content .pub-a-list .pub-a-card{grid-template-columns:minmax(0,47%) minmax(0,1fr);align-items:center;padding:21px 0;gap:clamp(10px,2.25vw,31px);border-color:#d9dfe6}
.page__content .pub-a-list .pub-a-card figure{padding:7px;background:white;border:1px solid #dbe2e9}
.page__content .pub-a-list .pub-a-card figcaption{color:#4a596c;margin:.38rem 0 0;padding:.25rem 0 0;border-top:1px solid #edf0f3}
.page__content .pub-a-list .pub-text{grid-template-columns:1fr;padding:14px 0}
.figure-pending{font-size:.72rem;color:#556475;margin:.35em 0 0}

#paper-figure{width:min(96vw,1280px);max-width:none;max-height:95dvh;border:1px solid #cad5df;padding:12px;background:#fff;border-radius:8px}
#paper-figure::backdrop{background:#0c2036a8}#paper-figure img{display:block;width:100%;height:100%;max-height:81dvh;object-fit:contain}
#paper-figure button{display:block;margin:0 0 7px auto;color:#153d62;background:#edf5fd;border:1px solid #c6d8ec;border-radius:6px;padding:5px 12px}
@media(max-width:650px){.page__content .pub-a-list .pub-a-card{grid-template-columns:1fr;padding:13px 0;gap:8px}.page__content .pub-a-list .pub-a-card figure img{max-height:225px}}


.page__content .pub-a-list .pub-a-card{display:grid;grid-template-columns:minmax(0,43%) minmax(0,1fr);gap:clamp(12px,2.45vw,30px);align-items:center;margin:0;padding:22px 5px 20px;border-bottom:1px solid #e0e6ec;background:white}
.page__content .pub-a-list .pub-a-card figure{position:relative;margin:0;min-width:0;padding:0;background:#fff;border:0;overflow:visible}
.page__content .a-img{display:flex;align-items:center;justify-content:center;width:100%;aspect-ratio:2.36;background:white;border:1px solid #dce4ee;border-radius:6px;box-shadow:0 3px 8px #183e661d;padding:3px;cursor:zoom-in;color:inherit}
.page__content .pub-a-list .a-img img{display:block;max-width:100%;max-height:100%;width:100%;height:100%;object-fit:contain;border-radius:4px;background:white;border:0;box-shadow:none}
.page__content .a-year{position:absolute;top:.55rem;left:-7px;color:white;background:#104783;padding:.20rem .62rem;font-weight:740;font-size:.85rem;line-height:1.25;pointer-events:none}
.page__content .pub-journal{color:#385773;font-size:.89rem;font-weight:675}
.page__content .pub-title{font:700 clamp(1rem,1.55vw,1.28rem)/1.29 system-ui,sans-serif;margin:.36rem 0 .32rem}
.page__content .pub-title a{color:#214e89;text-underline-offset:.12em;text-decoration-thickness:1px}
.page__content .a-feature{margin:.42rem 0 0;font-size:.86rem;color:#4e6070}
.page__content .pub-new{margin-right:.36em}
.page__content .pub-a-list .pub-notes:empty{display:none}
@media(max-width:650px){.page__content .pub-a-list .pub-a-card{grid-template-columns:minmax(0,36%) minmax(0,1fr);gap:10px;align-items:start;padding:12px 3px}.page__content .pub-title{font-size:.86rem}.page__content .pub-journal,.page__content .pub-authors,.page__content .a-feature{font-size:.71rem}.page__content .a-year{font-size:.59rem;left:-2px;top:.24rem}}
.page__content .pub-citations {font-variant-numeric:tabular-nums;white-space:nowrap;color:#516477}
.page__content .pub-citation-source{font-size:.78rem;color:#516477;margin:.1rem 0 .6rem}
</style>

<h2 id="selected-first-corresponding"><span class="i18n-en">Selected First / Corresponding Author Papers</span><span class="i18n-zh">第一/通讯作者精选论文</span></h2>

<p class="pub-citation-source"><span class="i18n-en">Google Scholar, checked 30 Nov 2026. — = citation count not displayed.</span><span class="i18n-zh">引用数据：Google Scholar（2026 年 11 月 30 日核对）。「—」表示未显示引用次数。</span></p>
<div class="pub-a-list">
{% assign primary_papers = site.data.publications | where: "group", "primary" %}{% for paper in primary_papers %}{% include publication-card.html %}{% endfor %}
</div>

## <span class="i18n-en">Selected Collaborative Papers</span><span class="i18n-zh">合作论文精选</span>

<div class="i18n-en-block" markdown="1">

| Year | Title | Journal | Role |
|------|-------|---------|------|
{%- assign collaborative_papers = site.data.publications | where: "group", "collaborative" %}{% for paper in collaborative_papers %}
| {{ paper.issue_year }} | {% include publication-new.html paper=paper %}{% if paper.doi %}[{{ paper.title_original }}](https://doi.org/{{ paper.doi }}){% else %}{{ paper.title_original }}{% endif %} | *{{ paper.venue }}* | {{ paper.role.en }} |
{%- endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 题目 | 期刊 | 角色 |
|------|-------|---------|------|
{%- assign collaborative_papers = site.data.publications | where: "group", "collaborative" %}{% for paper in collaborative_papers %}
| {{ paper.issue_year }} | {% include publication-new.html paper=paper %}{% if paper.doi %}[{{ paper.title_original }}](https://doi.org/{{ paper.doi }}){% else %}{{ paper.title_original }}{% endif %} | *{{ paper.venue }}* | {{ paper.role.zh }} |
{%- endfor %}

</div>

<details>
<summary>📋 <span class="i18n-en">Chinese Journal Papers (EI / 核心)</span><span class="i18n-zh">中文期刊论文（EI / 核心）</span></summary>

{% assign paper = site.data.publications | where: "id", "publication-chinese-1" | first %}
- {{ paper.citation_text }}
{% assign paper = site.data.publications | where: "id", "publication-chinese-2" | first %}
- {{ paper.citation_text }}
{% assign paper = site.data.publications | where: "id", "publication-chinese-3" | first %}
- {{ paper.citation_text }}

</details>

---

<h1 id="-awards--honors">🏅 <span class="i18n-en">Awards &amp; Honors</span><span class="i18n-zh">奖项与荣誉</span></h1>


<dialog id="paper-figure" aria-label="Paper figure"><button type="button" id="paper-figure-close">关闭 / Close</button><img alt=""></dialog>
<script>
(function () {
 const today=new Intl.DateTimeFormat('sv-SE',{timeZone:'Asia/Shanghai',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
 for(const tag of document.querySelectorAll('.pub-new[data-online-date]')) { const start=Date.parse(tag.dataset.onlineDate+'T00:00:00Z'); const age=(Date.parse(today+'T00:00:00Z')-start)/86400000; tag.hidden=!(age>=0 && age<180); }
}());
</script>
<script>
(()=>{const dialog=document.querySelector('#paper-figure'),i=dialog.querySelector('img');document.querySelectorAll('.a-img').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();i.src=a.querySelector('img').src;i.alt=a.querySelector('img').alt;dialog.showModal();}));document.querySelector('#paper-figure-close').onclick=()=>dialog.close();})();
</script>

## <span class="i18n-en">Scientific &amp; Technology Awards</span><span class="i18n-zh">科技奖项</span>

<div class="i18n-en-block" markdown="1">

| Year | Award | Level | Organization | Role |
|------|-------|-------|--------------|------|
| 2025 | Shaanxi Provincial Science and Technology Progress Award | **Second Prize** | 中共陕西省委、陕西省人民政府 | 5th Contributor |
| 2025 | China Highway Construction Industry Association Science and Technology Progress Award | **Special Prize** | 中国公路建设行业协会 | 5th Contributor |
| 2025 | China ITS Association S&T Progress Award | **Second Prize** | 中国智能交通协会 | 3rd Contributor |
| 2024 | China Highway Association S&T Progress Award | **First Prize** | 中国公路学会 | 6th Contributor |
| 2024 | China Highway Association S&T Progress Award | **Second Prize** | 中国公路学会 | 5th Contributor |
| 2020 | Shanghai Municipal Science and Technology Progress Award | **First Prize** | 上海市人民政府 | 13th Contributor |
| 2020 | China CIIF Innovation Leading Award | — | 中国国际工业博览会 | Contributor |
| 2019 | China Industry-University-Research Cooperation Innovation Award | Second Prize | 中国产学研合作促进会 | 9th Contributor |
| 2020 | China Invention Association Innovation Award | **Gold Award** | 中国发明协会 | Contributor |

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 奖项 | 等级 | 授予单位 | 角色 |
|------|-------|-------|--------------|------|
| 2025 | 陕西省科学技术进步奖 | **二等奖** | 中共陕西省委、陕西省人民政府 | 第5完成人 |
| 2025 | 中国公路建设行业协会科学技术进步奖 | **特等奖** | 中国公路建设行业协会 | 第5完成人 |
| 2025 | 中国智能交通协会科学技术进步奖 | **二等奖** | 中国智能交通协会 | 第3完成人 |
| 2024 | 中国公路学会科学技术进步奖 | **一等奖** | 中国公路学会 | 第6完成人 |
| 2024 | 中国公路学会科学技术进步奖 | **二等奖** | 中国公路学会 | 第5完成人 |
| 2020 | 上海市科学技术进步奖 | **一等奖** | 上海市人民政府 | 第13完成人 |
| 2020 | 中国国际工业博览会创新引领奖 | — | 中国国际工业博览会 | 完成人 |
| 2019 | 中国产学研合作促进会创新奖 | 二等奖 | 中国产学研合作促进会 | 第9完成人 |
| 2020 | 中国发明协会创新奖 | **金奖** | 中国发明协会 | 完成人 |

</div>

## <span class="i18n-en">Competition Awards</span><span class="i18n-zh">竞赛奖项</span>

<div class="i18n-en-block" markdown="1">

| Year | Competition | Award | Role |
|------|-------------|-------|------|
| 2023 | 首届"兴智杯"全国人工智能创新应用大赛 | **First Prize** | **2nd contributor** |
| 2023 | CCF大数据与计算智能大赛 | **First Prize** | **1st contributor** |
| 2024 | 2024高等院校发明选拔赛 | **Gold Award** | 2nd contributor |
| 2024 | 第二届"上港杯"长三角智能交通创新技术应用大赛 | Second Prize | **1st contributor** |
| 2020 | 第二届长三角数据开放创新应用大赛 | **First Prize** | **1st contributor** |
| 2016 | 第十一届全国大学生交通科技大赛 | **First Prize** | **1st student** |

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 竞赛 | 奖项 | 角色 |
|------|-------------|-------|------|
| 2023 | 首届"兴智杯"全国人工智能创新应用大赛 | **一等奖** | **第2完成人** |
| 2023 | CCF大数据与计算智能大赛 | **一等奖** | **第1完成人** |
| 2024 | 2024高等院校发明选拔赛 | **金奖** | 第2完成人 |
| 2024 | 第二届"上港杯"长三角智能交通创新技术应用大赛 | 二等奖 | **第1完成人** |
| 2020 | 第二届长三角数据开放创新应用大赛 | **一等奖** | **第1完成人** |
| 2016 | 第十一届全国大学生交通科技大赛 | **一等奖** | **第1学生** |

</div>

## <span class="i18n-en">Academic Honors</span><span class="i18n-zh">学术荣誉</span>

<div class="i18n-en-block" markdown="1">

| Year | Honor | Organization |
|------|-------|--------------|
| 2023 | Shanghai Outstanding Graduate (2023 cohort) | Shanghai Municipal Education Commission |
| 2023 | Outstanding Doctoral Dissertation, Tongji University | Tongji University |
| 2023–2026 | Youth Committee Member, World Transportation Congress (WTC) | WTC Executive Committee |
| 2021 | National Government Scholarship for Overseas Study (CSC) | 国家留学基金委 |
| 2020 | National Scholarship for Ph.D. Students | Ministry of Education, China |
| 2020 | Outstanding Student Pacesetter, Tongji University | Tongji University |

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 荣誉 | 授予单位 |
|------|-------|--------------|
| 2023 | 上海市优秀毕业生（2023届） | 上海市教育委员会 |
| 2023 | 同济大学优秀博士学位论文 | 同济大学 |
| 2023–2026 | 世界交通运输大会（WTC）青年委员会委员 | WTC执行委员会 |
| 2021 | 国家公派留学奖学金（CSC） | 国家留学基金委 |
| 2020 | 博士研究生国家奖学金 | 中华人民共和国教育部 |
| 2020 | 同济大学优秀学生标兵 | 同济大学 |

</div>

---

<h1 id="-patents">🔬 <span class="i18n-en">Patents</span><span class="i18n-zh">专利</span></h1>

## <span class="i18n-en">International Patents</span><span class="i18n-zh">国际专利</span>

<div class="i18n-en-block" markdown="1">

| Patent No. | Title | Country | Year | Role |
|-----------|-------|---------|------|------|
| US 11,447,150 B2 | Comfort-based self-driving planning method | 🇺🇸 USA | 2022 | **2nd inventor** |
| GB2569750 | Comfort-based self-driving planning method | 🇬🇧 UK | 2021 | **2nd inventor** |
| GB2589272 | A method for creating a prediction model of driving comfort | 🇬🇧 UK | 2021 | **2nd inventor** |

</div>
<div class="i18n-zh-block" markdown="1">

| 专利号 | 题目 | 国家 | 年份 | 角色 |
|-----------|-------|---------|------|------|
| US 11,447,150 B2 | 基于舒适度的自动驾驶规划方法 | 🇺🇸 美国 | 2022 | **第2发明人** |
| GB2569750 | 基于舒适度的自动驾驶规划方法 | 🇬🇧 英国 | 2021 | **第2发明人** |
| GB2589272 | 一种驾驶舒适度预测模型构建方法 | 🇬🇧 英国 | 2021 | **第2发明人** |

</div>

## <span class="i18n-en">Chinese Invention Patents (Selected)</span><span class="i18n-zh">中国发明专利（部分）</span>

<div class="i18n-en-block" markdown="1">

| Patent No. | Title | Year | Role |
|-----------|-------|------|------|
| ZL 2024 1 1527641.2 | 一种沥青路面集料剥落评价及松散趋势度量方法 | 2025 | **1st inventor** |
| ZL 2017 8 0036525.2 | 一种基于舒适度的自动驾驶行驶规划方法 | 2021 | **2nd inventor** |
| ZL 2024 1 1721196.3 | 一种基于物流车辆数据的大规模路面性能劣化跟踪方法 | 2025 | 4th inventor |
| ZL 2021 1 0215728.6 | 一种基于关联规则分析的道路深层病害预警方法 | 2023 | 3rd inventor |
| ZL 2016 8 0085639.1 | 一种基于舒适度的自动驾驶车速控制方法 (PCT) | 2021 | 3rd inventor |

</div>
<div class="i18n-zh-block" markdown="1">

| 专利号 | 题目 | 年份 | 角色 |
|-----------|-------|------|------|
| ZL 2024 1 1527641.2 | 一种沥青路面集料剥落评价及松散趋势度量方法 | 2025 | **第1发明人** |
| ZL 2017 8 0036525.2 | 一种基于舒适度的自动驾驶行驶规划方法 | 2021 | **第2发明人** |
| ZL 2024 1 1721196.3 | 一种基于物流车辆数据的大规模路面性能劣化跟踪方法 | 2025 | 第4发明人 |
| ZL 2021 1 0215728.6 | 一种基于关联规则分析的道路深层病害预警方法 | 2023 | 第3发明人 |
| ZL 2016 8 0085639.1 | 一种基于舒适度的自动驾驶车速控制方法 (PCT) | 2021 | 第3发明人 |

</div>

<div class="i18n-en-block" markdown="1">
*Total: 10 Chinese invention patents, 1 US patent, 2 UK patents.*
</div>
<div class="i18n-zh-block" markdown="1">
*共计：中国发明专利10项，美国专利1项，英国专利2项。*
</div>

---

<h1 id="-education">🎓 <span class="i18n-en">Education</span><span class="i18n-zh">教育经历</span></h1>

<div class="i18n-en-block" markdown="1">

- **Ph.D.** in Transportation Engineering, Tongji University, 2023
  - Dissertation: *基于激光点云数据的道路预防性养护性能评估方法研究*
  - Advisor: Prof. Yuchuan Du &nbsp;|&nbsp; Award: Outstanding Doctoral Dissertation
- **B.Eng.** in Traffic Engineering, Tongji University, 2017

</div>
<div class="i18n-zh-block" markdown="1">

- **博士** 交通运输工程，同济大学，2023年
  - 论文：*基于激光点云数据的道路预防性养护性能评估方法研究*
  - 导师：杜豫川教授 &nbsp;|&nbsp; 荣誉：优秀博士学位论文
- **本科** 交通工程，同济大学，2017年

</div>

---

<h1 id="-professional-service">💼 <span class="i18n-en">Professional Service</span><span class="i18n-zh">学术服务</span></h1>

<div class="i18n-en-block" markdown="1">

- **Youth Committee Member**, Intelligent Highway — Advanced Sensing and Digital Infrastructure Committee, World Transportation Congress (WTC), 2023–2026
- **Reviewer** for journals including: *Automation in Construction*, *IEEE TITS*, *Computer-Aided Civil and Infrastructure Engineering*, *Transportation Research Part C*, *IJPE*, etc.

</div>
<div class="i18n-zh-block" markdown="1">

- 世界交通运输大会（WTC）智能公路——先进感知与数字基础设施委员会**青年委员会委员**，2023–2026年
- 担任以下期刊**审稿人**：《建设自动化》、*IEEE TITS*、《计算机辅助土木与基础设施工程》、《交通研究C辑》、*IJPE* 等

</div>

---

<h1 id="-media-coverage">📰 <span class="i18n-en">Media Coverage</span><span class="i18n-zh">媒体报道</span></h1>

<div class="i18n-en-block" markdown="1">

- **Zhejiang TV** (浙江卫视), 2023 — Featured in a segment on road detection systems and urban road risk management platforms.
- **China Transport News** (中国交通报), 2025-04-03 — Coverage on AI-based road inspection (云路助手), p.5 Education & Talent section.

</div>
<div class="i18n-zh-block" markdown="1">

- **浙江卫视**，2023年 — 在道路检测系统与城市道路风险管理平台专题节目中受到报道。
- **中国交通报**，2025-04-03 — 报道 AI 智能道路检测产品"云路助手"，第5版教育人才专栏。

</div>

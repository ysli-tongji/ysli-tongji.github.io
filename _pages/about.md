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

{{ site.data.profile.biography.en }}

</div>
<div class="i18n-zh-block" markdown="1">

{{ site.data.profile.biography.zh }}

</div>

<a href="mailto:{{ site.data.profile.email }}">✉️ {{ site.data.profile.email }}</a> &nbsp;|&nbsp;
<a href="{{ site.data.profile.scholar_url }}">Google Scholar</a> &nbsp;|&nbsp;
<a href="{{ site.data.profile.orcid_url }}">ORCID</a>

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
*\* = corresponding author; † = equal contribution. Full list on [Google Scholar]({{ site.data.profile.scholar_url }}).*
</div>
<div class="i18n-zh-block" markdown="1">
*\* = 通讯作者；† = 共同第一作者。完整列表见 [Google Scholar]({{ site.data.profile.scholar_url }})。*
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
{%- assign entries = site.data.awards | where: "group", "science" %}{% for entry in entries %}
| {{ entry.year }} | {% if entry.name_emphasis.en %}**{% endif %}{{ entry.name.en }}{% if entry.name_emphasis.en %}**{% endif %} | {% if entry.level_emphasis.en %}**{% endif %}{{ entry.level.en }}{% if entry.level_emphasis.en %}**{% endif %} | {% if entry.organization_emphasis.en %}**{% endif %}{{ entry.organization.en }}{% if entry.organization_emphasis.en %}**{% endif %} | {% if entry.role_emphasis.en %}**{% endif %}{{ entry.role.en }}{% if entry.role_emphasis.en %}**{% endif %} |
{%- endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 奖项 | 等级 | 授予单位 | 角色 |
|------|-------|-------|--------------|------|
{%- assign entries = site.data.awards | where: "group", "science" %}{% for entry in entries %}
| {{ entry.year }} | {% if entry.name_emphasis.zh %}**{% endif %}{{ entry.name.zh }}{% if entry.name_emphasis.zh %}**{% endif %} | {% if entry.level_emphasis.zh %}**{% endif %}{{ entry.level.zh }}{% if entry.level_emphasis.zh %}**{% endif %} | {% if entry.organization_emphasis.zh %}**{% endif %}{{ entry.organization.zh }}{% if entry.organization_emphasis.zh %}**{% endif %} | {% if entry.role_emphasis.zh %}**{% endif %}{{ entry.role.zh }}{% if entry.role_emphasis.zh %}**{% endif %} |
{%- endfor %}

</div>

## <span class="i18n-en">Competition Awards</span><span class="i18n-zh">竞赛奖项</span>

<div class="i18n-en-block" markdown="1">

| Year | Competition | Award | Role |
|------|-------------|-------|------|
{%- assign entries = site.data.awards | where: "group", "competition" %}{% for entry in entries %}
| {{ entry.year }} | {% if entry.name_emphasis.en %}**{% endif %}{{ entry.name.en }}{% if entry.name_emphasis.en %}**{% endif %} | {% if entry.level_emphasis.en %}**{% endif %}{{ entry.level.en }}{% if entry.level_emphasis.en %}**{% endif %} | {% if entry.role_emphasis.en %}**{% endif %}{{ entry.role.en }}{% if entry.role_emphasis.en %}**{% endif %} |
{%- endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 竞赛 | 奖项 | 角色 |
|------|-------------|-------|------|
{%- assign entries = site.data.awards | where: "group", "competition" %}{% for entry in entries %}
| {{ entry.year }} | {% if entry.name_emphasis.zh %}**{% endif %}{{ entry.name.zh }}{% if entry.name_emphasis.zh %}**{% endif %} | {% if entry.level_emphasis.zh %}**{% endif %}{{ entry.level.zh }}{% if entry.level_emphasis.zh %}**{% endif %} | {% if entry.role_emphasis.zh %}**{% endif %}{{ entry.role.zh }}{% if entry.role_emphasis.zh %}**{% endif %} |
{%- endfor %}

</div>

## <span class="i18n-en">Academic Honors</span><span class="i18n-zh">学术荣誉</span>

<div class="i18n-en-block" markdown="1">

| Year | Honor | Organization |
|------|-------|--------------|
{%- assign entries = site.data.awards | where: "group", "honor" %}{% for entry in entries %}
| {{ entry.year }} | {% if entry.name_emphasis.en %}**{% endif %}{{ entry.name.en }}{% if entry.name_emphasis.en %}**{% endif %} | {% if entry.organization_emphasis.en %}**{% endif %}{{ entry.organization.en }}{% if entry.organization_emphasis.en %}**{% endif %} |
{%- endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

| 年份 | 荣誉 | 授予单位 |
|------|-------|--------------|
{%- assign entries = site.data.awards | where: "group", "honor" %}{% for entry in entries %}
| {{ entry.year }} | {% if entry.name_emphasis.zh %}**{% endif %}{{ entry.name.zh }}{% if entry.name_emphasis.zh %}**{% endif %} | {% if entry.organization_emphasis.zh %}**{% endif %}{{ entry.organization.zh }}{% if entry.organization_emphasis.zh %}**{% endif %} |
{%- endfor %}

</div>

---

<h1 id="-patents">🔬 <span class="i18n-en">Patents</span><span class="i18n-zh">专利</span></h1>

## <span class="i18n-en">International Patents</span><span class="i18n-zh">国际专利</span>

<div class="i18n-en-block" markdown="1">

| Patent No. | Title | Country | Year | Role |
|-----------|-------|---------|------|------|
{%- assign entries = site.data.patents | where: "group", "international" %}{% for entry in entries %}
| {{ entry.number }} | {% if entry.title_emphasis.en %}**{% endif %}{{ entry.title.en }}{% if entry.title_emphasis.en %}**{% endif %} | {% if entry.country_emphasis.en %}**{% endif %}{{ entry.country.en }}{% if entry.country_emphasis.en %}**{% endif %} | {{ entry.year }} | {% if entry.role_emphasis.en %}**{% endif %}{{ entry.role.en }}{% if entry.role_emphasis.en %}**{% endif %} |
{%- endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

| 专利号 | 题目 | 国家 | 年份 | 角色 |
|-----------|-------|---------|------|------|
{%- assign entries = site.data.patents | where: "group", "international" %}{% for entry in entries %}
| {{ entry.number }} | {% if entry.title_emphasis.zh %}**{% endif %}{{ entry.title.zh }}{% if entry.title_emphasis.zh %}**{% endif %} | {% if entry.country_emphasis.zh %}**{% endif %}{{ entry.country.zh }}{% if entry.country_emphasis.zh %}**{% endif %} | {{ entry.year }} | {% if entry.role_emphasis.zh %}**{% endif %}{{ entry.role.zh }}{% if entry.role_emphasis.zh %}**{% endif %} |
{%- endfor %}

</div>

## <span class="i18n-en">Chinese Invention Patents (Selected)</span><span class="i18n-zh">中国发明专利（部分）</span>

<div class="i18n-en-block" markdown="1">

| Patent No. | Title | Year | Role |
|-----------|-------|------|------|
{%- assign entries = site.data.patents | where: "group", "chinese" %}{% for entry in entries %}
| {{ entry.number }} | {% if entry.title_emphasis.en %}**{% endif %}{{ entry.title.en }}{% if entry.title_emphasis.en %}**{% endif %} | {{ entry.year }} | {% if entry.role_emphasis.en %}**{% endif %}{{ entry.role.en }}{% if entry.role_emphasis.en %}**{% endif %} |
{%- endfor %}

</div>
<div class="i18n-zh-block" markdown="1">

| 专利号 | 题目 | 年份 | 角色 |
|-----------|-------|------|------|
{%- assign entries = site.data.patents | where: "group", "chinese" %}{% for entry in entries %}
| {{ entry.number }} | {% if entry.title_emphasis.zh %}**{% endif %}{{ entry.title.zh }}{% if entry.title_emphasis.zh %}**{% endif %} | {{ entry.year }} | {% if entry.role_emphasis.zh %}**{% endif %}{{ entry.role.zh }}{% if entry.role_emphasis.zh %}**{% endif %} |
{%- endfor %}

</div>

<div class="i18n-en-block" markdown="1">
*Total: {{ site.data.patent_summary.counts.CN }} Chinese invention patents, {{ site.data.patent_summary.counts.US }} US patent, {{ site.data.patent_summary.counts.GB }} UK patents.*
</div>
<div class="i18n-zh-block" markdown="1">
*共计：中国发明专利{{ site.data.patent_summary.counts.CN }}项，美国专利{{ site.data.patent_summary.counts.US }}项，英国专利{{ site.data.patent_summary.counts.GB }}项。*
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

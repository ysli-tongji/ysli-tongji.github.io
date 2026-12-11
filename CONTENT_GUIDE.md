# 学术网站更新指南

适用仓库：ysli-tongji/ysli-tongji.github.io。更新日期：2026-12-03。
本指南描述当前实现；早期方案和迁移记录用于追溯，不应替代本指南。

## 先分清两份数据

独立私有台账保存完整资料；本网站仓库只保存允许公开的信息。网站源码、验收分支、Actions日志和产物均不能作为私密存储。
从私有台账更新网站时：确定条目及用途 → 核对允许公开的具体字段 → 人工整理为下列网站字段 → 审查差异 → 云端检查 → 预览确认。
目前没有私有台账到网站的自动导出器。不得复制整个私有目录、证据、许可记录或内部备注进仓库；visible:false仅隐藏页面，不能隐藏GitHub文件。

## 修改哪个文件

| 内容 | 入口 | 实际规则 |
|---|---|---|
| 侧栏资料 | `_data/profile.yml` 的 author | name、avatar、bio/bio_zh、location/location_zh、office/office_zh、employer/employer_zh |
| 完整简介 | profile.yml 的 biography.en/zh | Markdown文字；侧栏摘要与完整简介是两个长度，需分别维护 |
| 首页联系方式 | profile.yml 的 email、scholar_url、orcid_url | author中的旧社交账号空字段不控制首页联系方式 |
| 论文 | `_data/publications.yml` | group为primary、collaborative、chinese；当前按数据文件顺序展示 |
| 新闻 | `_data/news.yml` | featured:true为特色卡片，其余为历史列表；按文件顺序 |
| 奖项和荣誉 | `_data/awards.yml` | group为science、competition、honor |
| 专利 | `_data/patents.yml` | group为international、chinese；number为页面显示编号 |
| 专利总数声明 | `_data/patent_summary.yml` | 人工声明，不由精选条目计算 |
| 学生 | `_data/students.yml` | current/alumni分组，visible:true才展示；每组按入学年倒序 |
| 学生界面标签 | `_data/student_labels.yml` | 学位和指导关系的中英文标签 |
| 教育 | `_data/education.yml` | display.en/zh是展示文字，__YEAR__由end_year替换 |
| 学术服务 | `_data/service.yml` | display.en/zh，__TERM__由start_year和end_year替换 |
| 导航 | `_data/navigation.yml` | 学生入口随可见学生自动显示；顺序与页面保持一致 |
| 媒体 | `_data/media.yml` | 仅保留历史数据，页面已移除，不新增显示 |

页面顺序：简介、新闻、论文、奖励、专利、学生、教育、学术服务。学生为空时栏目及导航隐藏。

## 常见更新

### 新增论文
从条目模板选择对应分组，复制到publications.yml的列表中，给出唯一id并放到希望显示的位置。
- primary：原文题名、DOI、期刊、年份、有序authors、figure、summary必须齐备。authors每人分别有name、highlight、corresponding、equal_contribution。highlight控制本人姓名加粗，其他标记只按已核实情况填写。
- collaborative：题名、DOI（未知可空）、期刊、年份、role.en/zh；不必提供配图。
- chinese：历史兼容citation_text保存Markdown书目；后续需按完整来源补齐，不把省略作者当完整名单。
- 目前不是依靠selected开关控制精选；group决定展示分区。新增到数据后会进入相应分区。
- online_date只有精确到日才用于NEW，格式YYYY-MM-DD；上线日起365 天内显示，未来日期和未知日期不显示。不可据旧NEW截止日推断日期。
- citation包含count、source、as_of；未知count为null，页面隐藏引用项。来源与日期保留在数据，不在正文增加核对说明。
- notes_inline仅兼容已有行内标记，不加入布局代码。图片放images/papers，figure.src与实际文件对应。

### 新增新闻
特色新闻使用translations.en/zh下的date_label、tag、title、body，以及links数组。历史动态使用text.en/zh（Markdown）。event_date记录真实事件精度。
related_ids必须引用已有记录。当前关联仅供一致性检查，新闻正文和links不会自动从关联论文更新，修改标题/日期/链接时须核对新闻文案；不要把“有关联”理解为全文自动同步。

### 新增奖项或专利
复制相同group的模板。year、number共用；name/title、level、organization、country、role等使用en/zh。对应的*_emphasis.en/zh控制加粗。
rank为结构化排名，当前页面显示role文字；改rank须同步核对role。专利status未知可空，year不能直接视作授权日期。
奖项年份冲突、专利总量范围不明时列入待核实清单，不猜测。简介的论文、专利等总量暂不联动，也不自动改写。

### 新增或更新学生
先私下确认每个字段的公开范围，再把允许公开的值加入students.yml；默认visible:false，但未获许可的信息连公开数据文件也不要写入。
必需：id、name.zh、status、degree、entry_year、mentoring_type、research.zh/en、visible。
degree为bachelor/master/phd；mentoring_type为primary/co_supervised/undergraduate_research。name.en可空，英文页面回退显示中文名。
achievement_refs只能关联已有论文或奖项id，最多显示2项；不能把示例研究当成学生真实成果。photo、links、destination可选，链接用http/https，不接受脚本URL。
毕业时保留id，将status改alumni并核实graduation_year；毕业去向另行确认。同意或撤回记录只放私有台账。当前示例页仅在本地临时目录，正式数据为空。

### 教育与服务
保留display中的Markdown和占位符。教育其他结构化字段尚未全部接入模板；修改institution或degree时也要核对display，不能假定文案自动变化。
任职到期不代表自动续任；更新任期需有依据。

## 云端检查与预览

1. 检查当前分支与本地改动，使用codex/前缀分支，审查拟上传文件，排除私有资料。
2. 推送验收分支，查看Actions中的Website validation (no deployment)。不合并main。
3. 云端准备依赖、构建页面、按当前数据检查条目数量/表格、检查重复id/DOI/专利编号与引用关系，并做新增论文和学生模板测试。
4. 全部成功后下载website-review产物（保留7天），解压后用静态HTTP服务预览，例如：

```sh
python3 -m http.server 8001 --bind 127.0.0.1 --directory /absolute/path/to/extracted-site
```

浏览器访问http://127.0.0.1:8001/；服务停止后链接失效，不能把临时本地URL当永久预览地址。看完按Control+C停止。无需安装Ruby/Jekyll。
5. 检查桌面/手机布局、中英文、图片放大、链接与导航。内容不变的维护文档修改无需重复视觉验收。

自动检查不是事实核验、完整可访问性审核或所有外链可用性检查；部分必填规则仍靠人工核对。分支保护和引用爬虫尚未完成实际验证，不能声称检查失败就一定无法合并。

## 发布与报告

验收分支构建不部署。正式发布需用户明确确认后，核对GitHub Pages实际发布设置，再通过PR审查合并；不能把合并和发布视作两个必然分离的动作，main更新可能触发部署。
发布前排除所有测试资料，确认事实冲突、来源和公开范围；报告修改条目、检查结果、待确认问题、预览地址和是否发布。
维护文档、docs及scripts已从站点输出排除，但若提交到公开GitHub仍然公开；文档中同样不得存私人记录。

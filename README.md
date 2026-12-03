# 李亦舜 · 个人学术主页

本仓库用于维护李亦舜的中英双语学术主页，展示研究方向、论文、新闻、奖项、专利和学术经历。

- 网站：[ysli-tongji.github.io](https://ysli-tongji.github.io/)
- 仓库：[ysli-tongji/ysli-tongji.github.io](https://github.com/ysli-tongji/ysli-tongji.github.io)
- 技术基础：Jekyll、Liquid、GitHub Pages，基于 AcadHomepage 模板定制。

## 当前进度

个人资料、论文、新闻、奖励、专利、教育和学术服务均已改为数据驱动。学生卡片模板已实现，正式学生数据为空；媒体报道已从页面移除。

在codex/cloud-site-validation验收分支完成云端构建与自动检查，未合并main、未部署。虚构学生示例仅存在本地临时预览页，不是正式资料。

## 如何更新

从[内容更新指南](CONTENT_GUIDE.md)开始，按[实际条目模板](docs/content-entry-templates.yml)填写。公开数据放_data，模板在_includes，图片在images。完整私有台账独立保存，不直接接入网站。

| 栏目 | 数据文件 |
|---|---|
| 简介、侧栏、公开联系方式 | _data/profile.yml |
| 论文与新闻 | _data/publications.yml、news.yml |
| 奖励与专利 | _data/awards.yml、patents.yml |
| 专利总量人工声明 | _data/patent_summary.yml |
| 学生与指导 | _data/students.yml |
| 教育与学术服务 | _data/education.yml、service.yml |
| 导航 | _data/navigation.yml |

NEW期限180天；简介数量暂不联动。论文分组决定页面展示，不依靠selected开关。新闻关联不会自动改写正文，详情见指南。

## 构建与预览

不要求本地安装Ruby/Jekyll。推送codex分支后，GitHub Actions运行Website validation (no deployment)，生成保留7天的website-review产物。下载解压并以静态HTTP服务打开，具体命令见指南。

云端检查按当前数据判断数量与表格内容，并检查重复和无效引用；构建通过后仍需检查手机布局、语言切换、图片放大和链接。没有部署步骤，发布需另行确认。主分支合并可能触发既有Pages部署。

## 维护资料

- [内容更新指南](CONTENT_GUIDE.md)：实际字段、公开边界、更新与发布步骤。
- [条目模板](docs/content-entry-templates.yml)：按当前页面模型填写。
- [AI协作规则](AGENTS.md)：执行边界和验收要求。
- docs中的分阶段记录：用于追溯，早期描述可能已被后续实现取代。

## 模板来源与致谢

本站基于 [AcadHomepage](https://github.com/RayeRen/acad-homepage.github.io) 定制。原模板参考了 [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes) 与 [Academic Pages](https://github.com/academicpages/academicpages.github.io)，并使用 Font Awesome。

保留原项目的 [LICENSE](LICENSE) 和相关版权声明；第三方组件遵循各自许可证。


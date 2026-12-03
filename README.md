# 李亦舜 · 个人学术主页

本仓库用于维护李亦舜的中英双语学术主页，展示研究方向、论文、新闻、奖项、专利和学术经历。

- 网站：[ysli-tongji.github.io](https://ysli-tongji.github.io/)
- 仓库：[ysli-tongji/ysli-tongji.github.io](https://github.com/ysli-tongji/ysli-tongji.github.io)
- 技术基础：Jekyll、Liquid、GitHub Pages，基于 AcadHomepage 模板定制。

## 当前进度

论文与新闻已在本地迁入数据文件，通过模板生成首页内容；这轮改动尚未推送或部署。学生栏目已完成轻量卡片方案，尚未实现。其他栏目仍沿用原有内容组织方式。

数据解析与模板片段检查已完成，完整 Jekyll 构建和浏览器视觉验收仍待完成；当前环境缺少锁定的 Bundler 2.2.19。自动内容检查、分支保护与引用抓取的实际运行效果尚未完成验证。

## 更新入口

| 更新内容 | 文件 | 状态 |
|---|---|---|
| 论文 | `_data/publications.yml` | 已本地迁移 |
| 新闻 | `_data/news.yml` | 已本地迁移 |
| 导航及中英文栏目名称 | `_data/navigation.yml` | 已有 |
| 个人资料、联系方式 | `_config.yml`、`_pages/about.md` | 待集中管理 |
| 奖项、专利、教育、服务与媒体 | `_pages/about.md` | 待迁移 |
| 学生 | 规划为 `_data/students.yml` | 尚未实现 |

首页入口为 `_pages/about.md`，论文和新闻模板在 `_includes/`，图片位于 `images/`。更新已迁移内容时，优先修改数据文件，不再将新条目直接写入首页。

## 日常更新流程

1. 阅读 [更新指南](CONTENT_GUIDE.md)，按 [条目模板](docs/content-entry-templates.yml) 填写内容。
2. 使用固定且唯一的 ID；中英文共用 DOI、日期、作者排名等事实字段。新闻通过成果 ID 关联论文。
3. 核对来源、日期、双语内容、图片和链接。未知事实留待核实，不推测补全。
4. 本地构建并检查桌面、手机、语言切换、图片放大及导航锚点。
5. 审查差异，通过工作分支与 PR 留存修改记录；完成验收并获得发布确认后再合并发布。

NEW 标记统一为首次正式在线发表后 **180 天**，按北京时间计算。缺少准确在线日期的论文暂不显示 NEW；录入日期不能替代发表日期。

引用次数应保留来源与核对日期，抓取失败不能写成 0 或伪装成今日更新。精选成果清单不能用于推算总量。历史数据中的兼容字段及待补事项见 [迁移记录](docs/03-论文新闻迁移验收.md)。

## 本地预览

以下为标准 Jekyll 操作步骤，须先准备与项目依赖兼容的 Ruby、RubyGems 和 Bundler 环境。本仓库 `Gemfile.lock` 锁定 Bundler 2.2.19；以下命令尚未在本轮环境完整验证。

```sh
bundle _2.2.19_ install
bundle _2.2.19_ exec jekyll serve --host 127.0.0.1
```

服务启动后访问 [本地预览](http://127.0.0.1:4000/)。仅构建时使用：

```sh
bundle _2.2.19_ exec jekyll build
```

构建成功后仍需检查页面效果。请勿为绕过本地环境问题直接更新锁文件或更改线上部署配置。

## 部署与维护边界

网站使用 GitHub Pages。仓库另有 Google Scholar 数据抓取工作流，其配置不等于实际抓取成功；引用数据和页面部署需要分别核对。

当前工作只在本地进行，不自动推送或发布。维护文档与条目模板不应作为网站页面输出，相关排除项已写入 `_config.yml`。

## 维护文档

- [数据方案与学生卡片规划](docs/01-网站现状与数据规则.md)
- [内容更新指南](CONTENT_GUIDE.md)
- [条目填写模板](docs/content-entry-templates.yml)
- [论文与新闻迁移记录](docs/03-论文新闻迁移验收.md)
- [AI 协作规则](AGENTS.md)

## 模板来源与致谢

本站基于 [AcadHomepage](https://github.com/RayeRen/acad-homepage.github.io) 定制。原模板参考了 [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes) 与 [Academic Pages](https://github.com/academicpages/academicpages.github.io)，并使用 Font Awesome。

保留原项目的 [LICENSE](LICENSE) 和相关版权声明；第三方组件遵循各自许可证。

## 云端构建验收

`Website validation (no deployment)` 工作流在 `codex/**` 分支推送或 PR 时构建并检查，支持手动触发。只上传 `_site/` 供验收，产物保留7天；没有部署步骤。下载产物后可使用静态服务器预览，无需本地Ruby依赖。

本地不再要求安装构建依赖。完整视觉与交互验收仍须单独完成。云端构建仅处理网站公开源码和数据，不读取独立私有台账。此工作流的通过不代表已经发布，也不代表分支保护已启用。

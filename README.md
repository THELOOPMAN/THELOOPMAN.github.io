# THELOOPMAN · 项目需求档案

THELOOPMAN 的网页需求入口，分为战斗策划、关卡策划、系统策划、剧情与美术。内容基线为 v0.8 策划分册。

在线访问：https://theloopman.github.io/

## 使用

直接浏览四个分类，使用顶部搜索（快捷键 `/` 或 `Ctrl/Cmd + K`）查找需求。每章支持复制独立链接；电脑与手机均可展开本册目录跳转。首页提供完整 Word 分册下载。

## 会议评审与汇报

`#/reviews` 提供十个评审章节与十五项制作待办，按三次会议先后及用户后续澄清整理。点击“演示模式”逐页汇报，方向键 / PageUp / PageDown 翻页，Home / End 到首尾页，Esc 退出。会议日期已确认为 2026 年 12 月 8 日，相对期限换算为日历日期并保留原文；未指定的截止时间继续待定。

## 本地预览

纯静态 HTML / CSS / JavaScript，无需安装依赖。在仓库目录运行：

```sh
python -m http.server 4173 --directory dist
```

打开 http://localhost:4173 。

## 更新内容

- `dist/data.js`：网页全部章节内容。
- `meeting_review.py`：会议决策整理、任务清单及同步主策划的评审修订。
- `current_rules.py`：当前汇报日期、已确定连招、LB 技能轮盘等最新规则，应用于 v0.8 原始内容之后。
- `dist/app.js`：页面、路由、搜索、内容展示。
- `dist/style.css`：首页与通用响应式样式。
- `dist/article.css`：宽幅封面、深紫背景与居中单栏的策划阅读页样式。
- `dist/assets/`：项目提供的概念图。
- `dist/downloads/`：策划分册归档。
- `prepare_content.py`：在原项目工作区内，从 `planning_build/split_v08.py` 生成网页数据；独立仓库内可直接维护 `data.js`。

## GitHub Pages

`main` 保留完整源码，`gh-pages` 发布 `dist/` 的内容，Pages 从 `gh-pages` 根目录读取。更新后运行 `deploy.ps1`（需要 Git 和仓库写入权限）。不依赖第三方构建或远程 CDN。

## 资料说明

图片与设计资料来自该项目提供的演示与策划分册。网站只参考用户所给页面的版式，不使用其品牌、页面图片或商标。角色概念资料中的对照图属于开发参考。未授予第三方再分发或商用授权。

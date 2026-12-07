# 工具术语库

按工具收录中日英术语。每个工具使用独立子目录。

| 工具 | 在线查询 | 术语源表 |
| --- | --- | --- |
| Excel | [Excel 菜单术语查询](https://jiangdocomo.github.io/tool-glossaries/excel/) | [中日英对照表](excel/Excel菜单术语_中日英对照.xlsx) |

## 维护

1. 在对应工具的源表更新基础术语。Excel 查询页从「菜单位置」「简体中文」「日本語」「English」四列读取编入 HTML 的术语数据。
2. 更新 `excel/visualization.html` 中的 `eg-data`。新增菜单分类时，补齐三语分类名。
3. 用 Visualize 的 `scripts/render.py` 将 `excel/visualization.html` 重新导出为 `excel/index.html`。在线和本地查询页的自定义术语各自保存在使用它们的浏览器中。 导出后运行 `python3 scripts/add_web_analytics.py`，把访问统计加回发布页面。
4. 提交并推送到 `main`。GitHub Pages 从仓库根目录发布。新增工具时，在根目录首页和上面的表格里同时加入查询入口。

## 访问统计

首页和 Excel 查询页使用 Cloudflare Web Analytics。在后台选择 `jiangdocomo.github.io`，可按页面路径查看访问次数和浏览量。 [Cloudflare Web Analytics](https://dash.cloudflare.com/?to=/:account/web-analytics)

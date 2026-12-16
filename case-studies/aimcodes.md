[← 作品集目录](../README.md)　/　产品增长

# AimCodes · 多语种工具站的自然获客与产品设计

**月新增用户超过 1 万**　·　[中文网站](https://aimcodes.com/zh-cn/)　·　[项目源码](https://github.com/The-AlexLiu/aimcodes)

AimCodes 为《无畏契约》玩家提供准星搜索、地图预览和代码复制功能。我负责产品定位、交互设计、多语种 SEO 和用户行为分析。

[![AimCodes 中文版的地图预览和准星选择](../assets/aimcodes/product-overview.png)](https://aimcodes.com/zh-cn/)

## 从玩家的选择习惯设计入口

同一个准星放在深色背景上很清楚，换到亮墙前可能就看不清了。为减少玩家来回切换游戏和网页的次数，我把地图预览、换色和复制放在同一页，预览和最终复制的代码同步更新。

- **按选手查找。** 搜索 [TenZ](https://aimcodes.com/zh-cn/crosshairs/tenz/) 可以直接打开对应的准星。分享链接保留当前地图和颜色，队友打开后可复现预览。
- **按样式筛选。** [圆点](https://aimcodes.com/zh-cn/dot-crosshairs/)和[圆圈](https://aimcodes.com/zh-cn/circle-crosshairs/)等常见样式有独立合集，玩家可以在同一场景下比较。
- **没有明确偏好。** 三轮反应测试后只推荐一个首选准星，玩家可直接试用，减少再次筛选的步骤。

## 依据搜索数据安排语言版本

在 Search Console 中观察到日本市场已有自然排名和点击后，我增加了日语版。目前网站提供[英语](https://aimcodes.com/en/)、[西班牙语](https://aimcodes.com/es/)、[巴西葡萄牙语](https://aimcodes.com/pt-br/)、[简体中文](https://aimcodes.com/zh-cn/)和[日语](https://aimcodes.com/ja/)五个版本。

不同搜索需求对应不同页面。选手页直接展示准星预览，[复制队友准星的指南](https://aimcodes.com/zh-cn/how-to-copy-crosshair-in-valorant/)先展示操作步骤。外观重复的样式先合并，职业选手的代码需核实来源后再收录。

## 从搜索点击到代码复制

Search Console 用于分析查询词和落地页，GA4 分别记录站内搜索、预览、复制和分享。例如，某个合集页已经获得访问，但打开预览的用户较少，优先检查首屏样式与搜索词是否匹配，再判断是否需要调整排序或筛选入口。

同一份准星数据还用于[社媒素材渲染器](https://github.com/The-AlexLiu/AimCodes-Social-Creative-Renderer)，可按样式和语言导出竖版视频、封面和方图。

---

[回到作品集](../README.md)　·　[PickNewAI 订阅导购案例](picknewai.md)

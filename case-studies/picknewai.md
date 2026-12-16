[← 作品集目录](../README.md)　/　产品增长

# PickNewAI · 订阅导购页与跨站转化分析

**GMV 超过人民币 1 万元**　·　[选购页](https://picknewai.com/)　·　[Pro 指南](https://picknewai.com/chatgpt-pro/)

PickNewAI 为中文用户提供 ChatGPT 订阅方案比较和选购指引。我负责页面结构、商品入口、移动端体验、中文 SEO 和跨站点击追踪。

## 按订阅状态区分购买入口

以 Pro 10X 为例，订阅仍然有效和已经到期的用户需要前往不同的商品页。统一的「购买 Pro」按钮把判断留到了下一页，用户需要打开商品详情才能核对条件。

我把「未到期续费」和「已过期恢复」两个按钮放在同一张商品卡片里，让用户在离开选购页之前就能选定对应的商品。

![PickNewAI 选购区，Pro 10X 卡片提供续费和恢复两种选择。截图于 2026 年 10 月 8 日](../assets/picknewai/product-selection.png)

*2026 年 10 月的页面截图。商品价格和条件以实际商品页为准。*

## 根据搜索需求组织页面

- [首页](https://picknewai.com/)集中展示 Plus 和 Pro，供尚未确定套餐的用户比较。
- [Plus 说明页](https://picknewai.com/chatgpt-plus-recharge/)列明订阅条件、操作流程和常见问题。
- [Pro 指南](https://picknewai.com/chatgpt-pro/)比较 5X 和 10X，并按当前订阅状态提供对应入口。

选购页位于 picknewai.com，页面使用 PickAIHub 品牌。点击商品后跳转到 pickaihub.com，由商城处理订单和支付。

## 商品点击与成交归因

同一商品在首页首屏和方案卡片中都有入口。为了区分两处流量，我用 `utm_campaign` 标记商品和购买场景，用 `utm_content` 标记按钮位置。

站内事件 `checkout_click` 只记录用户点击商品链接、准备前往商城的动作。要判断某个按钮带来了多少成交，还需要将跨站来源与商城订单匹配。项目 GMV 不能直接归因到某一个按钮。

<details>
<summary>桌面首页、移动端首页及 Pro 指南截图</summary>

![桌面首页，2026 年 10 月](../assets/picknewai/home-desktop.png)

<img src="../assets/picknewai/home-mobile.png" width="390" alt="手机首页，2026 年 10 月">

![Pro 选购指南，2026 年 10 月](../assets/picknewai/pro-guide.png)

</details>

---

[回到作品集](../README.md)　·　[落地页诊断方法](https://github.com/The-AlexLiu/Landing-Page-Diagnosis-Playbook)

[← 作品集目录](../README.md)　/　独立产品

# PickNewAI · 给续费和到期恢复各留一个入口

**GMV 超过人民币 1 万元**　·　[打开选购页](https://picknewai.com/)　·　[查看 Pro 指南](https://picknewai.com/chatgpt-pro/)

同样想买 ChatGPT Pro 10X，有人订阅还剩几天，有人已经过期。如果按钮只写「购买 Pro」，两个人点进去才知道自己该选哪个商品。

我把两个按钮并排放在同一张卡片里，分别写上「未到期续费」和「已过期恢复」。用户只要知道自己的订阅状态，就能选到对应的入口。

![PickNewAI 选购区，Pro 10X 卡片提供续费和恢复两种选择。截图于 2026 年 10 月 8 日](../assets/picknewai/product-selection.png)

*2026 年 10 月的页面截图。商品价格和条件以实际商品页为准。*

## 三个页面分别回答什么

- [首页](https://picknewai.com/)把 Plus 和 Pro 放在一起，方便还没选定方案的人比较。
- [Plus 说明](https://picknewai.com/chatgpt-plus-recharge/)给已经决定买 Plus 的人看，先讲订阅条件和购买步骤。
- [Pro 指南](https://picknewai.com/chatgpt-pro/)比较 5X 和 10X，再根据现有订阅状态分到不同商品页。

选购页在 picknewai.com，页面使用 PickAIHub 品牌。点击商品后会跳到 pickaihub.com，由商城处理订单和支付。

## 一个容易看错的事件

我把商品链接上的点击事件命名为 `checkout_click`。这个名字容易让人以为用户已经进入结账，实际上它只记录从选购页点去商城的那一下。

同一件商品在首页首屏和下面的方案卡片里都能点到。我用 `utm_campaign` 区分商品和购买场景，用 `utm_content` 区分按钮位置。要算某个按钮带来的成交，还要对上商城的订单。项目的 GMV 也不能直接归给某一个入口。

<details>
<summary>查看当时的桌面首页、手机首页和 Pro 指南</summary>

![桌面首页，2026 年 10 月](../assets/picknewai/home-desktop.png)

<img src="../assets/picknewai/home-mobile.png" width="390" alt="手机首页，2026 年 10 月">

![Pro 选购指南，2026 年 10 月](../assets/picknewai/pro-guide.png)

</details>

---

[回到作品集](../README.md)　·　[看落地页诊断笔记](https://github.com/The-AlexLiu/Landing-Page-Diagnosis-Playbook)

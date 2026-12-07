# AI 创作撞题检测器

**我看好的选题，是否已经有人拍过？** 给 Codex 一个标题或一句创意，自动夸平台调查撞题情况，同时提供竞品视频的链接供你进一步分析。默认中文优先，英文单列。

> **真实案例 · 海鸟录到了船声，地图上却找不到船。**
>
> 两部中文作品已经讲过「录音＋GPS＋船舶轨迹」这个悬念。核查时，一部在 [B 站有 6 次播放](https://www.bilibili.com/video/BV1nkkzzKEgw/)，另一部在 [YouTube 有 2,279 次播放](https://www.youtube.com/watch?v=x8UhxEJCQvM)。创作者可以保留选题，先对照两部作品的讲法。抖音和小红书当时有登录限制，中文市场的竞品规模仍待核实。以上播放数为 2026-12-06 快照。

[![播放演示：从一句海鸟选题，到打开原作核对证据](media/seabird-cover.jpg)](https://github.com/intristan3000-spec/ai-creator-collision-detector/releases/download/v0.1.0/seabird-demo.mp4)

[看短演示](https://github.com/intristan3000-spec/ai-creator-collision-detector/releases/download/v0.1.0/seabird-demo.mp4) · [读完整四栏短报](examples/seabirds.md) · [下载粉丝版 ZIP](https://github.com/intristan3000-spec/ai-creator-collision-detector/releases/latest/download/ai-creator-collision-detector.zip)

## 安装后，试自己的第一题

复制整句给 Codex：

```text
请用 skill-installer 安装 https://github.com/intristan3000-spec/ai-creator-collision-detector/tree/main/skills/ai-creator-collision-detector 里的技能。
```

也可[下载仓库内的 ZIP](dist/ai-creator-collision-detector.zip?raw=true)，解压后把技能文件夹交给 Codex 安装。安装无需登录视频平台。查询时默认尝试 B 站、抖音、小红书和 YouTube；平台要求登录时，可在自己授权的浏览器里登录。密码与 Cookie 不需要交给 AI。某个平台受限也能先看其余结果，报告会注明缺口。

```text
用 $ai-creator-collision-detector 查「海鸟录到了船声，地图上却找不到船」。先给我看最值得对照的原作。
```

一句创意可查选题，有脚本或实验方案可进一步查拍法。普通标题会查全文，也会拆出核心信息换词查；未发布脚本、独创钩子默认用公开线索和中性改写外搜。短报固定四栏：一句话结论、最接近的作品、创作空间、撞题评级。另见[火箭科普案例](examples/rocket-launch.md)。

## 开拍前，再查一次

把上次的短报粘回 Codex，可以换一个新会话。

```text
用 $ai-creator-collision-detector 做开拍前复查。以下是上次短报……请查到今天，告诉我新增了谁、评级有没有变、我现在最该看哪条。
```

复查会区分期间新发布、这次才找到的旧作和同片跨发，并标明哪些播放数更新了、哪些仍是历史读数。

## 试用与反馈

正在招募 **5–10 位视频创作者**试用：拿一个你本来就想拍的题，看看能否独立找到原作并作出拍摄决定。[参加首次试用](docs/creator-trial.md)

- [漏掉了一条同题作品](https://github.com/intristan3000-spec/ai-creator-collision-detector/issues/new?template=missed.yml)
- [这条作品其实不算撞题](https://github.com/intristan3000-spec/ai-creator-collision-detector/issues/new?template=overlap.yml)

[本版实测记录](evals/results-v0.1.0.md) · [公开测试题与评分方法](evals/) · [版本发布记录](https://github.com/intristan3000-spec/ai-creator-collision-detector/releases) · [MIT 许可证](LICENSE)

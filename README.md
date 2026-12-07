# AI 创作撞题检测器

AI Creator Collision Detector 是面向视频创作者的 Codex 技能。开拍前给它一句选题，它会查找已经公开的相近作品，用原作链接、具体撞点和公开播放量，帮你判断这个角度还有多少发挥空间。

## 安装

把下面这句话发给 Codex：

> 请用 skill-installer 安装 https://github.com/intristan3000-spec/ai-creator-collision-detector/tree/main/skills/ai-creator-collision-detector 里的技能。

也可以[下载粉丝版 ZIP](dist/ai-creator-collision-detector.zip?raw=true)，解压后把整个 `ai-creator-collision-detector` 文件夹交给 Codex，请它安装为个人技能。

## 第一次使用

在 Codex 里输入：

> 用 $ai-creator-collision-detector 查一下「火箭发射全过程科普」。我的主要观众是中文用户，也想知道英文有没有人做过。

默认尝试 B 站、抖音、小红书和 YouTube。你也可以指定平台和受众。仅有标题时先比较选题；提供实验方案、脚本或分镜后，可以进一步比较拍法。遇到登录限制或播放数据不可见时，报告会注明实际查到的范围。

## 你会看到什么

| 短报栏目 | 能回答的问题 |
| --- | --- |
| ① 一句话结论 | 我最容易和别人撞在哪里？ |
| ② 最接近的作品 | 先看哪条原作，哪段内容重合，当时有多少播放？ |
| ③ 创作空间 | 哪个具体差异可以保留，或最值得再查什么？ |
| ④ 撞题评级 | 中文、英文各自的重合程度如何？我的目标市场已有强力竞品吗？ |

例如，中文主要平台已充分核查，只有一条直接同题作品，核查时才 6 次播放。短报可以同时给出 **「中文高重合（选题）」和「暂无强力竞品」**。如果这部作品的播放量不可见，竞品情况就标为「待核实」。这里的数字用于演示判断方式。

[查看「火箭发射全过程科普」短报示例](examples/rocket-launch.md)

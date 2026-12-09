# Figma → Android 原生交接 Skill

把已定稿的 Figma 设计或完整切图包做成可点击的 Android Demo，交付 APK、原生源码和包含设计与回测证据的 ZIP。

## 安装到 Codex

确认本机已有 Git，并在终端运行以下命令。若目标目录已有这个 Skill，请先查看现有版本。

```bash
git clone https://github.com/ak474399-sketch/figma-to-android-handoff.git "${CODEX_HOME:-$HOME/.codex}/skills/figma-to-android-handoff"
```

在新的 Codex 对话中使用 `$figma-to-android-handoff`。

## 第一次怎么用

上传规格 ZIP，并提供可访问的 Figma 画板 URL 或完整切图包。若 ZIP 已包含完整切图和需求，可以用同一份 ZIP。再告诉 Codex 产品名、界面语言和想做的首版范围。

> 用 $figma-to-android-handoff 把这套稿做成 Android 原生交互 Demo。规格 ZIP 已上传，设计源见我给的画板 URL。开工前先检查能否读稿、导素材、构建和安装，缺依赖先列出并请求授权。最终给我测试 APK 和一份含原稿、PRD、源码和逐页回测的 ZIP。

工作入口见 [SKILL.md](SKILL.md)。

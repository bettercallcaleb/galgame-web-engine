# Starlight Signal · 星光信号

一封信，一个雨夜，三种未来。

一款基于 Galgame Web Engine 的免费英文视觉小说。多年未见的 Elena 即将搭乘末班列车离开。你们在海边车站的咖啡馆重逢，今晚的选择将决定彼此的未来。

**[下载游戏（867 KB）](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v1.0.0/Starlight-Signal.html)**

下载 HTML 文件后直接用浏览器打开，无需安装、启动服务器或联网。

![游戏真实标题界面](docs/screenshots/starlight-title.webp)

## 游戏玩法

38 个剧情节点，5 张原创场景图，3 个结局。点击画面或按 Enter / Space 推进对话，点击选项决定剧情走向。支持存读档、回退、历史记录、自动播放和画廊。

![游戏真实对白与选项界面](docs/screenshots/starlight-choice.webp)

<div align="center">
<img src="docs/screenshots/starlight-mobile-title.webp" alt="手机端标题界面" width="32%">
<img src="docs/screenshots/starlight-mobile-choice.webp" alt="手机端对白界面" width="32%">
</div>

以上均为实际运行截图。移动端浏览器对本地 HTML 文件的支持有所不同。

## 使用引擎制作自己的游戏

Galgame Web Engine 使用原生 HTML、CSS、JavaScript 和 JSON，不依赖前端框架。

```bash
./start.sh --port 10000
```

访问 `http://127.0.0.1:10000`。Windows 可运行 `start.bat 10000`。

- [英文项目主页](README.md)
- [完整游戏源码与打包指南](examples/starlight/README.md)
- [剧情格式](docs/STORY_SCHEMA.md)
- [架构](docs/ARCHITECTURE.md)
- [素材指南](docs/ASSETS.md)

引擎代码与文档采用 MIT 许可证。游戏素材来源及使用范围见 [NOTICE.md](NOTICE.md)。

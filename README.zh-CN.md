# Starlight Signal: The Last Station · 星光信号：最后一站

三段人生，一班末班车，一座站在人生十字路口的小镇。

你阔别四年后回到海边小镇 Bellweather，却发现车站即将关闭。昔日恋人 Elena 带来一封信，咖啡馆老板 Maya 正面临自己的选择，历史研究员 Iris 希望寻找失踪的协议，而站长 Owen 知道关于你父亲的往事。

**[下载 v2.0（2.3 MB）](https://github.com/bettercallcaleb/galgame-web-engine/releases/download/starlight-v2.0.0/Starlight-Signal.html)**

下载 HTML 文件后直接用浏览器打开，无需安装、服务器或联网。全英文对白。

![真实游戏标题界面](docs/screenshots/starlight-title.webp)

## 角色与支线

![游戏人物图鉴](docs/screenshots/starlight-cast.webp)

三条独立感情线、车站历史调查、家庭回忆支线、隐藏社区结局。不同选择会改变后续情节及结局。

- 168 个剧情节点、14 张插画、5 个结局，96 种完整选择组合。
- 单次路线约 3300–3430 个英文词，以每分钟 220 词估算约 15 分钟。
- 支持存读档、回退、历史记录、自动播放、人物图鉴及画廊。

![真实路线选择画面](docs/screenshots/starlight-routes.webp)

<div align="center">
<img src="docs/screenshots/starlight-mobile-title.webp" alt="手机端标题界面" width="32%">
<img src="docs/screenshots/starlight-mobile-choice.webp" alt="手机端对白界面" width="32%">
</div>

点击画面或按 Enter / Space 推进对白。以上均为实际运行截图。移动端浏览器对本地 HTML 文件的支持有所不同。新版存档与初版分开。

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

# 影视仓精选

原来的三个多仓地址继续使用。导入后选「饭太硬 · 精选」，首页默认站点为玩偶哥哥。普通搜索还会显示荐片、热播和橘猫的结果。「我的云盘┃配置」保留在站点列表中，不参与搜索。

| 入口 | 收录 | 地址 |
| --- | --- | --- |
| 常用 | 饭太硬精选、饭太硬完整、Qist、肥猫 | `https://cdn.jsdelivr.net/gh/afan-fan/tvbox@main/tvbox.json` |
| 精简 | 饭太硬精选、饭太硬完整、Qist | `https://cdn.jsdelivr.net/gh/afan-fan/tvbox@main/tvbox-lite.json` |
| 极简 | 饭太硬精选、饭太硬完整 | `https://cdn.jsdelivr.net/gh/afan-fan/tvbox@main/tvbox-mini.json` |

选择「饭太硬 · 完整」可直接加载[饭太硬](https://www.饭太硬.cc/)上游配置。该入口下的站点随上游变化。三个多仓均优先显示精选。

只用玩偶哥哥、荐片、热播、橘猫和云盘设置时，也可将下面的单仓地址直接填入「点播」。
```
https://cdn.jsdelivr.net/gh/afan-fan/tvbox@main/sites/fty.json
```

如果客户端仍显示旧列表，重新加载原配置。入口也可以使用 GitHub Raw 前缀 `https://raw.githubusercontent.com/afan-fan/tvbox/main/` 加上原文件名。

## 使用与维护

- 玩偶哥哥依赖网盘。按所选资源确认对应网盘和权限，仅使用有权访问的内容。不要把账号、授权信息或私人链接提交到仓库。
- 三份子仓分别引用各自的第三方插件。站名中的清晰度是来源标签，实际画质、速度与可用性取决于片源、网络、客户端及网盘条件。插件未在本仓托管，导入前请确认信任来源。
- 本仓入口与精选站点列表固定，检查脚本只读本仓文件，不会根据网络状态删除或替换线路。运行 `python tools/check.py` 可核对结构。旧的 iOS 配置单独维护。
- [来源与检查范围](STATUS.md)

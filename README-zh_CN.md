# nikon-df-recipe

一组以经典胶片模拟为灵感的 Nikon 自定义优化校准（Picture Control，.NCP）配方，涵盖富士、柯达、理光、宝丽来等风格，适用于尼康数码单反/无反相机（在 Nikon DF 上测试）。

## 配方列表

**原图（未处理参考）** —— 请与下表各配方的效果图对比：

![原图](previews/source.jpg)

| 编号 | 文件 | 风格 | 效果图 | 建议色温 (K) |
|------|------|------|--------|--------------|
| 01 | `PICCON01.NCP` | 爱克发 APX100（复古德系黑白） | ![](previews/PICCON01.jpg) | — |
| 02 | `PICCON02.NCP` | Cinebass（尼康×RED 官方联名，柔和电影感） | ![](previews/PICCON02.jpg) | 5000 |
| 03 | `PICCON03.NCP` | CineStill 800T（钨光夜景电影感） | ![](previews/PICCON03.jpg) | 3800 |
| 04 | `PICCON04.NCP` | 富士 Acros 黑白 | ![](previews/PICCON04.jpg) | — |
| 05 | `PICCON05.NCP` | 富士 Classic Chrome | ![](previews/PICCON05.jpg) | 5200 |
| 06 | `PICCON06.NCP` | 富士 Eterna（电影感） | ![](previews/PICCON06.jpg) | 4600 |
| 07 | `PICCON07.NCP` | 富士 Instax 拍立得 | ![](previews/PICCON07.jpg) | 5500 |
| 08 | `PICCON08.NCP` | 富士 Pro 400H（粉彩清新） | ![](previews/PICCON08.jpg) | 5600 |
| 09 | `PICCON09.NCP` | 富士 Superia 400 | ![](previews/PICCON09.jpg) | 5200 |
| 10 | `PICCON10.NCP` | 富士 Velvia 50（风光高饱和） | ![](previews/PICCON10.jpg) | 5200 |
| 11 | `PICCON11.NCP` | Ilford Delta 3200（高感黑白） | ![](previews/PICCON11.jpg) | — |
| 12 | `PICCON12.NCP` | Ilford HP5（报道黑白） | ![](previews/PICCON12.jpg) | — |
| 13 | `PICCON13.NCP` | Kodachrome 64 | ![](previews/PICCON13.jpg) | 5500 |
| 14 | `PICCON14.NCP` | 柯达 Ektar 100 | ![](previews/PICCON14.jpg) | 5500 |
| 15 | `PICCON15.NCP` | 柯达 Gold 200（复古暖黄） | ![](previews/PICCON15.jpg) | 4800 |
| 16 | `PICCON16.NCP` | 柯达 Portra 400 | ![](previews/PICCON16.jpg) | 5400 |
| 17 | `PICCON17.NCP` | 柯达 T-Max 100（细腻黑白） | ![](previews/PICCON17.jpg) | — |
| 18 | `PICCON18.NCP` | 柯达 Tri-X 400（经典黑白） | ![](previews/PICCON18.jpg) | — |
| 19 | `PICCON19.NCP` | 乐凯 Shield 400（国产黑白） | ![](previews/PICCON19.jpg) | — |
| 20 | `PICCON20.NCP` | 宝丽来 600 | ![](previews/PICCON20.jpg) | 6000 |
| 21 | `PICCON21.NCP` | 理光黑白（高对比） | ![](previews/PICCON21.jpg) | — |
| 22 | `PICCON22.NCP` | 理光负片 | ![](previews/PICCON22.jpg) | 5200 |
| 23 | `PICCON23.NCP` | 理光正片 | ![](previews/PICCON23.jpg) | 5500 |
| 24 | `PICCON24.NCP` | 布列松黑白（报道黑白，高对比） | ![](previews/PICCON24.jpg) | — |
| 25 | `PICCON25.NCP` | CineM Luizclas（复古电影感） | ![](previews/PICCON25.jpg) | 5200 |
| 26 | `PICCON26.NCP` | Luna（光影深邃风光，致敬 Luna_Atlantis） | ![](previews/PICCON26.jpg) | 5400 |
| 27 | `PICCON27.NCP` | Nature by Links（低对比淡雅，致敬尼康云创同名方案） | ![](previews/PICCON27.jpg) | 5600 |
| 28 | `PICCON28.NCP` | Painterly Light（油画柔光，致敬 D'Ann Boal） | ![](previews/PICCON28.jpg) | 5400 |
| 29 | `PICCON29.NCP` | Summertime Shine（夏日明快，致敬 Dondre Green） | ![](previews/PICCON29.jpg) | 5400 |
| 30 | `PICCON30.NCP` | Tim Storm（现代通透，致敬影视飓风） | ![](previews/PICCON30.jpg) | 5400 |
| 31 | `PICCON31.NCP` | LOMO 紫调 | ![](previews/PICCON31.jpg) | 6500 |
| 32 | `PICCON32.NCP` | 街头摄影 | ![](previews/PICCON32.jpg) | 5000 |
| 33 | `PICCON33.NCP` | X-Pro（跨洗风格） | ![](previews/PICCON33.jpg) | 5200 |

配方生成器：[`tools/generate_profiles.py`](tools/generate_profiles.py) —— 脚本内的配方表是唯一参数源，运行即可重新生成全部 `.NCP` 到 `profiles/`。

每个配方的效果图（样片按最终参数渲染）在 [`previews/`](previews/) 目录。

> 色温值为相机自定义白平衡（选择色温）的起始参考，请根据现场光线和个人口味微调。
>
> **建议使用基准 ISO（100–400）拍摄。** 这些配方按传感器完整动态范围设计，高感光度下色调曲线会先削高光、先抬噪声。

> 注意：尼康相机只识别 `NIKON/CUSTOMPC` 目录下命名为 `PICCONnn.NCP` 的文件。

## 安装方法

1. 下载你想要的 `.NCP` 文件。
2. 将文件复制到存储卡根目录的 `/NIKON/CUSTOMPC` 文件夹（如无则新建）：
   ```
   <存储卡根目录>/NIKON/CUSTOMPC/*.NCP
   ```
3. 在相机上进入：**菜单 → 拍摄菜单 / 优化校准设定 → 管理/保存优化校准 → 从存储卡复制优化校准**。
4. 逐个加载配方，可按需重命名。

详细步骤请参考相机说明书"自定义优化校准（Custom Picture Control）"章节。

英文说明见 [README.md](README.md)。

## 许可证

[MIT](LICENSE)

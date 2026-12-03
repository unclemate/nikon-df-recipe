# nikon-df-recipe

一组以经典胶片模拟为灵感的 Nikon 自定义优化校准（Picture Control，.NCP）配方，涵盖富士、柯达、理光、宝丽来等风格，适用于尼康数码单反/无反相机（在 Nikon DF 上测试）。

## 配方列表

| 编号 | 文件 | 风格 | 建议色温 (K) |
|------|------|------|--------------|
| 01 | `PICCON01.NCP` | 富士 Classic Chrome | 5200 |
| 02 | `PICCON02.NCP` | 富士 Eterna（电影感） | 4600 |
| 03 | `PICCON03.NCP` | 富士 Instax 拍立得 | 5500 |
| 04 | `PICCON04.NCP` | 富士 Acros 黑白 | 5600 |
| 05 | `PICCON05.NCP` | 日系清新 | 5800 |
| 06 | `PICCON06.NCP` | 街头摄影 | 5000 |
| 07 | `PICCON07.NCP` | 柯达 Portra 400 | 5400 |
| 08 | `PICCON08.NCP` | 宝丽来 600 | 6000 |
| 09 | `PICCON09.NCP` | 理光正片 | 5500 |
| 10 | `PICCON10.NCP` | 理光负片 | 5200 |
| 11 | `PICCON11.NCP` | 理光黑白 | 5000 |
| 12 | `PICCON12.NCP` | LOMO 紫调 | 6500 |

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

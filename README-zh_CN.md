# nikon-df-recipe

一组以经典胶片模拟为灵感的 Nikon 自定义优化校准（Picture Control，.NCP）配方，涵盖富士、柯达、理光、宝丽来等风格，适用于尼康数码单反/无反相机（在 Nikon DF 上测试）。

## 配方列表

| 编号 | 文件 | 风格 |
|------|------|------|
| 01 | `FUJI_CLASSICCHROME_01.NCP` | 富士 Classic Chrome |
| 02 | `FUJI_ETERNA_02.NCP` | 富士 Eterna（电影感） |
| 03 | `FUJI_INSTAX_03.NCP` | 富士 Instax 拍立得 |
| 04 | `FUJI_ACROS_04.NCP` | 富士 Acros 黑白 |
| 05 | `JPFRESH_05.NCP` | 日系清新 |
| 06 | `STREET_06.NCP` | 街头摄影 |
| 07 | `KODAK_PORTRA400_07.NCP` | 柯达 Portra 400 |
| 08 | `POLAROID600_08.NCP` | 宝丽来 600 |
| 09 | `RICOH_POSITIVE_09.NCP` | 理光正片 |
| 10 | `RICOH_NEGATIVE_10.NCP` | 理光负片 |
| 11 | `RICOH_MONOHC_11.NCP` | 理光黑白 |
| 12 | `LOMO_PURPLE_12.NCP` | LOMO 紫调 |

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

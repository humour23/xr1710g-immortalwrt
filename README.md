# ImmortalWrt for Gemtek XR1710G · Vantage + 7Dollar 双主题

底包：[naoki66/ImmortalWrt-for-Gemtek-brightspeed](https://github.com/naoki66/ImmortalWrt-for-Gemtek-brightspeed)（`master`，ImmortalWrt 25.12 线，kernel 6.18，profile `gemtek_xr1710g`）。

本仓库只做一层叠加，不改底包的设备树与镜像定义：

| 叠加项 | 来源 | 形式 |
|---|---|---|
| `luci-theme-vantage` | [anothaDev/luci-theme-vantage](https://github.com/anothaDev/luci-theme-vantage) | clone 后放入 `package/`，作为本地包 |
| `luci-theme-7dollar` | [itsmaiGe/luci-theme-7dollar](https://github.com/itsmaiGe/luci-theme-7dollar) | 同上 |

两个主题都走本地 `package/` 注入，不新增 `src-git` feed。原因是底包的 `scripts/check-distfeeds.sh` 会把非官方 git feed 渲染进 distfeeds，设备端 `apk update` 会因缺少 `packages.adb` 直接 404。

## 构建

Actions → **Build ImmortalWrt for Gemtek XR1710G (Vantage + 7Dollar)** → Run workflow。

- `base_ref`：底包分支，默认 `master`
- `jobs`：并行度，默认 4（Runner 16 GB 内存够用）

## 产物

`bin/targets/airoha/an7581/*.itb`，同时上传 artifact 与 Release。

XR1710G 走「原厂 U-Boot 分区 + chainloader」方案，镜像只能刷 `gemtek_xr1710g` profile，与 `-ubi` 变体、XG2010G 都不能互刷。

## 刷完切主题

LuCI → 系统 → 系统 → 语言和界面 → 设计，下拉里会多出 `Vantage` 与 `7Dollar`。两者都自带首页仪表盘（Vantage 的完整仪表盘需要另装 `luci-app-vantage`，本固件未包含）。

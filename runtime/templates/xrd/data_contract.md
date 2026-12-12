# XRD 数据合同

## 普通扫描

- 一列 `2Theta/TwoTheta/2θ/衍射角`，加一个或多个强度系列。
- 单系列保留原始强度；多系列只在 Origin 工作簿 helper 列中按最大绝对强度归一化并垂直错开。
- 不自动寻峰、物相匹配，也不添加 Miller 指数、材料参考峰或来源表中没有的谱线。

## Rietveld 精修

横轴沿用源表标明的物理量和单位。GSAS-II Publication 表头中的 `x, Q (A-1)`、`x, d-space (A)`、`x, TOF (msec)`、`x, E (keV)` 和 `x, 2theta (deg)` 分别表示不同坐标。程序不换算横轴数值，也不推测波长。Powder 表只有 `x` 时按唯一可识别的 `Instparm: Type` 判别坐标，缺少依据时保留原列名，出图前请核对仪器设置。

支持通用精修列名，以及 GSAS-II 官方 Powder CSV / Publication CSV：

- 必需：X/2θ、实测强度 `Obs/y_obs`、计算强度 `Calc/y_calc`。
- 可选绘图元素：背景 `Bkg/y_bkg`、文件中已提供的 `Diff`、具有明确物相身份的稀疏 Phase 刻线列。
- 独立的 `Q` 辅助列、`weight`、`Used`、`excluded`、`tick-pos`、`diff/sigma`（或 `diff/σ`）和 `Axis-limits` 均保留在源表中，不作为强度曲线。使用与排除标记不会自动删去观测点。
- Publication CSV 的 `Diff` 已包含上游显示位置，必须按源值直接绘制，不得再次偏移。
- 缺少背景、差值或物相刻线时明确报告“文件未提供”，不得补造。
- 未识别数值列和通用精修格式必须先由用户确认列用途。

所有源列和源文件字节均保持不变。允许的 helper 只能创建在 Origin 工作簿中，并在语义合同和验证报告中记录来源与用途。

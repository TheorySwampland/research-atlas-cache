# Attempt

- **目标：** 原始带符号 SU(N) 超共形指数的全区域 dressed 系数窗口熵命题。
- **状态：** 第十四批解析接续；原题仍未解决。
- **当前结论：** Newton 宏观残差具有精确无极点多项式检测量，系数转换损失仅 O(N)，但检测量的标量位移宽度为 O(N²)，尚不能直接用于缩小窗口下界。

## Current continuation

阅读 [第十四批](output/fourteenth-continuation.md)、[第十三批](output/thirteenth-continuation.md)、[Newton 分解](work/newton-rank-assembly.md)、[熵不变性](work/newton-macroscopic-entropy.md)。

源仓库只读，证明来源沿用 fa83ee2114784bf15feb4deebdc192b9a7d71d37。仅在本 attempt 写入。未进行数值界优化、算例或独立复核。

## Next

寻找标量位移 o(N²) 的 signed 局域检测量，或证明宏观 Newton 余项在目标电荷窗口的集中与非抵消。原始带符号范数下压力和三方向切线条件仍缺失。

# Attempt

- **目标：** 判定第 81 题精确带符号 SU(N) 超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 在完整取模障碍之后，用固定第一矩凸对偶、带符号二阶变分和实际复轮廓控制相位抵消。
- **状态：** 第七批已完成。扩大后的连续相位盒证书与独立的精确恒等式检查均实际运行 PASS；原始命题仍未解决。
- **一句话结论：** 四个物理相位半宽从 $10^{-6}$ 扩大到 $10^{-4}$，完整带符号指数满足 $|\mathcal I_N|\le\exp(2.045N^2+22N)$；原来的较小盒上仍可同时使用第六批界。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，采用固定提交 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批从 `research-cache/main` 的 `f84483b43449090d79777cc0af7d8883d6edf6d4` 接续。

优先阅读 [第七批报告](output/seventh-continuation.md)、[完整证明](work/signed-curvature-contour.md) 与 [来源及失败记录](work/signed-curvature-source.md)。

## Current result

保持 $P=e^{-1/17}$、$Q=e^{-50/17}$、$X=e^{-1}$ 和 $q=x_1x_2x_3/p$，在四个独立物理角满足
\[
|\alpha-0.3209109977740863|\le10^{-4},\qquad
|\beta_j+1.6732632256093569|\le10^{-4}
\]
的整个闭盒上，有
\[
|\mathcal I_N(\omega)|\le\exp\{2.045N^2+22N\},\qquad N\ge2.
\]
采用保持行列式的第一谐波图形轮廓，步长为 $17/1000$。完整源的二阶变分保留符号，用全模式步长为二的二次型控制；只有三阶及以后的指数尾部取模。对偶配方将全部测度的优化归约为六次多项式，1000 个连续第一矩区间共 7000 个 Bernstein 系数已逐项认证为正。

四维相位盒体积扩大 $10^8$ 倍，$N^2$ 阶上界从 $2.053$ 降为 $2.045$。线性秩代价从 $15N$ 增为 $22N$；在旧小盒上两个界都有效，新有限秩界在 $N>875$ 时数值更小。没有声称对每个有限秩都更优。

## Verification

[验证程序](script/signed_curvature_certificate.py)、[候选整数](script/curvature-dual-data.json) 与 [实际运行输出](output/signed-curvature-certificate.json) 均已保存。程序重新计算扩大盒上的源区间、无限尾部、两类带状二次型、连续对偶非负性、SU 因子和完整平滑代价。

[独立代数检查](script/signed_curvature_identity_check.py) 与 [输出](output/signed-curvature-identity-check.json) 使用 60 个 Gaussian 有理数实例核对一阶符号、二阶系数、距离二恒等式及平滑界。有限实例检查不代替一般解析证明。执行：

```sh
uv run --no-project python script/signed_curvature_certificate.py
uv run --no-project python script/signed_curvature_identity_check.py
```

两项均实际运行 PASS。既有区间模块的 Git blob 已核对，未修改。浮点探索不进入证明判断；未声称外部独立复核。

## History

前三批的取模障碍、任意秩依赖半径控制、显式电荷邻域与初始抵消保留于 [累计报告](output/report.md) 和 [第三批报告](output/signed-continuation.md)。第四批的一维归约保留于 [第四批报告](output/fourth-continuation.md) 与 [固定第一矩稳定性证明](work/fiber-pressure-rigidity.md)。

第五批的连续对偶和非负 Jackson 密度见证保留于 [第五批报告](output/fifth-continuation.md) 与 [对偶证明](work/fiber-dual-force.md)。第六批的第一谐波轮廓及 $2.053N^2+15N$ 界保留于 [第六批报告](output/sixth-continuation.md) 与 [轮廓证明](work/projected-contour.md)。这些旧证书与其原始适用域均未改变。

## Continuation

原始全区域系数窗口熵等式尚未证明或反驳；系数上界基准 $8.133312$ 未改变。新界仍高于引力 canonical 比较约 $0.306827$，扩大盒也不是整个物理相位环面。下一步应检验能够利用更大无极点域的完整有限乘积或多方向轮廓证书，保留碰撞、同伦与系数转移的证明条件。此前全半径取模障碍与源第 61 批的单全局曲率障碍仍在各自范围内成立。

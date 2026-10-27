# Attempt

- **目标：** 判定第 81 题精确带符号 SU(N) 超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 在完整取模方法障碍之后，用固定第一 Fourier 矩的凸对偶、全模式矩稳定性和实际复轮廓控制相位抵消。
- **状态：** 第六批已完成。新的有限第一谐波轮廓证书与精确恒等式检查均实际运行 PASS；原始命题仍未解决。
- **一句话结论：** 同一四维物理相位盒内，完整带符号指数满足 $|\mathcal I_N|\le\exp(2.053N^2+15N)$；相对于真实实压力的认证降低量达到 $0.0084$，是上一批安全降低量的 105 倍。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；上两级的 [problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，本批重新核对后仍采用固定提交 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。

优先阅读 [第六批报告](output/sixth-continuation.md)、[完整证明](work/projected-contour.md) 和 [来源与限制记录](work/projected-contour-source.md)。上一批为 `29c46c1fee123aade799faf28af8778f3f232bc3`。

## Current result

保留 $P=e^{-1/17}$、$Q=e^{-50/17}$、$X=e^{-1}$，四个独立物理相位分别满足
\[
|\alpha-0.3209109977740863|\le10^{-6},\qquad
|\beta_j+1.6732632256093569|\le10^{-6},
\]
并始终取 $q=x_1x_2x_3/p$。第五批的完整实压力夹逼
\[
2.06147<V(\omega)<2.06176
\]
继续成立。本批改用保持行列式的实际轮廓
\[
\theta_j\longmapsto\theta_j+\frac{i}{125}
\operatorname{Im}(e^{i\theta_j}\overline{z_1}).
\]
仅轮廓方向采用第一谐波，物理源不截断。其完整有限秩结果为
\[
|\mathcal I_N(\omega)|\le\exp\{2.053N^2+15N\}
\le\exp\{N^2[V(\omega)-0.0084]+15N\},\quad N\ge2.
\]
证明没有假定所有测度的第一变分均降低能量。完整对偶配方同时吸收可能不利的变分、保留实际位移方差的源余项与 Haar 碰撞项，再用全第一矩区间上的 6000 个正 Bernstein 系数认证。原 SU 标量因子被证明不超过一，Jacobian 与平滑代价均保留。

这些仍是固定模长、局部物理相位盒的 canonical 上界，不是原始系数窗口的新界；实压力下界也不是带符号指数下界。

## Verification

[新验证程序](script/projected_contour_certificate.py) 与 [运行输出](output/projected-contour-certificate.json) 均已保存。程序校验三项既有依赖的 Git blob，重新计算源区间、无限尾部、连续对偶非负性及正密度见证。另有 [精确恒等式检查](script/projected_identity_check.py) 与 [输出](output/projected-identity-check.json)，用于检查符号、秩因子、Haar 对角修正及 Jacobian；该有限实例检查不代替一般解析证明。

```sh
uv run --no-project python script/projected_contour_certificate.py
uv run --no-project python script/projected_identity_check.py
```

两项均实际运行 PASS。第五批的完整验证程序也在文件哈希核对后复跑并得到 PASS。浮点步长探索及其失效方向保存在 `explore/projected_probe.py` 和 `explore/projected-probe.json`，不进入证明判断。没有外部独立复核的声称。

## History

前三批的取模障碍、任意秩依赖半径控制、显式电荷邻域和初始抵消结果保留于 [累计报告](output/report.md) 与 [第三批报告](output/signed-continuation.md)。第四批的唯一固定第一矩优化、力稳定性及一维归约保留于 [第四批报告](output/fourth-continuation.md) 和 [fiber-pressure-rigidity.md](work/fiber-pressure-rigidity.md)。

第五批的连续凸对偶、全高能带力下界和 Jackson 核见证保留于 [第五批报告](output/fifth-continuation.md)、[证明](work/fiber-dual-force.md)、[整数输入](script/fiber-dual-data.json) 和 [验证程序](script/fiber_dual_certificate.py)。本批重用其全模式配方余项，没有把实平衡密度公式强加给一般近极大测度。既有证明与证书未被删除。

## Continuation

原始全区域系数窗口熵等式尚未证明或反驳；完整系数上界基准 $8.133312$ 未改变。新的 $2.053$ 局部 canonical 界仍高于引力目标约 $0.306827$，且未覆盖整个物理相位域。下一步需检验更强的多方向或有限乘积轮廓证书，并保持完整源、碰撞修正与同伦条件。先前全半径取模障碍及源第 61 批的单全局曲率障碍仍在各自适用范围内成立。

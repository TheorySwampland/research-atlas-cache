# BFSS 固定 Fock 归约与独立扩秩能量障碍

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 保留固定 Fock 窗口的指数精度归约，以相对熵控制真实热态及截断热态的伸缩恒等式，再检验源记录中的独立 tensor-color 扩秩。  
**状态：** 第七批推导及代数/模型校准完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 匹配动能与质量项的现有独立 tensor-color 构造，即使输入实际 Gibbs 态，输出试探能量密度也至少为 \(1/2\)，对秩倍数和辅助正交基一致；低能源态因此遭受非消失的自由熵损失。固定 Fock 近似不能消除这一损失。该下界只约束这类 ambient 试探态，不是目标 BFSS 热态能量的下界。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
本批既不更改题面，也不把辅助截断或某类试探态的失败当作原题的反例。

本批起始读取的缓存 main 为 `c6b75e17f8fc2613af5aac3cb0ea822529b9864a`，与第六批提交一致。源 main 再次核对为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。直接阅读第六批 [有限 Fock 秩归约](work/finite-fock-rank-reduction.md) 及源 [tensor-color 扩秩](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/tensor-color-amplification.md)，只修改本尝试目录。

前六批提交依次为 `df64c7a`、`a04c5fa`、`9df9425`、`f62d90a`、`0e38ab2`、`c6b75e1`。[第六批完整入口](https://github.com/ACACIA0047/research-cache/blob/c6b75e17f8fc2613af5aac3cb0ea822529b9864a/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留前批常数、量词、来源与索引；全部旧证明文件继续保留。

## 第七批：相对熵控制伸缩恒等式

写 \(H=T+V+F+M\)，其中 \(M=m^2W\)、\(W=n|X|^2/2\)。对任意有限能量物理密度矩阵 \(\sigma\)，令
\[
\mathfrak d=D(\sigma\|\rho_{n,\beta,m}),\quad
E_\sigma=\langle H\rangle_\sigma,\quad
\mathcal B_\sigma=E_\sigma+32(n^2-1)/m^2,
\]
\[
\mathcal V_\sigma
=2\langle T\rangle_\sigma-4\langle V\rangle_\sigma
-\langle F\rangle_\sigma-2\langle M\rangle_\sigma.
\]
对保持 Gauss 条件的酉伸缩直接使用 Gibbs 变分原理，而不形式地移动无界交换子，得到
\[
|\mathcal V_\sigma|
\le\frac{\mathfrak d}{\beta h}+64\mathcal B_\sigma h,
\qquad0<h\le1/4.
\]
在 \(\mathfrak d\le4\beta\mathcal B_\sigma\) 时，
\[
\boxed{|\mathcal V_\sigma|\le16\sqrt{\mathcal B_\sigma\mathfrak d/\beta}.}
\]
因此，固定正质量和正温度下，有界能量密度与 \(D(\sigma_n\|\rho_n)=o(n^2)\) 足以保证规范化伸缩缺陷趋零。实际 Gibbs 态满足精确 virial 恒等式；第六批的固定 Fock Gibbs 态则有 \(e^{-c n^{3/2}}\) 型规范化缺陷。

玻色整体反演另给出 \(\langle F\rangle_\sigma\le\mathfrak d/(2\beta)\)。对原 Gibbs 态及固定 Fock Gibbs 态，均有精确符号 \(\langle F\rangle\le0\)：后者的 cutoff 保持反演，却不保持伸缩，二者不能混淆。完整证明见 [relative-entropy-virial.md](work/relative-entropy-virial.md)。

## 第七批：实际 Gibbs 输入的独立扩秩仍有正能量下限

源构造将 \(q^2\) 个独立秩 \(n\) 副本以匹配动能、质量项的缩放嵌入秩 \(qn\)，并补齐辅助玻色和费米模式。其熵恰好乘以 \(q^2\)，但 Yukawa 与连通四次项的倍数不同。旧源已精确计算这些项；此前仅对一般物理试探态给出正负两种误差例子，尚未确定实际低能 Gibbs 输入的误差符号。

本批将辅助基的三次、四次迹系数作联合估计，再利用上述热态伸缩、反演符号和坐标不确定性，得到
\[
\boxed{
\frac{\operatorname{Tr}\Sigma_q(\rho_{n,\beta,m})H_{qn,m}^{\rm amb}}{(qn)^2}
\ge\frac12,
\qquad n,q\ge2,\quad\beta,m>0.
}
\]
常数未优化。设源能量密度为 \(e_{n,m}(\beta)\)、压力为 \(p_{n,m}(\beta)\)，则该试探态的自由熵满足
\[
\frac{S(\Sigma_q)-\beta\langle H_{qn,m}^{\rm amb}\rangle_{\Sigma_q}}{(qn)^2}
\le p_{n,m}(\beta)-\beta\left(\frac12-e_{n,m}(\beta)\right).
\]
源能量密度不超过 \(1/4\) 时，损失至少为 \(\beta/4\)，不能作为二倍、三倍秩迭代中的消失误差。

对充分大的固定 Fock 截断，此正能量下限只有 \(e^{-c n^{3/2}}\) 型修正；对次指数个不同辅助基的独立构造作概率混合，也只能多获得次广延混合熵，无法填补固定缺口。一般近 Gibbs 源态也有明确的相对熵修正版。

**这只是现有独立副本构造的障碍。** 输出不是已证明的目标 singlet 态，不能据此约束目标物理压力或断言原题为假。跨副本相关、经过定量控制的 singlet 后选择，以及其它保留相互作用的扩秩机制均未被排除。完整推导及适用范围见 [tensor-amplification-gap.md](work/tensor-amplification-gap.md)。

上述试探态能量下限及固定 cutoff 稳定性不依赖长篇广延热覆盖或 dilute-block 定理。只有进一步把“源能量密度足够小”落实到规定的低温、小质量区域时，才另行采用前批明确记录的热迹上下界；该条件推论保持先固定温度及小正质量、再取全秩序列的量词。

## 保留结果

前六批的实际空间局域化、费米占据边缘屏障、低/高玻色数谱屏障、保留重数的谱传输、显式限制核，以及几乎所有固定质量处的半径集中继续保留。第六批已经把每个固定正质量的完整热力学归约到一个充分大的固定 \(KN^2\) Fock 窗口，截断误差沿几何秩序列可求和。本批不改变这些结果的证据等级或质量适用范围。

新论证没有构造成功的跨秩热替代；它排除了一个此前对实际 Gibbs 输入仍留有符号余地的具体候选，并给出可复用的近 Gibbs 伸缩控制。

## 校准与证据边界

新增 [校准脚本](script/check_tensor_gap.py) 与 [运行记录](output/tensor-gap-verification.json)。运行命令：

~~~bash
OPENBLAS_NUM_THREADS=1 uv run --no-project --offline python script/check_tensor_gap.py
~~~

Python 3.13.5、NumPy 2.3.5 下共 **427 项代数与模型校准通过**：36 组辅助正交基、16 组独立色收缩与非高斯尺度混合矩、120 组精确有理数恒等式、3 个有理数常数检查、120 组形式矩预算、96 个有限矩阵热态/压缩例子、36 个精确挤压热振子例子。四次色收缩最大相对误差小于 \(1.4\times10^{-15}\)，压缩相对熵恒等式最大残差小于 \(9\times10^{-16}\)。

形式矩预算没有被冒充成已构造的 BFSS 态；这些检查均不是相互作用 BFSS Gibbs 模拟、同行独立复核、形式证明或精确低温系数证据。未修改的前批校准没有重复运行，本批没有使用子智能体独立复核。标准 virial 与热态变分方法的 primary-source 文献已在新证明中注明。

## 尚未闭合

固定小正质量下完整序列的大秩能量极限、随后零质量能量极限，以及低温 \(t^{14/5}\) 渐近与精确系数均未证明。

下一关键目标仍在固定广延 Fock 窗口中：构造带有必要跨副本相关或可控 singlet 投影的秩传输，同时控制完整 Hamiltonian 与剩余代数核。独立复制的正确熵倍数、空间局域化或单侧连续模，都不能替代这一步。

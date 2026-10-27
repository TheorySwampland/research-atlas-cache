# BFSS 实际 Gibbs 局域化、半径集中与费米核控制

**目标：** 接续源单元，判定 [题面](../../problem.md) 中指定的 BFSS 完整 singlet 能量极限与 \(t^{14/5}\) 系数命题。  
**路线：** 从逆质量尺度的实际 Gibbs 局域化继续推进球内问题，精确控制一个指数维数费米限制核的耦合与热权重，同时把质量响应转为实际半径的集中性。  
**状态：** 两批推导与可复现校准完成；原始命题仍未解决。  
**当前结论：** 首批的 \(R\sqrt N/m\) 硬壁归约保留。续批证明：删除一个复伴随费米种类的全占据扇区只造成消失的平面压力误差；适当选择自旋配对后，该扇区在足够低温、足够小的固定正质量下，实际 Gibbs 概率也沿全秩序列趋零。另在几乎所有固定正质量处，实际规范化半径围绕其秩依赖均值集中。完整限制核的跨秩控制仍缺失。

开始日期：2026-10-27（Asia/Shanghai）。
续批日期：2026-10-28（Asia/Shanghai）。首批已提交为 [df64c7a](https://github.com/ACACIA0047/research-cache/commit/df64c7a7de067fdbc229ef9a375953c70922e004)；续批沿用本尝试目录。

## 接续位置

只读源快照：
[ACACIA0047/bfss-matrix-model@1047166](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2)。
该热力学单元最新实质提交为 [9481dbe](https://github.com/ACACIA0047/bfss-matrix-model/commit/9481dbedea618b5c9251f1d092a342da3591eba0)，随后以 [c45a2ab](https://github.com/ACACIA0047/bfss-matrix-model/commit/c45a2abd2b4a6be62133d1b745aed043fb39ada8) 记录暂停与交接。整个源仓库头提交提到的 “batch 108” 属于另一研究单元，本尝试不据此编号。

题面要求依次取 \(N\to\infty\)、\(m\downarrow0\)、\(t\downarrow0\)，并得到
\[
\frac{e(t)}{t^{14/5}}
\longrightarrow
\frac9{14}\,4^{13/5}15^{2/5}
\left(\frac\pi7\right)^{14/5}.
\]
本批没有改变耦合、调节项、迹、能量零点或极限顺序。

## 续批结果：费米限制核与实际半径

### 1. 指数维数扇区可以在压力中删除

令 \(P\) 为某一个复伴随费米种类的全占据投影，\(Q=1-P\)，并以闭形式压缩定义
\[
A=PHP,\qquad C=QHQ,\qquad \mathcal B=QHP.
\]
原算符的空占据与全占据压缩精确同谱；空占据复制仍在 \(C\) 内。全部 Yukawa 耦合的 CAR 计算给出
\[
\mathcal B^*\mathcal B\preceq2N|X|^2P,\qquad
\|\mathcal B\phi\|^2\le\frac4{m^2}q_A[\phi].
\]
因此，对 \(I=[b,B]\)、\(0<m\le1\)，令
\[
L_{N,m,I}=27+\frac4b\left[
C_{b/4}+\frac{9(N-1)}{N^2}\log(1/m)
\right],
\]
则在 \(Nm\sqrt L\ge4\) 时，
\[
\boxed{
0\le\frac{\log Z_H(\beta)-\log Z_C(\beta)}{N^2}
\le\frac{\log2}{N^2}+\frac{2B\sqrt{L_{N,m,I}}}{Nm},
\qquad\beta\in I.
}
\]
这在每个固定正质量下是 \(O_{m,I}(N^{-1})\)；也允许 \(Nm_N\to\infty\) 的压力比较窗口。顺次删除全部八个种类的全占据扇区，误差上界乘八。证明不需要先假定压力极限存在，也不把压缩热迹当作实际测量概率。

首批构造的 \(\exp[(3/2-o(1))N^2]\) 内部核见证完全包含在这一类全占据扇区中。其维数与空间支撑并不阻止上述压力替代。其他部分占据关系和玻色迹恒等式所产生的限制核仍然存在。

### 2. 低温时，具体全占据扇区的实际 Gibbs 权重趋零

将复费米种类配成一条 \(\Gamma^9\) 正本征方向和一条负本征方向，可得精确恒等式
\[
A=\frac1{16}\sum_\alpha(Q_\alpha^{\rm ret})^2
+\frac18H_{\rm bos}+V_m.
\]
本批给出显式纯玻色估计
\[
H_{\rm bos}\succeq N\sum_I\operatorname{Tr}|X_I|,
\qquad
\inf\sigma(H_{\rm bos})\ge18e^{-6}(N^2-1).
\]
源记录已经蕴含存在某个广延玻色能隙；这里新增的是明确常数、加倍的迹范数系数及其在上述费米压缩中的用途。

写 \(g=(27/16)e^{-6}\)。压缩能隙与实际非对角耦合共同给出：每个能量 \(E\le gN^2/2\) 的原算符本征态满足
\[
\|P\psi_E\|^2\le\frac{16}{gm^2N^2}.
\]
再采用源记录的广延热上界与 dilute-block 正压力下界，存在有限 \(\beta_*\)，使每个固定 \(\beta\ge\beta_*\) 都有 \(m_0(\beta)>0\)，并且对每个固定 \(0<m<m_0(\beta)\)，充分大秩下
\[
\boxed{
\operatorname{Tr}(P\rho_{N,\beta,m})
\le\frac{16}{gm^2N^2}+e^{-N^2/2}.
}
\]
这次控制的是完整物理 Gibbs 态的实际概率。八个种类可以同时平衡配对，其全占据并集也满足乘八后的界。相应的谱能量加权概率亦趋零。质量和秩的顺序严格保留；没有从继承的压力下界推出对角质量窗口。

### 3. 几乎所有固定质量处，实际半径自平均

令 \(s=m^2\)、\(U_s=sW/N^2\)、\(p_N=N^{-2}\log Z_N\)。精确接触恒等式与文中证明的 Harris 谱不等式给出
\[
[W,[H_s,W]]=2W,\qquad
\operatorname{Var}_\rho(W)
\le\frac1{\beta^2}\partial_s^2\log Z_N+\frac\beta6\langle W\rangle.
\]
这把 imaginary-time 协方差转为实际坐标测量方差，未混淆 BMV 辅助变量。对 \(I=[b,B]\)、\(0<a\le1\)，设
\[
\kappa_N=\frac{9(N-1)}{2N^2},\qquad K_I=C_b+\frac{27B}{2},
\]
则
\[
\boxed{
\int_a^1\operatorname{Var}_{N,\beta,s}(U_s)\frac{ds}{s}
\le\frac1{N^2}\left[
\frac{2K_I+2\kappa_N\log(2/a)}{b^2}
+\frac{K_I+\kappa_N}{6}
\right].
}
\]
对固定 \(a>0\)，右端在秩上可求和。因此，对每个固定 \(\beta>0\)，在 \(s\in(0,1]\) 的一个零测集之外，实际半径方差沿完整秩序列趋零，且为 \(o(N^{-1+\varepsilon})\)，任意 \(\varepsilon>0\)。均值仍可随秩振荡；这个结论不能替代平面压力唯一性，也不能去掉原题中“每个温度、所有足够小质量”的要求。

上述平面尺度与热权重结论继续保留源热迹定理的研究记录证据等级；实际低温权重另外继承 dilute-block 下界。完整依赖与本批交叉核查边界见 [source.md](work/source.md)。

## 首批结果：逆质量尺度的实际局域化

写
\[
H_{N,m}=H_{N,0}+m^2W,\qquad
W=\frac N2|X|^2,\qquad H_{N,0}\succeq0.
\]
首先，单个归一化能量本征态满足完整证明的加权估计
\[
\left\|e^{\theta Nm|X|^2/2}\psi_E\right\|^2
\le 2\exp\left(\frac{4\theta E}{(1-\theta^2)m}\right),
\qquad 0<\theta<1.
\]
它直接给出真实空间插入的热迹不等式
\[
\left\langle e^{a_\beta m^2W}\right\rangle_{\beta,m}
\le2\frac{Z_{N,m}(\beta/2)}{Z_{N,m}(\beta)},
\qquad
a_\beta=\min\{1,3\beta/16\},\quad0<m\le1.
\]
该部分不使用源单元的长篇热覆盖证明；只使用原算符的非负性、局部动能和正质量谱。

再采用源记录中的
\[
Z_{N,m}(\beta)\le e^{C_{\beta_0}N^2}m^{-9(N-1)}
\]
及不变 Gaussian 试探下界。对固定逆温区间 \(I\)，得到
\[
\Pr_{\rho_{N,\beta,m}}\left\{
\frac{m|X|}{\sqrt{2N}}\ge r\right\}
\le2\exp\left[
N^2(K_I-a_Ir^2)+9(N-1)\log(1/m)
\right].
\]
这里是原相互作用 Gibbs 态中的空间测量概率。

更完整的统一表述如下。给定紧逆温区间 \(I\)、\(\eta\ge0\) 和 \(c>0\)，可选取与 \(N,m\) 无关的 \(R\)，使半径 \(R\sqrt N/m\) 的原 Hamiltonian 的 Dirichlet 限制满足
\[
\begin{aligned}
0\le N^{-2}(\log Z-\log Z^D)&\le C e^{-cN^2},\\
\|\rho-\rho^D\|_1&\le C N e^{-cN^2/2},\\
N^{-2}\big|\langle H\rangle_\rho-\langle H^D\rangle_{\rho^D}\big|
&\le C N e^{-cN^2/2},
\end{aligned}
\]
对所有充分大的 \(N\)、\(\beta\in I\) 和 \(e^{-\eta N}\le m\le1\) 一致成立。
对每个固定 \(p>0\)，同一误差阶也控制
\[
\left|
\left\langle(m^2W/N^2)^p\right\rangle_\rho
-\left\langle(m^2W/N^2)^p\right\rangle_{\rho^D}
\right|.
\]
能量结论通过有限秩的方差与凸割线估计得到，没有假定未知平面压力可微。

## 与已有结果的区别

旧单元的 radial-core-reduction.md **已经**证明固定正质量的实际 Gibbs 尾、硬壁配分函数、迹范数和能量归约。本批复用其 entropy–IMS 与凸割线方法，不重复认领这些结论。

旧文显示的充分半径在小质量下为 \(O_I(\sqrt N/m^2)\)。本批将其改进为 \(O_I(\sqrt N/m)\)，使实际 Gibbs 控制达到新近径向变分估计的尺度，并给出质量窗口与误差常数。该尺度是充分上界，不声称等于物理典型半径。

对角窗口只表示截断逼近有效；没有证明对角热力学极限等于题面的顺序极限。

## 证明入口

| 文件 | 内容 |
| --- | --- |
| [gibbs-radius-tail.md](work/gibbs-radius-tail.md) | 截断 Agmon 权重、实际指数矩、半径尾及混合能量尾 |
| [dirichlet-pressure-transfer.md](work/dirichlet-pressure-transfer.md) | entropy–IMS、硬壁压力误差、相对熵恒等式与迹范数 |
| [energy-window-transfer.md](work/energy-window-transfer.md) | 明确质量窗口内的统一能量与标量调节项矩传递 |
| [interior-kernel-obstruction.md](work/interior-kernel-obstruction.md) | 大费米限制核仍存在于内部，不能用空间局域化删除 |
| [balanced-spin-compression.md](work/balanced-spin-compression.md) | 空/满压缩同谱、精确 CAR 非对角界、平衡自旋正平方恒等式 |
| [extreme-sector-pressure-deletion.md](work/extreme-sector-pressure-deletion.md) | 删除一个或八个全占据扇区的全温压力误差及质量范围 |
| [bosonic-compression-gap.md](work/bosonic-compression-gap.md) | 显式玻色能隙、十四实费米压缩的质量一致能隙与谱比较 |
| [low-temperature-extreme-weight.md](work/low-temperature-extreme-weight.md) | 完整 Gibbs 态的低温实际扇区概率及能量加权概率 |
| [mass-averaged-radius-concentration.md](work/mass-averaged-radius-concentration.md) | 实际半径方差的对数质量积分界与全序列几乎处处集中 |
| [source.md](work/source.md) | 源版本、证据等级、继承边界与后续方向 |

## 校准

执行：

~~~bash
uv run --no-project --offline python script/check_confinement.py
~~~

受限运行环境可改用显式可写缓存：

~~~bash
uv --cache-dir /tmp/bfss-uv-cache run --no-project --offline python script/check_confinement.py
~~~

[校准脚本](script/check_confinement.py) 与 [结果](output/verification.json) 包含 1095 个检查：精确有理数的逆温损失及质量窗口常数、完整可解振子热迹、带负势但整体非负的位移振子、局域化 Gaussian 的指数率。它们用于核对系数与尺度，不是 BFSS 模拟、证明认证或低温系数证据。

续批新增 [压缩与响应校准](script/check_compression_and_response.py) 及 [结果](output/compression-response-verification.json)，同样仅需 Python 标准库：

~~~bash
uv --cache-dir /tmp/bfss-uv-cache run --no-project --offline python script/check_compression_and_response.py
~~~

新增 55 个独立模型校准全部通过：40 个显式四模 Fock 矩阵例子核对空/满 CAR 通道恒等式及 600 个正半定主子式；15 个 80 位精度振子例子核对普通方差、Duhamel 协方差、接触项及配分函数的质量二阶导数。它们不是相互作用 BFSS 数据，不能替代解析证明。

## 尚未闭合

| 原题要求 | 本批后的状态 |
| --- | --- |
| 每个所需固定正质量下的全序列大 \(N\) 能量极限 | 未证明；已归约到一致控制的实际球内问题 |
| 随后的 \(m\downarrow0\) 能量极限 | 未证明；不能把局域化当作秩唯一性或极限交换 |
| 每个足够低温度的有效性 | 未证明；本批在任意固定紧逆温区间上给出逼近 |
| \(t^{14/5}\) 及精确系数 | 未证明；没有匹配的实际低能态密度渐近 |

后续优先控制删除上述极端费米扇区之后仍然存在的限制核，并比较完整 singlet Hamiltonian 的跨秩传输。旧源已经有单侧相对秩连续模，不能把该结果重新当作缺失环节；还需要足以选出同一极限的双侧比较或全局放大机制。半径集中仅排除了几乎所有固定质量处的宏观径向涨落，尚未选出公共半径均值或角向矩阵律。以上新结果均未计算实际低能态密度的匹配渐近，因此没有得到 \(t^{14/5}\) 或其精确系数。

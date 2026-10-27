# BFSS 逆质量尺度的实际 Gibbs 局域化

**目标：** 接续源单元，判定 [题面](../../problem.md) 中指定的 BFSS 完整 singlet 能量极限与 \(t^{14/5}\) 系数命题。  
**路线：** 利用已有广延热迹上界、物理超对称非负性与 Agmon 加权恒等式，将逆质量尺度的径向变分控制推进为实际 Gibbs 控制，并传递到硬壁截断的能量。  
**状态：** 本批推导与可复现校准完成；原始命题仍未解决。  
**一句话结论：** 在保留原 Hamiltonian、全部费米子和完整 singlet 迹的条件下，可用半径 \(R\sqrt N/m\) 的实际 Dirichlet 球，以指数小的误差逼近配分函数、Gibbs 态、能量和任意固定次标量调节项矩；常数在明确的小质量窗口内一致，但球内的全序列秩比较仍缺失。

开始日期：2026-10-27（Asia/Shanghai）。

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

## 新结果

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

## 尚未闭合

| 原题要求 | 本批后的状态 |
| --- | --- |
| 每个所需固定正质量下的全序列大 \(N\) 能量极限 | 未证明；已归约到一致控制的实际球内问题 |
| 随后的 \(m\downarrow0\) 能量极限 | 未证明；不能把局域化当作秩唯一性或极限交换 |
| 每个足够低温度的有效性 | 未证明；本批在任意固定紧逆温区间上给出逼近 |
| \(t^{14/5}\) 及精确系数 | 未证明；没有匹配的实际低能态密度渐近 |

后续优先比较球内的完整 singlet 热力学，而不是再次构造一般热覆盖。已有占据数 Galerkin 归约可继续使用；仍需控制跨秩 Hamiltonian 传输与限制核的热权重。内部核见证维数为 \(\exp[(3/2-o(1))N^2]\)，并可保留在 \(O(\sqrt N)\) 半径、\(O(N^2)\) 试探能量范围内；这排除了“核只在外部”的简化，但不说明其 Gibbs 权重占优。

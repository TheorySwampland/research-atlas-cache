# 把一般四次方向约化到固定个 Majorana 模式

**结论**　对 [#63](../../problem.md) 的原高斯模型，任意预选的算符范数有界四次式，在所有指数窄窗中的压缩，都可由只涉及固定个 Majorana 方向的部分一致逼近。给定误差所需的方向数与 $N$ 无关。证明用 [bootstrap.md (10)](bootstrap.md) 的整窗三次测试界，进一步将 [direction.md (17)](direction.md) 中的一次交换子范数换成系数欧氏范数。

## 结论与量词

取预先给定的实四形式 $a\in\Lambda^4\mathbb R^N$ 和对应的四次 Hermitian 算符 $A=\Gamma(a)$，其中 $\Gamma$ 采用 [source.md](source.md) 的约定。右端的 $\|A\|$ 取全空间算符范数，在本题上也等于正宇称块范数，见 [direction.md (18)](direction.md)。定义线性映射

$$
 T_a:\mathbb R^N\longrightarrow\Lambda^3\mathbb R^N,\qquad
 T_a v=\iota_v a ,
$$

其中 $\iota_v$ 以方向 $v$ 作内乘，两边均用实欧氏范数。记奇异值为 $s_1\ge\cdots\ge s_N\ge0$。预先选定对应的右奇异向量正交基，$U_r$ 为前 $r$ 个方向的张成，$a_r$ 是 $a$ 在 $\Lambda^4 U_r$ 上的正交投影，$A_r=\Gamma(a_r)$。

固定 $b>0$ 和 $0<\delta\le1$。以至少 $1-e^{-bN}$ 的概率，对全部 $0\le r\le N/2$ 和全部 $|I|\le N^{-2}e^{-\delta N}$ 同时有

$$
 \boxed{\quad
 \|P_I(A-A_r)P_I\|
 \le C_{b,\delta}\sqrt{\|A\|s_{r+1}}
 \le C'_{b,\delta}\frac{\|A\|}{(r+1)^{1/4}},
 \qquad P_I=\mathbf1_I(H).
 \quad}
 \tag{1}
$$

第二步用了 $\sum_j s_j^2=4\|a\|_2^2\le4\|A\|^2$，因为每条四元组计四次，而 $\|a\|_2$ 是归一化 Hilbert–Schmidt 范数。可预选 $\exp(O(N))$ 个方向，同时适用时只需调整常数。特别地，若 $\|A\|=O(1)$ 且 $s_4=o(1)$，取 $r=3$ 就得到 $\|P_I A P_I\|=o(1)$。这允许最多三根方向有正常数的系数内乘范数。对单个固定四次单项式，前四个奇异值都为一，(1) 不给趋零结论。

## 指定外侧方向的估计

先考虑确定分解 $\mathbb R^N=W\oplus V$，$d=\dim W\ge N/5$。令

$$
 A_\circ=i\sum_{j=1}^d\gamma_jY_j,\qquad Z_{ij}=i\gamma_iY_j ,
$$

其中 $\gamma_j$ 属于 $W$，$Y_j$ 是只使用 $V$ 的 Hermitian 三次式。假设 $\|A_\circ\|\le C_0$，并且

$$
 \sup_{\|v\|_2=1}\left\|\operatorname{coeff}\left(\sum_j v_jY_j\right)\right\|_2
 \le \tau,\qquad 0<\tau\le1 .
 \tag{2}
$$

这里的 $\tau$ 是系数上界。要证除概率至多 $e^{-bN}$，有

$$
 \sup_{|I|\le N^{-2}e^{-\delta N}}
 \|P_I A_\circ P_I\|\le C_{b,\delta,C_0}\sqrt\tau .
 \tag{3}
$$

若 $\tau\le N^{-3}$，则 $\|\operatorname{coeff}(A_\circ)\|_2\le\sqrt N\,\tau$，用 [time.md (5)](time.md) 的四次式确定界，即有 $\|A_\circ\|\le C N^{3/2}\tau\le C\sqrt\tau$。以下取 $N^{-3}\le\tau\le1$。

### 较宽谱块中的速度

令 $H_0$ 为一个原样本，$P_0$ 遍历 $H_0$ 的全部宽度至多 $N^{-2} e^{-\delta N/2}$ 的谱块。由 [bootstrap.md (10)](bootstrap.md) 对三次子空间 $\operatorname{span}\{Y_j\}$ 的同时结论，除概率至多 $e^{-(b+3)N}$，有

$$
 \sup_{P_0,\ \|v\|_2=1}\left\|\sum_j v_j Y_j P_0\right\|\le C_{b,\delta}\tau .
 \tag{4}
$$

固定一个这样的 $P_0$，对其像内任一单位向量 $\psi$，令 $m_{ij}=\langle\psi,Z_{ij}\psi\rangle$。在两个实单位向量上配对，由 (4) 得 $\|m\|_{\rm op}\le C_{b,\delta}\tau$。另一方面

$$
 \|m\|_{\rm tr}=\sup_{O\in O(d)}\sum_{ij}O_{ij}m_{ij}\le\|A_\circ\|\le C_0 .
$$

这是因为每个 $\sum_{ij} O_{ij}Z_{ij}$ 都是 $A_\circ$ 在 $W$ 上正交旋转所得，与它在全空间有相同的范数。用全空间范数也包括行列式为负的旋转。由 $\|m\|_{\rm F}^2\le\|m\|_{\rm tr}\|m\|_{\rm op}$，有

$$
 \sup_{\|C\|_{\rm F}=1}
 \left\|P_0\sum_{ij} C_{ij} Z_{ij} P_0\right\|
 =\sup_{\psi}\|m\|_{\rm F}
 \le C_{b,\delta,C_0}\sqrt\tau .
 \tag{5}
$$

此处 $\sup_\psi$ 和 $m$ 都以给定的 $P_0$ 为准。估计对全体 $P_0$ 同时成立，不需要对各谱块分别取并集。

### 缩窗与旋转

取独立的原样本 $G$，写 $H'=\sqrt{1-\alpha^2}\,H_0+\alpha G$，其中

$$
 L_1=\delta N,\qquad L_0=L_1/2,\qquad l=L_1-L_0,\qquad
 \alpha=N^{-10}e^{-(L_0+L_1)/2}.
$$

由 (2) 的矩阵范数界，可按 [direction.md (3)](direction.md) 的高斯分解写成

$$
 G=G_\circ+\frac1{\sqrt M\,\tau}\sum_{ij}x_{ij}Z_{ij},\qquad
 M=\binom N4 .
$$

其中 $x_{ij}$ 为独立标准高斯，余项 $G_\circ$ 与之独立。对满足 (4) 的主体，固定任一 $P_0$ 并给定 $G_\circ$。在 $P_0$ 的像空间上，对 $P_0 H'P_0$ 重复 [bootstrap.md (5)](bootstrap.md) 的列估计。这里由 (5) 取

$$
 \Lambda_0=\frac{C_{b,\delta,C_0}\alpha}{\sqrt{M\tau}},
 \qquad t_j=\frac{N^2}{\alpha}e^{jl/(4N)},
 \qquad a_j=(8\Lambda_0t_j)^{-1}.
$$

故 $a_0=O(\sqrt\tau)$，初始 Fourier 权的总成本仍为 $e^{O(N)}$。$\tau\ge N^{-3}$ 保证条件背景周围的网点数也在 $e^{O(N)}$ 内。列估计先给出 $C_b(N/l)^2\Lambda_0^2$，再乘回 $M\tau^2/\alpha^2$，所以对宽度至多 $\alpha N^{-2}e^{-l/4}$ 的有效谱块 $P_{\rm eff}$ 有

$$
 \left\|\sum_{ij}(P_{\rm eff}Z_{ij}P_{\rm eff})^2\right\|
 \le C_{b,\delta,C_0}\tau .
$$

选择常数时可吸收所有 $P_0$，使条件失败概率至多 $e^{-(b+3)N}$。在 $\|G\|\le C_b\sqrt N$ 的事件上，由 [bootstrap.md (6)](bootstrap.md)，$H'$ 的每个目标窗投影 $P'$ 都满足 $\|(1-P_{\rm eff})P'\|\le C_b(e^{-l/2}+N^{10}e^{-l/4})$，这里允许按窗选取有效谱块。由 $\|Z_{ij}\|\le C\sqrt N\,\tau$，换回 $P'$ 后的列范数误差是 $o(\sqrt\tau)$。因此在原样本的分布下，除概率至多 $e^{-(b+1)N}$，

$$
 \sup_{|I|\le N^{-2} e^{-\delta N}}
 \left\|\sum_{ij}(P_I Z_{ij}P_I)^2\right\|\le C_{b,\delta,C_0}\tau .
$$

最后用 [direction.md (5)](direction.md) 的 Haar 矩阵估计，$p=N$、$d\ge N/5$。按 [bootstrap.md (8) 后的无条件旋转](bootstrap.md)，可在同一列范数事件上将 $W$ 的独立旋转共轭回原样本。至多 $D(D+1)/2$ 个非零投影的并集仍可由矩估计支付，得到 (3)。这里利用的是原模型的旋转不变性，结论未对任意确定背景作出断言。

## 按奇异方向分解

将 $A$ 归一到 $\|A\|=1$，略去 $A=0$。固定右奇异向量基，记 $K=U_r^\perp$，$k=N-r\ge N/2$。将 $A$ 按 $K$ 中出现的标签数分成 $A^{(j)}$，$j=0,\ldots,4$。其中 $A^{(0)}=A_r$，全部分量都有绝对常数范数上界。确实，对 $K$ 内的标签作独立的随机变号，每个符号均值为 $x\in[-1,1]$。其平均是算符范数收缩，并将 $A$ 变为 $\sum_j x^j A^{(j)}$。用五个固定互异点插值即可。取 $x=0$ 还说明 $\|A_r\|\le1$。

对 $1\le j\le4$，在 $K$ 中均匀取 $\lfloor k/2\rfloor$ 个基方向张成 $W$，$V=W^\perp$。在 $A^{(j)}$ 中只保留恰有一个 $W$ 标签的部分，记为 $A_\circ$。再用一次上面的插值，得到 $\|A_\circ\|\le C_0$。对每个单位 $v\in W$，其三次系数内乘是 $\iota_v a$ 在相应三元组上的正交投影，故系数范数至多 $s_{r+1}(T_a)$。这里 $s_{r+1}(T_a)$ 记第 $r+1$ 个奇异值，等于前面的 $s_{r+1}$。若它为零，该部分自动消失。否则有 $s_{r+1}\le \|a\|_2\le1$，可在 (2) 中取 $\tau=s_{r+1}$。

每条四元组被保留的概率为

$$
 p_j=\frac{\binom j1\binom{k-j}{\lfloor k/2\rfloor-1}}
                {\binom k{\lfloor k/2\rfloor}}\longrightarrow \frac j{2^j}.
$$

故 $A^{(j)}=p_j^{-1}\mathbb E_W A_\circ$，所有 $p_j$ 都有正常数下界。调整 $b$，同时对至多 $4(N+1)2^N$ 个选择使用 (3)，对 $W$ 平均后将四个次数相加，再恢复齐次性即得 (1)。

## 对原题的意义

记 $\mathcal E_N$ 为[题面](../../problem.md)的全部中心带正宇称单位本征态。以下两条在原高斯分布下等价，空带事件可单独忽略，见 [ward.md](ward.md)。

* 对每个固定坐标的四次单项式 $\Gamma_S$，有 $\sup_{\psi\in\mathcal E_N}|\langle\psi,\Gamma_S\psi\rangle|\to0$ 依概率成立。
* 对每个预先指定的实四次方向列 $A_N$ 满足 $\|A_N\|\le1$，有 $\sup_{\psi\in\mathcal E_N}|\langle\psi,A_N\psi\rangle|\to0$ 依概率成立。

从第一条到第二条，给定误差后先选足够大的固定 $r$ 使 (1) 的第二个上界小于一半误差。再用确定旋转把 $U_r$ 化为前 $r$ 根坐标，原样本分布不变。$A_r$ 的四次系数平方和至多为一，故对这固定个坐标的有限项用第一条和 Cauchy–Schwarz 即可。反向为特例。若两条都换成固定 $\delta$ 下所有 $N^{-2} e^{-\delta N}$ 窗的压缩范数趋零，也有相同的等价。

这没有把预选的 $A_N$ 换成依样本选择的全部四次方向的上确界。原题所需的固定局部四次测试仍是等价命题中未证明的一侧，其他局部偶阶也未由此解决。

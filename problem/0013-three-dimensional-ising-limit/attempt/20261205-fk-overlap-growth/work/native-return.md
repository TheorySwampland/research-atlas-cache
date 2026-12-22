# 真实自由子盒的一次接合

在 \(D_{2\ell}\) 的八枚边长 \(\ell\) 的子盒上，\(P\) 为八份真正自由 FK 内图的乘积律。记 \(\eta\) 为这些内边，\(\tau\) 为母块接缝，\(h(\eta,\tau)\) 为接缝环数。每取一个新的 \(\ell\)，都从该尺度的原临界子盒出发。由此避开[固定微观尺度重复损失的亚临界比较](local-deficit.md)。

## 接缝回来一次值多少

写 \(Z(\eta)=E_{\tau\sim{\rm Ber}(t)}2^{h(\eta,\tau)}\)。给定 \(\eta\) 后，用密度 \(2^h/Z(\eta)\) 抽缝，得条件律 \(K_\eta\)。令 \(k_{xy}(\eta)=K_\eta(x\leftrightarrow y)\)，所有连通都包括 \(\eta\) 已有的内边。则真实母盒的二点为
\[
 G_{2\ell}(x,y)=a_{xy}+b_{xy},\qquad
 a_{xy}=E_P k_{xy},\quad
 b_{xy}=\frac{\operatorname{Cov}_P(k_{xy},Z)}{E_P Z}\ge0.             \tag{1}
\]
\(a_{xy}\) 已经按完整商图抽缝。\(b_{xy}\) 只计恢复真实子盒取样概率增加的连通。正号来自 \(P\) 的 FKG 及两个函数随已有连接递增。

在一份内图上，考虑强制认同两枚不同分量 \(u,v\)，记新报告为 \(\eta^+\)。在旧缝律中令 \(I=\{u\leftrightarrow v\}\)、\(C=\{x\leftrightarrow y\}\)，\(\rho=K_\eta(I)\)。令 \(\gamma\) 为 \(x,y\) 在旧图分开、但它们分别连至 \(u,v\) 或 \(v,u\) 的概率。逐构形有 \(h(\eta^+,\tau)-h(\eta,\tau)=\mathbf1_I\)，因为原来异簇的两端如果已由缝接通，预先收缩才能使接缝的合并次数少一。故
\[
 \frac{Z(\eta^+)}{Z(\eta)}=1+\rho,\qquad
 k_{xy}(\eta^+)-k_{xy}(\eta)
   =\frac{\operatorname{Cov}_{K_\eta}(\mathbf1_C,\mathbf1_I)+\gamma}{1+\rho}.
                                                                         \tag{2}
\]
第二式使用强制认同新接通 \(x,y\) 的情形与 \(I\) 互斥。两项均非负。式 (2) 也适用于加入一条子盒内部物理键。若两端本已同簇，两项增量都置零。若原来分开，固定其它全部内边时，这条键在真实母盒内边边际中的开关赔率，相对自由子盒的赔率精确乘 \(1+\rho\)。\(\rho\) 在旧图上测量从一端出去、借接缝回到另一端的概率。

## 一代的非负分解

选定内边 \(e_1,\dots,e_N\) 的顺序。把已揭示的前 \(i-1\) 条键记作 \(\mathcal F\)，令 \(p_i=P(\omega_{e_i}=1\mid\mathcal F)\)。对函数 \(f\) 设
\[
 D_i f=E_P[f\mid\mathcal F,\omega_{e_i}=1]-E_P[f\mid\mathcal F,\omega_{e_i}=0].
\]
条件 FK 的边界单调性给 \(D_i k_{xy},D_i Z\ge0\)。两个条件期望鞅的同步增量给精确分解
\[
 b_{xy}=\frac1{E_PZ}\sum_i E_P\!\left[p_i(1-p_i)D_i k_{xy}\,D_i Z\right].
                                                                         \tag{3}
\]
在一份给定前史上，按 \(e_i\) 关闭的条件律完成其余内边。若 \(e_i\) 两端分开，在这份完成后的报告上用 (2) 的 \(\rho,\gamma\)；已相连则两量记零。比较 \(e_i\) 开、关时其余内边的条件律，先在关闭的完成上强制开键，再增大其它边，得到
\[
 D_i k_{xy}\ge E_0[\gamma/(1+\rho)],\qquad
 D_i Z\ge E_0[Z\rho].                                                    \tag{4}
\]
因此可以只保留挑中的内边、只计 \(\gamma\)，且两个因子可用同一前史下两份独立的完成求积。不同前史的概率仍须按 (3) 支付。固定一条内边的条件改变量直接对所有边求和，缺少这道前史权重。

写 \(d_{xy}=G_\ell(x,y)\) 若两站在同一个子盒，否则置零。\(k_{xy}\) 保留所有已有连接，故 \(a_{xy}\ge d_{xy}\)。按有序站对求和，
\[
 s_{2\ell}-s_\ell
 =\frac1{8\ell^3}\sum_{x,y\in D_{2\ell}}
   \left[(a_{xy}^2-d_{xy}^2)+2a_{xy}b_{xy}+b_{xy}^2\right] .          \tag{5}
\]
这三个量均使用一代真实临界子盒。第一个量涵盖精确商图中能够建立的全部连接；后两项把报告的选择偏差变成双 FK 交叠。可以对指定区域或站对保留这些非负量。[有限梯图的逐构形有理数核对](check_cycle.py)

## 稀疏出现的一代增长就足够

**判据。** 若在任意无界子列上 \(s_{2\ell}/s_\ell\ge1+c\)，某个 \(c>0\)，则依[仓内原格反泡图引理](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)可得方差归一非高斯子列。式 (5) 中任选一部分的总和若达到 \(c s_\ell\) 即足够，包括只用 (4) 给 \(b_{xy}\) 的下界。

证明只需一个自由边界估计。若 \(B_{2r}/B_r\to1\)，单调性给 \(B_{\lfloor ur\rfloor}/B_r\to1\) 对每个固定 \(u>0\) 成立。此时
\[
                              s_L/B_L\longrightarrow1 .                 \tag{6}
\]
事实上取 \(0<\alpha<1/4\)，只保留到盒边至少 \(\alpha L\) 的站 \(x\) 及 \(|y-x|_\infty\le\alpha L/2\)。自由盒的六面镜像比较给
\[
 0\le G_\infty(y-x)-G_{D_L}(x,y)\le Cq(\lfloor c\alpha L\rfloor),
 \qquad q(r)=G_\infty(re_1).
\]
MMS 轴向比较给 \(r^3q(r)^2\le C(B_r-B_{\lfloor r/10\rfloor})\)，因为可以在该壳中取 \(c' r^3\) 个 \(|z|_1\le r\) 的点。故上面的逐点误差对这批 \(y\) 的平方和为 \(o(B_L)\)，对内区的 \(x\) 一致。无限格在 \(|y-x|_\infty\le\alpha L/2\) 上的平方和是 \((1+o(1))B_L\)。用 \(\ell^2\) 三角不等式即得 \(\liminf s_L/B_L\ge(1-2\alpha)^3\)。由[交叠式 (1)](overlap-gluing.md#正的二阶量)有 \(s_L\le B_L\)，令 \(\alpha\downarrow0\) 完成证明。[Camia–Jiang–Newman 的骨架反射，式 (38)–(58)](https://arxiv.org/html/2011.02814#S3) · [仓内六面误差推导](https://github.com/TheorySwampland/ising-model-cache/blob/81f308fd60a18d63cc625e6eee4234f5b461fd67/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

若所有子列都高斯，原格反泡图引理迫使 \(B_{2r}/B_r\to1\)。由 (6) 必有 \(s_{2\ell}/s_\ell\to1\)，与判据假设矛盾。因此足以在一列真实母盒上证出相对增长，尺度之间可以任意稀疏。目前 (3)–(5) 给出每代可相加的准确正项，远距离报告的[总倍率下界](local-deficit.md#远距离连接实际需要的报告权)还未给其中任一代支付 \(c s_\ell\) 的下界。

进一步可以只计相邻两枚真实子盒中一对分离的镜像窗，这保留了整个泡图倍径增长判据。[单盒的边界奇偶公式](mirror-face.md)

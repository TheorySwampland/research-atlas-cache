# 弱尾判别与强补偿

沿用[首层记号 (1)–(4)](bulk.md)。$\chi_*(T)=\max_u\sum_v T_{uv}$ 是非负对称二点矩阵 $T$ 的最大行和，亦上盖其欧氏算子范数。$g_T=T(0,\cdot)$ 是原点行向量。对任意站集 $W$ 记 $B_W(T)=\sum_{x\in W}g_T(x)^2$。以下 $C$ 表示绝对常数，带下标时允许依赖所列参数。

## Sol 的弱尾判别

记 $K^\circ$ 为将 $K_D$ 对角置零的矩阵，$\nu_m=\sup_u\|K^\circ(u,\cdot)\|_2$。比较于全格并用 Parseval，写 $\omega(p)=2\sum_{i=1}^3(1-\cos p_i)$，有

$$
 \nu_m^2\le\int_{[-\pi,\pi]^3}
       \frac{m^4}{(m^2+\omega(p))^2}\frac{dp}{(2\pi)^3}
 \le C\min(1,m^3).                                                   \tag{5}
$$

最后一步把积分在 $|p|=m$ 处分开，亦可用核的行和至多一。令 $\chi_*=\chi_*(P)$。在 $H$ 上加尾的前后有 $H\le F$，若 $a\chi_*<1$，则

$$
 \|g_F-g_H\|_2
 \le \frac{a\nu_m\,\chi_*^2}{1-a\chi_*}.                            \tag{6}
$$

确实 $H\le P$，Lebowitz 积分比较逐元给 $F-H\le\sum_{j\ge1}(HaK^\circ)^j H$。第一个尾因子满足 $\|g_H K^\circ\|_2\le\chi_*\nu_m$，随后 $\|H\|_{2\to2}\le\chi_*$、$\|K^\circ\|_{2\to2}\le1$。对级数求和即得 (6)，也可处处把 $\chi_*$ 换为 $\chi_*(H)$。若先在 $P$ 上单独加尾，同式把 $H$ 换为 $P$。从 $P$ 同时降低近邻逆温和加尾的总改变量还含 $g_H-g_P$。[原矩阵微分比较 (11)–(12)](../20261208-fast-decaying-interaction/compensation.md)

以 $G_c,q,u_r$ 分别记原无限临界二点、轴向二点 $q(r)=G_c(0,re_1)$、盒磁化率 $u_r=\sum_{Q_r}G_c(0,x)$。在所有原场子列高斯的反设下，仓内反泡图给

$$
 B_{cR}/B_R\longrightarrow1,\qquad
 \varepsilon_{R,L}:=\frac{u_{2L}}{R^{3/2}\sqrt{B_R}}\longrightarrow0
 \quad\text{当 } L/R=M>2\text{ 固定}.                               \tag{7}
$$

非整数半径取整，首式对每个固定 $c>0$ 成立。第二式也可直接由首式推出。把和拆在 $Q_{\lfloor\gamma R\rfloor}$，Cauchy–Schwarz 后，内区除以 $R^{3/2}\sqrt{B_R}$ 至多 $C\gamma^{3/2}$，外区至多 $C_M\sqrt{(B_{2L}-B_{\lfloor\gamma R\rfloor})/B_R}$。先令 $R\to\infty$ 再令 $\gamma\downarrow0$。自由域单调性给 $\chi_*\le u_{2L}$。于是 $mR\asymp1,\ a\chi_*\le\theta<1$ 时，(6) 是 $o(\sqrt{B_R})$。又 $S_H\le B_{2R}-B_R=o(B_R)$，得 $S_F=o(B_R)$。若 $I_H\ge c B_R$ 或直接有 $I_F\ge c B_R$，便有 $S_F/I_F\to0$。[反泡图的全高斯推论](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

## 在调后模型自身估计

取 (3) 的体相阈值或其高温侧，允许 $m,\lambda,\delta$ 逐盒变化。全格平移不变混合核的色散为

$$
 {\cal E}(p)=\kappa\omega(p)+a\frac{\omega(p)}{m^2+\omega(p)}.
$$

键面反射后的交叉核半正定。具体地，横向作傅里叶变换，纵向格林函数在距镜面 $i,j\ge0$ 处的交叉元是 $c(p_\perp)t(p_\perp)^{i+j+1}$，$c>0,\ 0<t<1$，由一维三项差分方程可得。偶环的周期化再加反向像，仍是正秩一项之和。最近邻键也满足键面条件。因此自旋对作用的高斯支配给 $\widehat G(p)\le1/{\cal E}(p)$。这里无向键算一次。在严格高温侧没有零频原子。阈值处可先在固定有限自由盒对射线乘 $s<1$，用无限高温自由态上盖，最后送 $s\uparrow1$。每个有限盒的矩连续，这个次序保留同一自由盒的上界。[Panis，反射正性与红外界 §3.2–3.3](https://arxiv.org/html/2309.05797v2#S3.SS3) · [ADCS，命题 1.3](https://www.unige.ch/~duminil/publi/Ising3d.pdf#page=8)

由 $1/{\cal E}\le a^{-1}(1+m^2/\omega)$，对半径 $2r$ 的盒指标测试。位移在 $Q_r$ 的重叠体积至少为盒体积的固定比例。质量为零的三维格林函数在半径 $4r$ 内行和至多 $Cr^2$，亦可在频域用 $|\widehat{\mathbf1}_{Q_{2r}}|\le |Q_{2r}|$ 单独积分 $|p|\le1/r$，其外用 Parseval。由此全格盒磁化率至多 $C(1+m^2r^2)/a$。空间 MMS 比较给 $G(0,x)\le G(0,re_1)\le C r^{-3}\sum_{Q_r}G(0,y)$，$r=|x|_\infty\ge1$，下界求和只需 $|y|_1\le r$。坐标格点面和对角面在联合模型 (2) 中都是分隔面，固定面变量后用铁磁 FKG。对于坐标键面，分别把每条过面的 $e^{cww'}$ 写成 $e^{-c(w^2+w'^2)/2}\mathbb E e^{\sqrt c\,Z(w+w')}$，$Z$ 为标准高斯，$w$ 可为自旋或辅助场。条件于桥变量后两半反射相同，得到所用的 MMS 顺序。只在无限高温态用这一步，再以自由域单调性上盖有限 $F$。[局域辅助场的 MMS 证明，§5.1](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md)

因此在本自由盒有如下三个带单位的上界，

$$
 \begin{split}
 a\chi_*(F)&\le C(1+m^2 L^2),\\
 \sqrt{S_F}&\le \frac{C(1+m^2R^2)}{a R^{3/2}},\\
 I_F&\le 1+\frac{C}{a^2}(1+m^2+m^4 R).
 \end{split}                                                         \tag{8}
$$

第一式用每行的位移均在 $Q_{2L}$。第二、三式分别在外壳和内盒逐层求和 $F(0,x)^2\le C a^{-2}(r^{-3}+m^2/r)^2$。内盒对角项须单列。

一个完全在调后模型闭合的例子是固定 $\lambda>0$，取真阈值、$c_0\le mR\le C_0$、$L\ge(2+\gamma)R$，$\gamma>0$ 固定。由 (3)，$a$ 上下均为正常数，$I_F$ 介于一与常数。对每个外壳点 $x$ 有 $K_D(0,x)\ge c_{\gamma,c_0,C_0} R^{-3}$。为证此式，在 $Q_{(2+\gamma')R}$ 中杀边，$0<\gamma'<\gamma$。写 $K=m^2\int_0^\infty e^{-m^2 t}\exp[-t(6\mathbf1-A)]\,dt$。立方的热核是三条区间核的乘积。在 $t\in[TR^2,2TR^2]$，每个区间的正弦展开首项至少为 $c_{\gamma',T}/R$，因两端都离边界至少 $\gamma'R-O(1)$。取固定充分大的 $T$，第 $k\ge2$ 项与首项的比绝对值之和至多 $C_{\gamma'}\sum_{k\ge2} e^{-cT(k^2-1)}<1/2$。积分此段即得。小半径可调整常数。把直接键下界代入，实得

$$
                       cR^{-3}\le S_F/I_F\le C R^{-3}.              \tag{9}
$$

常数可依赖 $\lambda,c_0,C_0,\gamma$。这里格林函数传播跨过约 $R$ 个原格距，(9) 同时算到了内盒的自相关与外壳的 $\asymp R^3$ 个端点。盒余量更小时，(4) 的实际核条目仍适用。

## 移除弱尾限制

另有一个有限图混合比较，对所有 $a$ 都成立。若 $T$ 是在铁磁 $H$ 上增加非负对称无对角矩阵 $E$ 所得的二点，则逐元

$$
                 0\le T-H\le HET,\qquad T-H\le TEH.                \tag{10}
$$

证明取一份增键图的 $0,x$ 源电流和一份旧图的无源电流。在第一份中按耦合把每根电流拆作旧色和增量色，旧色与第二份共用同一套边权。若 $0,x$ 在两份旧边并图中连通，沿旧路换源，恰抵消「增键图无源、旧图有源」的全部权重。余下正权即 $T(0,x)-H(0,x)$ 乘两个无源配分和。在旧并图的 $0$ 分量 $C$ 上，$x\notin C$，有源电流必有增量单位跨出。按所有这样的单位上盖一次，撤去一根 $u\in C,v\notin C$ 的单位，阶乘权给因子 $E_{uv}$。沿旧并图的 $0,u$ 路换源，旧图得到 $0,u$，增键图得到 $v,x$。放松其余约束得到 $H(0,u)E_{uv}T(v,x)$，求和即第一界。转置给第二界。相同端点的差为零。此处的换源只在共享的旧边上进行。[有限电流换源公式](https://arxiv.org/html/1912.07973v4#A1.SS2)

以 $E=aK^\circ$ 代入 (10)，用 (5)、(8)，得到无小量条件的单侧界

$$
 D_{\rm tail}:=\|g_F-g_H\|_2
 \le a\nu_m\|g_H\|_1\,\chi_*(F)
 \le C\min(1,m^{3/2})(1+m^2 L^2)\|g_H\|_1.                        \tag{11}
$$

特别地，$mR\asymp1,\ L=MR$ 且 $M$ 固定时，所有真临界或高温侧补偿均有 $D_{\rm tail}\le C_M R^{-3/2}\|g_H\|_1$，由 (7) 这就是 $o(\sqrt{B_R})$。从 $g_H\le g_P$ 得到可从下方传回的有限盒界

$$
 \sqrt{S_P/I_P}\ \ge\
 \left[\sqrt{I_F/I_P}\sqrt{S_F/I_F}
             -D_{\rm tail}/\sqrt{I_P}\right]_+ .                    \tag{12}
$$

$[z]_+=\max(z,0)$。这是只舍去外壳上局键弱化之损失的一侧。接下来用内外响应同权比较作进一步抵消。另有较短的全强度排除法。$a\chi_*\le1/2$ 时用 (6)，其余用 (8)，直接得

$$
 \sqrt{S_F/B_R}\le\sqrt{(B_{2R}-B_R)/B_R}
                   + C\bigl(1+(mR)^2\bigr)\varepsilon_{R,L}.        \tag{13}
$$

弱档使用 $(mR)^{3/2}\le 1+(mR)^2$。这允许 $L/R$ 或 $mR$ 变化，只须重新检查右端。任一这些端点若在全高斯反设下既满足右端趋零又有 $S_F/I_F\ge c>0$，必有 $I_F/B_R\to0$。

## 实际温差与内盒

有限盒内 $g_P$ 到 $g_H$ 的热差逐点至多 $6d B_{2L}$。沿最近邻耦合积分 $\partial_\kappa G\le G A_D G$，逐方向对边的起点求和用 Cauchy–Schwarz 即得。又设 $b_h=12q(2h)$，六面反射在原最近邻盒给 $0\le G_c(0,x)-g_P(x)\le b_h$，$x\in Q_{2R}$。对每个 $s\le R$ 有

$$
 I_F\ge I_H\ge B_s-2u_s(b_h+6dB_{2L}),\qquad
 0\le B_R-I_P\le 2b_h u_R .                                        \tag{14}
$$

六面各用一次逐对的出面损失，平方差用 $2G_c$ 乘一次损失。具体地，关于外层面 $T$ 的反射 $\vartheta_T$ 贡献至多 $2G_c(0,\vartheta_T x)$。因一枚源固定在盒心，对 $x\in Q_s$ 可将 $b_h$ 改紧为 $12q(2(L+1)-s)$。在内盒该量至多 $12q(R)\le C u_R/R^3$，故全高斯反设下 $I_P/B_R\to1$ 对全部 $L\ge2R$ 一致。另一种对有限热预算的保证来自 $|\partial_\kappa\|g\|_2|\le6\chi_*\|g\|_2$（全盒行向量）。积分后舍去 $Q_R$ 外至多 $B_L-B_R$ 的平方和，得 $I_H\ge e^{-12d\chi_*} I_P-(B_L-B_R)$。因此在固定 $M$ 的反设下，$d\chi_*=O(1)$ 已能保内盒固定比例。[六面反射 QB6–QB10](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md) · [前次平均平方泡的热损失](../20261205-local-interaction-tuning/multiscale-return/bubble.md)

还有两种情形可直接排除调后正份额，取固定 $M>2$、$mR\asymp1$。

* 若 $aR^{3/2}\to\infty$，(8) 使 $S_F=o(1)$，而 $I_F\ge1$。若仅有 $\liminf aR^{3/2}>0$，则 $S_F=O(1)$。在 $d\to0$ 的子列，可以先把 $H$ 限制在任意固定小盒内取参数极限，再扩大这些小盒。原三维临界泡发散，故 $I_H\to\infty$。在 $d$ 远离零的子列，$H$ 的无限磁化率有界，MMS 给 $\sqrt{S_H}\le C R^{-3/2}\chi_{\rm nn}(\kappa)$，(11) 也至多是这个量级，故 $S_F=o(1)$。[三维临界泡发散，定理 1.8](https://arxiv.org/html/2404.05700v2#S1.SS2.SSSx3)
* 若只用全高斯反设，仓内热估计给 $\chi_{\rm nn}(\beta_c-d)=d^{-1+o(1)}$ 于 $d\downarrow0$。故对固定 $\epsilon>0$，$d\ge R^{-3/2+\epsilon}$ 时，上一个磁化率估计仍使 $S_F=o(1)$。$d\le R^{-3/2-\epsilon}$ 时，由 (7)、$u_{2L}=R^{3/2+o(1)}$ 和 (14) 则有 $I_H/B_R\to1$。两者之间的温差不能用这些幂界直接结算。[原高温磁化率 (2)](../20261205-thermal-variance-window/ATTEMPT.md)

在附加尾形 $q(r)\asymp r^{-3/2}(\log r)^\alpha,\ \alpha\ge0$ 下，真阈值还可覆盖全部尾强。仅余 $a<R^{-3/2}$。若 $d>0$，阈值必须有 $a\chi_{\rm nn}(\kappa)\ge1$，否则沿同一射线略升逆温仍可用 (3) 的有限行和界。仓内给 $\chi_{\rm nn}(\beta_c-d)\le C d^{-1}(\log(1/d))^{2\alpha+1}$，故 $d\le C R^{-3/2}(\log R)^{2\alpha+1}$（$d<R^{-2}$ 时直接成立）。在 (14) 取 $s=\lfloor R/(\log R)^K\rfloor$，$K$ 固定且充分大。此时 $B_s/B_R\to1$、$B_{2L}/B_R\to1$、$d u_s=o(1)$，得到 $S_F/I_F\to0$。一般尾形下，调后份额若沿一列有固定正下界，必要条件为 $aR^{3/2}\to0,\ d=R^{-3/2+o(1)}$ 且 $I_F/B_R\to0$。[对数幂热界及历史泡 (6)–(7)](../20261205-thermal-variance-window/ATTEMPT.md)

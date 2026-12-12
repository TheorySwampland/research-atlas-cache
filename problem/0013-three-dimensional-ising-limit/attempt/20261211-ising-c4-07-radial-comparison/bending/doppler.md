# 远角环内趋零降频的消去

本端 ising-07，Lacia。固定一枚实际切线。沿用[两楔条带](strip.md)、t16w [极点 (1)–(4)](../../20261211-conformal-locality/light/pole.md)及[全角 (1)–(6)](../../20261211-conformal-locality/light/angle.md)的候选输入，另用 t16x [远楔 (3)](../../20261211-ising-kac-fold/mirror/remote.md)的有界算子楔对易版本。参考其[全群 (2)–(5)](../../20261211-ising-kac-fold/mirror/entire.md)。记 $P=(A,P_x,P_y)$ 为物理平移生成元，$E=1+A$，$a,b$ 为光向动量，$U_s$ 为将 $v$ 变为 $e^s v$ 的纵推进。算子共轭记为 $\alpha_g$，平移共轭为 $\tau_p$。本页保留[条带稿](strip.md)的统一真空负图；不要求有侧型在算子图上一致有界。

## 结论

设 $\ell_R\to\infty$，$1\ll r_R\ll\ell_R$，即 $r_R\to\infty$ 且 $r_R/\ell_R\to0$，两列允许与 $R$ 以任意速度比较。在时空中取紧含 $W_+=\{x>|t|\}$ 的固定紧集 $\mathcal C$，取任意 $\|B_R\|\le1$ 局域于 $\ell_R\mathcal C$ 中。给定 Schwartz 窗 $\kappa$，其 Fourier 转移紧支在 $\Delta b<0$ 或 $\Delta a<0$，令
$$
        C_R=\int \kappa(p)\tau_{r_R p}(B_R)\,d^3 p .
$$
令 $Z_R= b^2\widehat h\, c_R/d_R$ 为 t16w 极点稿、全角稿的真实记录，$h$ 为任意固定复 Schwartz 窗，$d_R\ge1$ 且
$\|(1+M)^{-m}c_R\|\le C d_R$。则
$$
                    \boxed{\quad \|C_R Z_R\|\longrightarrow0 .\quad} \tag{1}
$$
在负楔的相应紧集同样成立。$C_R$ 的降频量只要求与 $1/r_R$ 同阶。特别，任意固定物理转移间隙的[远楔消去](../../20261211-ising-kac-fold/mirror/remote.md)在这种环带上可伸至严格大于 $1/\ell_R$ 任意发散倍数的间隙。若两方向各有一份紧支转移，可先分开。没有断言临界量 $r_R\asymp\ell_R$ 的消去。

## 推进至微观频率以前

取 $r=r_R$。先以光滑截断将 $\kappa$ 限在 $|p|\le c\ell_R/r$ 内，保留较小的同心球，$c$ 固定小。得到 $\widetilde C_R$，与原来相差 $o(1)$ 于算子范数，仍局域于稍大而固定的正楔紧集按 $\ell_R$ 的放大内。置 $Q_R=\widetilde C_R^*\widetilde C_R$。任意 $j\ge1$ 次平移导数的算子范数至多 $C_j r^{-j}$，由分部积分直接得到。共轭后的 $Q_R(s)=\alpha_{U_s}(Q_R)$ 只须将 $1/r$ 换成 $e^{|s|}/r$。反射 $JQ_R J$ 同样成立。

先取 $h$ 紧支光滑。按极点稿，将 $Z_R$ 替换为条带稿使用的真实涂抹向量 $Z_R^{\rm app}$。这里在源窗取 $\partial_v h$，因 $ib(-ib)=b^2$。任意固定能量图误差 $O(R^{-\nu})$，$\nu>0$ 固定。对复窗取线性组合，仍在两楔分别作真空腿交换。这里交换子所需的另一槽为任意平移光滑有界楔元，直接用所引 t16x 远楔 (3) 后的证明。以下 $p$ 只表示 $t,x$ 的平移，$h_p^{(1)}$ 为所用源窗固定这两坐标后的横剖面，$T(p)$ 为平移酉。按条带稿的上条带定义
$$
      H_R(z)=\int\langle Z_R^{\rm app},
              T(p) B_R^+(h_p^{(1)}) U_z Q_R\Omega\rangle\,d^2p .
$$
仅在此式及相同输入中 $B_R^\pm$ 指极点的有侧型，与没有上标的外测试无关。下边、上边的主项分别为
$$
      \langle Z_R,Q_R(s)Z_R\rangle,\qquad
      \langle Z_R,\alpha_{U_s}(J Q_R J)Z_R\rangle .
$$
在 $|s|\le\log r$ 上，两边的误差均至多
$$
                     C(R^{-\nu}+e^{|s|}/r) .                         \tag{2}
$$
确实在此段两种外测试的各固定阶平移导数一致有界，高阶图的两型替换花 $O(R^{-\nu})$。在两边交换后将外测试从 $p$ 搬回零，用到的每份导数差再花一次 $C e^{|s|}/r$，可用上页条带稿 (5) 的真空负图证明。在全部实轴上，$H_R$ 两边都有
$$
                    C(1+e^{|s|}/r)^{m_1}                             \tag{3}
$$
的上盖，只须保留完整的平移导数代价。这里未对 $s$ 求导，$B_R$ 可完全不具推进连续模。内部以高斯乘子给同一上盖，见条带稿 (6)。对每个固定 $R$ 的初始粗界只需有限指数增长。


## 误差不能简单乘推进区间的总长

当 $\log r$ 无任何上盖时，(2) 还不够。这里利用两型在真空上的精确相等，暂时保持 $Z_R^{\rm app}$ 为两边的同一份主波。它以足够高的固定图逼近 $Z_R$ 即可。对任一实横窗 $f$，记
$\Delta_R(f)=B_R^+(f)-B_R^-(f)$。有适当固定的 $m,q,\gamma>0$ 使
$$
 \boxed{\quad
  \|E^{-m}\Delta_R(f)\mathbf1_{\{A\le d\}}\|
               \le C_f\min(R^{-\nu},R^q d^\gamma),\qquad 0<d\le1 .
      \quad}                                                        \tag{4}
$$
$C_f$ 只需固定有限阶半范数。第一项即原图界。核对第二项如下。

按[极点稿](../../20261211-conformal-locality/light/pole.md#从有侧核到精确极点)，固定 $\kappa_0>0$ 充分小，调用单边磨光密度，故差只在
$$
      \alpha\gamma_b<0,\qquad
      |\alpha\gamma_b|\ge c R^{2-\kappa_0}
$$
有贡献。这里 $\alpha,\gamma_b$ 是两槽 $a,b$ 的有号转移。在不含光向荷的一项该下盖还可用 $c R^2$。实核稿及[倾楔稿的点型](../../20261211-conformal-locality/light/tilted.md#有界能带与有侧支撑)给两侧的磁型 $T$ 在每槽
$(1+a)^\theta (1+b)^{m_2}$ 图上的上盖 $C_f R^{q_0}$，其中 $\beta/2<\theta<1/2$。确实纵向点导数只加 $b$ 的幂，横向调制用一次范数，实核矩形的对数以 $\theta-\beta/2$ 吸收。磨光密度的各固定阶损失均是 $R$ 的固定幂。

取 $A\le d$ 的软单位向量 $\psi$ 和任意光滑 $\xi$。对 $g=e^{\pm iR y}$，$H_g=bG_g$ 保持 $b$，且
$$
      \|(1+a)^{1/2}H_g\psi\|
                 \le C(1+R)\sqrt d .
$$
确实在 $b>0$ 的截面上，$D_*=\sqrt{2ab}$ 满足
$\|D_*G_g v\|\le C(\|D_*v\|+R\|v\|)$，由完整位置型的半阶图界，见[法向间隙](../../20261211-conformal-locality/light/gap.md#高端的半阶)。而 $\sqrt a H_g$ 的范数就是 $\sqrt{b/2} D_*G_g$ 的范数。真空上 $H_g$ 为零。因此有 $H_g$ 在软槽的费用至多 $C_f R^{q_1}\sqrt d\,\|E^m\xi\|$。

若 $H_g$ 在另一槽，则 $H_g\xi$ 仍有 $(1+a)^{1/2}(1+b)^{m_2+1}$ 图上盖 $C(1+R)\|E^m\xi\|$。当 $\alpha>0$ 时 $-\gamma_b\le C d$，故左侧只须 $a\ge c R^{2-\kappa_0}/d$。当 $\alpha<0$ 时 $-\alpha\le C d$，故只须 $b\ge cR^{2-\kappa_0}/d$。也可直接按这两个输出投影的并集取型配对。两种情形分别多得 $d^{1/2-\theta}$ 和 $d$。不含 $H_g$ 时同理。使用有限能带的转移支撑后按共同图的级数撤带即可。由此得到 (4)。

写 $u(s)=e^{|s|}/r$。在 $u(s)\le1$ 时，对任一正整数 $j$，
$$
        \|A^j U_s JQ_R J\Omega\|\le C_j u(s)^j .
$$
因真空能量为零，把全部 $A$ 移成时间对易子。将这份输入按 $A\le u(s)^{1/2}$ 和余段分开，前者用 (4)，后者用任意高阶图截尾。于是两型替换的误差至多 $C\min(R^{-\nu},R^q u(s)^\delta)$，某个固定 $\delta>0$。由两个上盖的几何插值，存在 $\delta_1>0$ 使它至多 $C R^{-\delta_1}u(s)^{\delta_1}$。$Z_R^{\rm app}$ 仍用原两型共同的精确真空波，故没有别的 $R^{-\nu}$ 常误差。特别在 $|s|\le\log r$ 上
$$
 \begin{split}
   |H_R(s)-\langle Z_R^{\rm app},Q_R(s) Z_R^{\rm app}\rangle|
                        &\le C u(s)^{\delta_2},\\
   |H_R(s+i\pi)-\langle Z_R^{\rm app},
                   \alpha_{U_s}(J Q_R J) Z_R^{\rm app}\rangle|
                        &\le C u(s)^{\delta_2}
 \end{split}                                                        \tag{5}
$$
其中 $0<\delta_2<1$ 固定。


## 到达 $\log r$ 以前固定距离

令 $L=\log r$。在矩形 $|s|\le L,\ 0\le\theta\le\pi$ 上，(3) 给 $H_R$ 一致有界，(5) 给上下边虚部上盖 $C e^{-\delta_2(L-|s|)}$。对任意 $0<d_0<\delta_2$，用正调和函数
$$
           e^{-d_0 L}\cosh(d_0 s)\cos(d_0(\theta-\pi/2))
$$
同时上盖四边，再用最大原理得
$$
        |\Im H_R(s+i\theta)|\le C e^{-d_0(L-|s|)} .
$$
在中线且 $|s|\le L-1$，调和内点导数界和 Cauchy–Riemann 方程给 $|H_R'(s+i\pi/2)|\le C e^{-d_0(L-|s|)}$。因此从零积至任意 $|s|\le L-S$，误差至多 $C e^{-d_0 S}$，$S>2$。从中线沿竖直方向积到高度 $\eta\in(0,1)$，导数界只多付距边界的倒数，故误差至多 $C e^{-d_0 S}|\log(\eta/2)|$。

回到实边时，不必假设外测试对推进有导数。由 t16w [全角 (5)](../../20261211-conformal-locality/light/angle.md#一致的-lorentz-模)，$Z_R^{\rm app}$ 对推进的一致连续模在列上极限后成立。仅把移动作用于两份向量，实边主项在 $s$ 全轴都有同一连续模；事实上对 $|t|\le1$，差至多 $C(|t|+R^{-c})$，某个 $c>0$。在 $|s-s_0|\le1$、$|s_0|\le L-S$ 的底边，故
$$
   |H_R(s)-H_R(s_0)|
      \le C\big(|s-s_0|+ R^{-c}+e^{-\delta_2(S-1)}\big).
$$
取下边半径一的上半圆盘，在其圆弧只用 (3) 的统一上盖。对点 $s_0+i\eta$，底边距 $s_0$ 大于 $\sqrt\eta$ 的部分及圆弧的调和测度至多 $C\sqrt\eta$，由上半平面 Poisson 核或半圆盘共形映射即得。故实边换到该点的上极限误差至多 $C(\sqrt\eta+e^{-\delta_2(S-1)})$。取 $\eta=e^{-d_0 S}$，合并前述界并恢复 $Z_R,C_R$，得到
$$
   \boxed{\qquad
     \limsup_R\ \sup_{|s|\le\log r_R-S}
       \left|\|\alpha_{U_s}(C_R) Z_R\|^2-\|C_R Z_R\|^2\right|
                        \le C e^{-d_1 S},\qquad d_1>0 .
       \qquad}                                                       \tag{6}
$$
这里截断与未截断之间的算子范数差在每次共轭后不变。取上极限时先固定 $S$。真正重要的是 (5) 的非均匀小量沿推进积分可付清，不从一个固定长度的条带结论直接迭代。

## 有利方向和空间角复制

取 $s=\log r_R-S$ 或其相反数，使负转移所对应的光向分量被放大 $e^{|s|}$。确实算子推进使转移动量按坐标变换的逆转置搬运。$C_R$ 投入的原转移与固定紧集相差因子 $1/r_R$。故对固定 $S$，$\alpha_{U_s}(C_R)$ 将物理能量 $A$ 降低至少 $c_\kappa e^{-S}>0$，当 $R$ 充分大时成立。另一光向分量至多 $C_\kappa e^S/r_R^2$。令 $V_\theta$ 为空间旋转，取任意固定整数 $N\ge5$，
$$
         C_i=\alpha_{V_{2\pi i/N}U_s}(C_R),\qquad i=0,\ldots,N-1 .
$$
均有相同降频量。固定 $N,S$ 后，
$$
         \|[C_i,C_j^*]\|\longrightarrow0\qquad(i\ne j).
                                                                    \tag{7}
$$
确实先看截断版本。原紧集上 $v,-u$ 都有正的统一下盖和有限上盖。推进后再以 $\ell_R e^{|s|}$ 缩放，$\widetilde C_i$ 的支撑趋于固定非零有限半径段的一条光射线，依 $s$ 符号在未来或过去。两份不同旋转对应不同射线。两段逐点的间隔平方严格为负，且与零有共同正距，故最终严格类空。由局域性得交换，再以截断误差得到 (7)。不要求 $N$ 与 $R$ 一起增长。

以 $P_M=\mathbf1_{A\le M}$，$\delta=c_\kappa e^{-S}$。有
$$
             \limsup_R \left\|P_M\sum_i C_i^* C_i P_M\right\|
                    \le C_\kappa(1+M/\delta)                        \tag{8}
$$
且右端不依赖 $N$。为说明，置 $T=\sum_i C_i^* C_i$，对 $P_M$ 内单位向量 $\xi$ 记 $H=\langle\xi,T\xi\rangle$。在 $H^2\le\|T\xi\|^2$ 中交换中间两项 $C_i C_j^*$，对 $i=j$ 用 $2\sup_i\|C_i\|^2$，对 $i\ne j$ 用 (7) 及固定有限和，交换子费用至多 $(C_\kappa+o_{N,S}(1))H$。余下
$\sum_{ij}\langle C_j C_i\xi,C_i C_j\xi\rangle$
的模至多 $\sum_{ij}\|C_j C_i\xi\|^2\le\|P_{M-\delta}TP_{M-\delta}\|H$。降至负能带即为零，所以得到 (8)。

先取空间圆对称的 $h$。按 t16w 极点稿 (3)–(4)，$Z_R$ 在范数中相差 $o(1)$ 于一枚只有 $-2,\ldots,2$ 角频率的向量 $Y_R$，范数一致有界。$P_M$ 与空间旋转交换。由五份角频率的离散 Parseval 及 Cauchy，
$$
      \|C_0 P_M Y_R\|^2\le \frac5N \sum_i\|C_i P_M Y_R\|^2 .
$$
固定 $M,S$ 先取列上极限再令 $N\to\infty$，由 (8) 得左边趋零。再用 $Z_R$ 的一致能量尾送 $M\to\infty$。对一般固定时空窗，$Z_R$ 的空间转动有一致连续模，故可在普通范数按任意精度以固定有限个角频率逼近，先用旋转群的 Fejér 平均，再把上式中的 $5$ 及 $N$ 的下限改为频数。误差只须在最终的 $C_0$ 左式恢复一次；不必在 $N$ 个测试上支付。由 (6) 送 $S\to\infty$ 即证 (1)。对一般 Schwartz 窗先以紧窗作一致图逼近，见全角稿 (4) 前。负楔的证明仅须把上条带换到对应一侧；两条光射线仍在同一时间方向。

**边界**　$r_R/\ell_R\to0$ 供截断后保持同一楔严格角余量，在能量检测时则保留整份未截断核。这里不假设任意给定有限 $N$ 份的误差在 $N$ 上一致，也未将单个转移频带的消去推为全部低频能量的总量消去。

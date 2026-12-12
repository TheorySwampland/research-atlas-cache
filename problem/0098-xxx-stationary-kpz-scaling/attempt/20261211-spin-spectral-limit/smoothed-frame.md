# 两次标量化与带有额外幂次的动量平均

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。本文改进 [频域衰减](decay.md) 的低频向量估计。重点是先把低频向量的时间差逼近为沿实 Möbius 参数平滑过的有限位移差，使第二次标量化所得的乘积仍有足够多的规范导数。

## 结果

取 $\theta=1/72000$，$k>1$，$R\ge2$。以 [涨落流](flow.md) 的双侧白噪声和物理群为准。对固定实 $\psi,\chi\in C_c^\infty(1,2)$ 记
\[
 f(r)=R^{-1}\psi(r/R^2)e^{-ikr},\qquad
 g(r)=R^{-1}\chi(r/R^2)e^{-ikr},\qquad
 X=W(f),\quad Y=W(g).
\]
任意整数 $n\ge1$ 均有
\[
 \boxed{\displaystyle
 |\mathbb E[X^\dagger\mathcal T_1 Y]|
 \le C_{n,\psi,\chi}\big(R^{-2-\theta}+(R/k)^n\big) .}
 \tag{1}
\]
与 [频域衰减](decay.md) 式 (6) 相比，提升发生在收窄动量测试**之前**。这个区别会在 [频带积分](band.md) 中用到。

## 低频向量的时间差

选充分多的固定实光滑正交归一函数 $\rho_j\in C_c^\infty(3,4)$。令
\[
 M_j=W(R^{-1}\rho_j(\cdot/R^2)),\qquad
 M=(M_1,\ldots,M_m),\qquad L=(MM^{\mathsf T})^{-1}M,\qquad
 \Delta=\mathcal T_1M-M .
\]
由 [频域衰减](decay.md) 式 (3) 后的论证，$\|\Delta\|_2\le C_m R^{-2}$，并且对任何预先指定的有限阶，$m$ 充分大时逆矩阵有足够的矩。

置 $h=R^{-2}$，$a=-h/2,b=h/2$，以 $g_v(w)=w/(1+vw)$ 记 Möbius 变换，此处与波包 $g$ 使用下标区分。对 $|v|\le1$ 取
\[
 a_v=g_v(a),\qquad s_v=\frac{1}{2h(1+va)^4},\qquad
 b_v=g_v(b),\qquad t_v=\frac{1}{2h(1+vb)^4},\qquad
 U_v=D_{a_v}(s_v) D_{b_v}(-t_v).
\]
取非负 $\zeta\in C_c^\infty(-1,1)$，$\int\zeta=1$，定义
\[
 \Delta_0=\int R\zeta(Rv)(U_v M-M)\,dv.
\]
均为实矩阵，积分可取概率 $L^q$ 中的 Bochner 积分，任意有限 $q$ 均可用，因为 $U_v$ 保测且强连续。主估计是
\[
 \boxed{\displaystyle
 \|\Delta_0-\Delta\|_2\le C_m R^{-2-\theta}.}
 \tag{2}
\]

### 宽度 $h$ 的谱估计

写 $p=p_0$，$\Omega$ 如 [时间极限](limit.md)，$E_v=s_v p_{a_v}-t_v p_{b_v}$。对于任一中心 $c\in\mathbb R$ 和 $|v|\le1$，
\[
 \int_{\{|p-c|\le h\}}
  |e^{iE_v}-e^{i(\Omega+2vp)}|^2\,d\mathfrak m
       \le C h^{1+\theta}(1+|c|)^2 .
 \tag{3}
\]
给出宽度估计，避免对被积的两项分别取点态条件极限。令
\[
 N_h=\frac1h\int_{-h}^{h}|\Omega_w-\Omega|dw .
\]
由 [Wold 分解](wold.md) 式 (26)–(29) 的同一证明，
\[
 \int_{\{|p-c|\le h\}}\min(1,N_h)^2d\mathfrak m\le C h^{1+\theta}.
 \tag{4}
\]
具体取该文 $\delta=h,l=1,R_{\rm win}=h^{-3\theta}$。窗口外的质量由该文式 (27) 至多 $C h^{1+\theta}$。窗口内直接对 $N_h$ 用该文式 (28)，截断 $M_{\rm cut}=h^{-30\theta}$，正标签 $\xi=h^{1/8}$。截断差先用积分 Cauchy–Schwarz，尾用 $\min(1,x)^2\le x$ 和该文式 (29) 前的尾界。除以 $h$ 后所得量至多
\[
 C\big(M_{\rm cut}^2 R_{\rm win}\xi^{4/300}
     +M_{\rm cut}^2 h\,\xi^{-6}\log(e+\xi/h)
     + R_{\rm win} M_{\rm cut}^{-1/3}\big)
 \le C h^{7\theta}.
\]
此处只用该文在整个窗口的估计，未将 $N_h$ 错由两个端点差反向控制。

由轨道积分，$p_{a_v}=p-2a_v\Omega+O(hN_h)$，$p_{b_v}$ 同理。又 $s_v-t_v=2v+O(h)$、$-2s_v a_v+2t_v b_v=1+O(h)$。所以
\[
 |E_v-\Omega-2vp|\le C[N_h+h(|p|+|\Omega|)] .
\]
在窗口中 $p^2$ 的积分为 $h/\pi$，且
$\int_{\{|p-c|\le h\}}\min(1,h^2\Omega^2)d\mathfrak m\le C h^{1+4/3}$，
由 [方差极限](variance.md) 的条件频率尾界直接积分得到。结合 (4) 即得 (3)，实际不需右侧的中心增长因子。

由 [双侧实现](wiener.md) 式 (12)–(13)，$M_j$ 在单分量谱空间中对应
$-ip R\widehat\rho_j(-R^2p)$。将 (3) 按长度 $2h$ 分格使用，对格上 $p^2 R^2|\widehat\rho_j(-R^2p)|^2$ 取上界，因 $R^2h=1$ 和快速衰减，求和得到
\[
 \|(U_v-T_{2v}\mathcal T_1)M_j\|_2^2
      \le C_j R^2 h^{3+\theta}= C_j R^{-4-2\theta}.
\]
空间平移 $T_{2v}$ 在 $M_j$ 上的误差至多 $C_j |v| R^{-2}$，$|v|\le R^{-1}$ 时更小。取平均即得 (2)。

## 保持规范正则性

这里仅将 [Galilei 关系](boost.md) 用于旋转不变量。对仅用正半线的向量函数 $H$，若在每个共同旋转下按三维向量协变，则有正向公式
\[
 B_u D_c(s) H =
 O_{g_u(c),\,s/(1+uc)^4}(u)\,
 D_{g_u(c)}\big(s/(1+uc)^4\big) B_u H,\qquad s\ge0 ,
 \tag{5}
\]
其中 $c\in\mathbb R,1+uc\ne0$，$B_u$ 在单侧按射影坐标拉回，且
\[
 O_{d,l}(u)=\operatorname{Ad} M_{d,l}(1/u),\qquad O_{d,l}(0)=I .
\]
布朗环使用同一个切口的 $W_d$。为证 (5)，先对有限列表上的协变柱函数用 [Galilei 关系](boost.md) 式 (3)。变换后所有方向都多同一个左乘 $G_{g_u I}(g_u(\infty))$，在向量函数中给出它的实旋转。列表版按同一有理矩阵的左核唯一性使用。合流后由该文式 (4)–(5) 及其布朗规范证明中的矩阵收敛，就得到 (5)。可先对连续逐点协变的函数证明，再用共同旋转的 Haar 平均和稠密性延伸。凡用矩阵 $H$，此式逐列解释。

取 $|v|\le1/R$、$|u|\le1/(4R)$。对任一由正侧量作成的协变列 $Z\in L^4$ 和上文的 $M_j$，$Z^{\mathsf T}U_vM_j$ 是双侧旋转不变量。$B_u$ 可以作用于它。由 (5) 得
\[
 \begin{split}
 B_u(Z^{\mathsf T}U_v M_j)
  = (B_u Z)^{\mathsf T}\,&
      D_{b_w}(-t_w)\!\left[
         O_{b_w,t_w}(u)^{\mathsf T}O_{a_w,s_w}(u)\right]
                 U_w B_u M_j,\qquad w=v+u .
 \end{split}
 \tag{6}
\]
确实先给原标量作用 $D_{b_v}(t_v)$，使两列都只用正侧，然后在左边用 [Galilei 关系](boost.md) 式 (1) 的第二行，右边两列用 (5)，最后用逆变换消去左边共同的位移。所用 $g_u g_v=g_{u+v}$ 同时给出两个位移时间的变换。这里没有对未指定单侧锚点的双侧向量直接用 (5)。

固定整数 $n\ge1$，取 $m$ 充分大。定义下列列的任一分量为标量测试 $H$，
\[
 L^{\mathsf T}X,\qquad M^{\mathsf T}Y,\qquad
 L^{\mathsf T}\Delta_0 L^{\mathsf T} X .
\]
在 [Galilei 关系](boost.md) 式 (7) 的 $K,P$ 记号下，
\[
 \boxed{\displaystyle
 \|H\|_2\le C_n,\qquad
 \|K^n H\|_2\le C_n R^n,\qquad
 \|(P-k)^nH\|_2\le C_n R^{-2n}.}
 \tag{7}
\]
前两列的估计是 [频域衰减](decay.md) 式 (4) 的论证，对 $P$ 也作至 $n$ 阶微分。第三列的空间平移微分中 $U_v$ 保测且与平移对易，提出 $e^{iks}$ 后每阶导数只作用在包络或逆矩阵上，同样得 $R^{-2n}$。所有矩阵逆的求导可先按该文正则化再用闭性，逆矩阵所需的有限各阶矩由增大 $m$ 保证。

说明第三列的规范导数。对含 $U_v M$ 的项用 (6)，另一个因子 $L^{\mathsf T}X$ 只用正半线。积分中换元 $w=v+u$，平滑权成为 $R\zeta(R(w-u))$，其 $l$ 阶导数的 $L^1(dw)$ 范数为 $O_l(R^l)$。保持 $w$ 固定后，(6) 右端所有位移变换都不再含 $u$。各 $O_{d,l}(u)$ 有 $|d|\le C h$、$l\le C R^2$，其关于 $u$ 的第 $j$ 阶导数在 $|u|\le1/(4R)$ 的任意固定概率 $L^q$ 范数为 $O_{j,q}(R^j)$。这是因为矩阵方程的参数是 $u/(1-du)$，将 $l$ 缩到单位时间后，在稍大的复 $u$ 圆盘 $|u|\le1/(2R)$ 上系数一致有界。与 [频域衰减](decay.md) 式 (5) 同样使用 Cauchy 估计。其余 $B_u L,B_u M,B_u X$ 按该文处理。乘积法则和 Hölder 得总阶数 $n$ 时 $L^2$ 范数至多 $C_n R^n$。这些估计也保证对 $w$ 积分求导，因而 (7) 成立。上述换元避免对单个实快度上的布朗坐标作快度微分。

## 消去低频场

按 [Galilei 关系](boost.md) 式 (7)–(8) 的谱投影及 (7)，任意两个所列标量测试满足
\[
 |\langle H,\mathcal T_1 H'\rangle|\le C_n(R/k)^n .
 \tag{8}
\]
对任意三维复列 $Z$，只要以下矩存在，就由 $LM^{\mathsf T}=I$ 得到
\[
 \mathbb E[Z^\dagger\mathcal T_1Y]
  =\sum_j\left\langle (L^{\mathsf T}Z)_j,\,
                 \mathcal T_1(M^{\mathsf T}Y)_j\right\rangle
       -\mathbb E[(\Delta L^{\mathsf T}Z)^\dagger\mathcal T_1Y].
 \tag{9}
\]
先取 $Z=X$。在末项中用 $\Delta_0$ 代替 $\Delta$，由 (2)、Cauchy–Schwarz 及其余三因子的高阶矩，代价至多 $C_n R^{-2-\theta}$。对这一项再取 $Z=\Delta_0 L^{\mathsf T}X$ 用 (9)。两次出现的和均由 (8) 控制，剩下的含两个差的项由
\[
 C_n\|\Delta\|_{3}\|\Delta_0\|_{3}\le C_n' R^{-12/5}
\]
控制。确实两者在 $L^2$ 中均为 $O(R^{-2})$，在 $L^{12}$ 中均由保测性一致有界，插值到 $L^3$ 时给 $L^2$ 的权重为 $3/5$。对 $L,X,\mathcal T_1Y$ 用足够高阶的 Hölder 即可。合并得 (1)。这个步骤不要求任何两个时刻的场相互独立。

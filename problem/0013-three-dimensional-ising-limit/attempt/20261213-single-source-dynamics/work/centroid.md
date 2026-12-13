# 零双迹时单迹波在质心的逐轨道发散

## 结论

沿用[转动稿](trace.md)、[中心窗稿](center.md)的记号及候选输入。考虑实际磁切线 $X$ 的整条伸缩轨道，假定
$$
        G_X\equiv0,\qquad
        \inf_s b(\sigma_s X)\ge b_*>0.                              \tag{Z+}
$$
这里 $b$ 是单位距的迹二点。零谱非固定回归反例提供这种轨道，见记录 zero-spectrum-centroid-annulus-obstruction 的[质心环带稿][ring]及[回归二分][alt]。不假定已经排除了非零双迹谱。以下结果本身不需要不变概率。

以 $R$ 为长度单位得到的切线记为 $X[R]$，位置 $x$ 与真长度 $\Lambda$ 都除以 $R$。取充分大的固定 $j$，各切线 $Y$ 上取
$$
 w(Y)=J_\ell[M^2(1+M^2)^{-j-1}],\qquad
 a(Y)=\tfrac12\int M^2(1+M^2)^{-j-1}d\rho_{\ell,Y}(M),\qquad
 v(Y)=w(Y)/a(Y).
$$
由 $b_*$、$\rho_\ell([0,m])\le C m$ 及[转动稿第 5 节](trace.md)所用的正紧质量段截断，$a$ 一致上下有界且有正下界。存在固定 $0<\tau<1$，使
$$
 A_n(Y)=2^n\,\mathbb E_{v(Y)} P\{\tau 2^{-n}\le |x|\le2^{-n}\},
                 \qquad n\ge1,
$$
满足
$$
 \boxed{\begin{gathered}
     A_n(X[2^n])\longrightarrow+\infty,\\
     \sum_{k}\frac1{A_{n_k}(X[2^{n_k}])}\le C_q
        \quad(n_1\ge N,\ n_{k+1}\ge qn_k,\ q>1),\\
     \sum_{n\ge N}\frac1{n A_n(X[2^n])}\le C .
 \end{gathered}}                                                   \tag{1}
$$
常数一致于具有上述共同下界的轨道。第一条的收敛速度未断言一致。取整个中心窗 $|x|\le2^{-n}$ 或把 $v$ 改回 $w$ 均可。

若 $\pi$ 是 (Z+) 上伸缩不变概率，则
$$
 \boxed{\quad
  \int A_n^{-1}\,d\pi\to0,\qquad
  \sum_k\int A_{n_k}^{-1}\,d\pi\le C_q,\qquad
  \sum_{n\ge N}\frac1n\int A_n^{-1}\,d\pi\le C .
       \quad}                                                      \tag{2}
$$
特别 $A_n\to\infty$ 依概率成立，而且在任一预定几何增长子列上几乎处处成立。此处是先取单条切线的倒数再平均。对 $\int A_n\,d\pi$ 的倒数也成立。这样排除反例只需给**一枚通常的有理迹波**证明中心概率为 $O(d)$，甚至在 $d=2^{-2^k}$ 上有 $O(d\log\log(1/d))$ 也够。这种上界只要在各 $k$ 对应的正测度集合上成立，且这些集合的测度有共同正下界。没有短长度权，没有减去未知的 $\zeta$。与[原环带稿][ring]比较，换取这个简化的代价是从每个整数环带的倒数和改为几何子列的倒数和。

## 有理波的两个接口

记 $c_X$ 在有界长度段上的局部代表为 $\zeta_X$。用[全偶首项][even] (1)、[对偶二次矩][dual] (1)–(2)、[正长度迹][zero] (1) 及[环带稿][ring] (1) 的证明，保留各自前提。以下 $L_l=\mathbf1_{\Lambda\le l}$。有
$$
 \begin{aligned}
  &\|L_l\zeta_X\|\le C\sqrt l,\qquad
       \|L_l(v(X)-\zeta_X)\|\le C l^{1/2+\eta}\quad (0<l\le1),\\
  &\|(1-L_l)v(X)\|\le C e^{-c l}\quad(l\ge1),\\
  &\langle\zeta_X,P(g)v(X)\rangle=0
                       \quad(g\ \text{有界 Borel}).
 \end{aligned}                                                     \tag{3}
$$
第一项适用所有 $l>0$。首行的短长度误差按环带稿质量分带，$M\asymp m\le1/l$ 的费用为 $C(lm)^{1/2+\eta}$ 乘该片向量范数，较高带用 $C(1+\sqrt{lm})$ 乘该范数。有理波在高端的范数为 $O_j(m^{1/2-2j})$，故可和，首项系数恰为一。次行见[转动稿 (3) 后的参数导数估计](trace.md)。

说明末行。环带稿已对 $J_\ell[M^2\chi(M)]$ 的偶 Schwartz 窗给出与 $1-P(e^{iqx})$ 配对为零，且 $c$ 作用于该波得零。为传到有理窗，在余弦时间把 $(1+M^2)^{-j-1}$ 分成单位宽光滑偶分片。第 $k$ 片的变换前函数及至四阶导数的 $L^1$ 范数为 $O_j(e^{-c k})$，由双边指数密度的卷积或其 Fourier 积分直接得到。原点所在片只需四阶正则性，用偶磨光近似，支集只扩大一个单位。乘 $M^2$ 后各片真长度支在 $\Lambda\le k+3$，范数至多 $C_j e^{-c k}$，磨光亦在此范数收敛。因 $\|L_{k+3}\zeta\|\lesssim\sqrt{k+3}$，配对可逐片还原。所得有限复测度的 Fourier 变换为零，得末行。整个论证仅对 $P$ 抽样一次。

## 固定物理环带的正下盖

固定 $0<r<1/2$。由[对偶二次矩][dual] (2) 之后的定标，取 $\chi$ 为偶 Schwartz 函数、$\chi(0)=1$、余弦原像支在 $[-r,r]$，则 $J_c\chi$ 支在 $\Lambda\le r$，且
$$
    1=c_X(J_c\chi),\qquad \|J_c\chi\|\le C_r .
$$
这里用的是应力方向 $J_c1$ 的余弦传播及共同质量上盖。于是 $\|L_r\zeta_X\|\ge c_r>0$。在 $\Lambda\le r$ 上 $P(|x|\le1)\ge1-r^2$。

还要排除所有质量都逼近质心。将 $v(X[R])$ 按内部空间的单位同构拉回 $X$，乘 $\sqrt R$ 得 $v_R$。此因子来自局部代表范数平方的单位换算，见[环带稿][ring] (3) 前。由 (3)，对 $0<l\le R$ 有
$$
        \|L_l(v_R-\zeta_X)\|\le C\sqrt l(l/R)^\eta .
$$
取 $\beta=1/5+\theta>0$ 为[转动稿](trace.md) (7) 的指数，故
$$
     \|P(|x|<\tau)^{1/2}L_r\zeta_X\|
        \le C\sqrt r(r/R)^\eta+C\sqrt R(\tau/R)^{\beta/2}.
$$
先取 $R$ 固定充分大，再取 $\tau$ 充分小，得一致正下盖
$$
       H=P\{\tau\le |x|\le1\},\quad
       Z_X(t)=\|H^{1/2}L_{2^t}\zeta_X\|^2,\qquad
       Z_X(0)\ge c_0>0 .                                          \tag{4}
$$
若只测整个中心窗，此段无需 (7)。若只求结论逐轨道且不要求常数一致，也可用[中心窗稿](center.md)的无原子性取依赖 $X$ 的 $\tau$。

## 一次正交给出两个下界

以下所有 $n$ 始终在同一 $X$ 上、以同一个 $H$ 配对。令 $R=2^n$，$A=A_n(X[R])=\|H^{1/2}v_R\|^2$。取
$$
       0<\alpha<\frac{2\eta}{1+2\eta},\qquad
       u=Z_X(\alpha n),\qquad z=Z_X(2n).
$$
由 (3)，
$$
 \|H^{1/2}L_{R^\alpha}(v_R-\zeta_X)\|
        \le C R^{\alpha/2-(1-\alpha)\eta}=o(1).
$$
所以 $A\ge u/4$，且在 $\Lambda\le R^\alpha$ 上
$\Re\langle\zeta_X,H v_R\rangle$ 的贡献至少为 $3u/4$，其中用到 $u\ge c_0$。在 $\Lambda>R^2$ 上按二幂分带，该配对的绝对值至多
$$
    C\sum_{k\ge0}\sqrt{2^{k+1}R^2}\sqrt R\, e^{-c2^k R}=o(1).
$$
全配对严格为零。因此 $R^\alpha<\Lambda\le R^2$ 必须给出绝对值至少 $u/2$ 的负实部。Cauchy 给 $A(z-u)\ge u^2/4$。两个下界合在一起，
$$
 \boxed{\qquad
  \frac1{A_n(X[2^n])}
    \le 4\min\left(\frac1u,\frac{z-u}{u^2}\right)
    \le8\left(\frac1{Z_X(\alpha n)}-\frac1{Z_X(2n)}\right).
       \qquad}                                                     \tag{5}
$$
单独使用第二个下界会在 $z/u$ 突然变大时失去控制。

$1/Z_X$ 在非负半轴单调有界，有极限，故 (5) 右侧趋零。若 $n_{k+1}\ge qn_k$，取整数 $m$ 使 $q^m>2/\alpha$，每隔 $m$ 项即能望远镜求和。最后把 $n$ 按 $2^k\le n<2^{k+1}$ 分段，每段取倒数最大的指标，奇偶 $k$ 分开便得到末式。这证明 (1)。以 $\pi$ 积分，用一致支配和伸缩不变性得 (2)。几何子列的逐点结论由非负项可和直接得到。这里没有将一般切线的固定坐标收敛与沿轨道移动坐标的收敛互换。

## 逐环重新选择迹波

(5) 右侧与 $v$ 无关。更强地，在 $Y=X[2^n]$ 上可每次独立选取满足归一与正交的迹波 $v^{(n)}$，将 (3) 中短长度误差和长长度尾的常数都放宽到 $C2^{\gamma n}$，其中 $0<\gamma<\eta$ 固定。把 $\alpha$ 改取
$$
       0<\alpha<\frac{2(\eta-\gamma)}{1+2\eta}
$$
即可。甚至允许长度尾改为真支撑 $\Lambda\le2^n$。故 (5) 对这些波的 $A_n$ 的下确界成立。取平均时可限于可数族或可测选择。

例如可取 $v^{(n)}=J_\ell[M^2\chi_n(M)]$，归一系数为一，偶 Schwartz 窗的余弦原像支在 $[-2^n,2^n]$，并要求
$$
   \sum_{m\in 2^{\mathbb Z}}m^{1/2+\eta}
        \|\mathbf1_{m\le M<2m}v^{(n)}\|\le C2^{\gamma n}.
$$
这正好支付上面短长度分带的两段费用，零阶项因 $M^2$ 消失，正交直接用环带稿。也可取固定有限组有理波，要求线性组合系数的绝对值和至多 $C2^{\gamma n}$。因此若有一种消去奇性的方法能保持线性归一，允许一定指数病态也够。

## 对逃逸的约束和未决处

令 $F=P(1-e^{-x^2})$。在上面固定 $v$ 的结论中，给定任意固定 $\epsilon>0$，把 $A_n$ 限于 $F<\epsilon$ 仍有逐轨道发散，因为[中心窗稿](center.md) (1) 给删去部分上盖 $C\epsilon^{-2}$。特别在 $A_n$ 所定义的归一加权概率下，$F\to0$ 依概率成立。若在此概率下还有 $\Lambda\ge l>0$，则对每个固定 $K\ge1$，除相对原总量为 $o(1)$ 的部分外，
$$
                P(x^2\mathbf1_{|x|>K})\ge l^2/2 .
$$
确实 $P(x^2\mathbf1_{|x|\le K})\le C K^2 F$。这里 $P$ 的一次抽样已在质心小环内，判断二阶矩用的是同一谱点上的整份概率。

还有一个带速度的积分结论。对 $\overline\nu(B)=\int\mathbb E_{v(Y)}P(B)d\pi(Y)$，
$$
   \int_{0<|x|<e^{-e}}
       \frac{d\overline\nu(x)}
            {|x|\log(1/|x|)\,(\log\log(1/|x|))^2}
       =+\infty .                                                  \tag{6}
$$
因为若有限，由固定环带的有限重叠便有 $\sum_n \int A_n d\pi/[n(\log n)^2]<\infty$，与 (2) 配合 Cauchy 将迫使 $\sum_n1/(n\log n)<\infty$。而 $F^2$ 加权的同一积分由中心窗稿有限。

(5) 消掉了检验量里未知的局部代表，却未排除同一代表在不断扩大长度段上提供相消。转动稿 (7) 对这里的单波仍只给小于一次的幂。尤其 (6) 的发散与任何固定的次一次幂上盖都相容。尚未证明 (Z+) 不可能，也未证明 C。

[ring]: ../../20261211-ising-c4-02-entropy/beam/annulus.md
[alt]: ../../20261211-ising-c4-02-entropy/beam/alternative.md
[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md


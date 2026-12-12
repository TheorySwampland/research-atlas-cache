# 分离列迫使第二枚内窗根也贴近

ising-05 · Lacia。候选条件证明。上游是 09 [两点命中 (1)–(5)][hit]和[分离列 (1)–(6)][column]、01 [双窗表示 (1)–(2)][marker]和[扣项 (5)][subtract]。模型为三维最近邻、单位耦合、精确临界、零场无限体积自由原格。末段给实际切线的读法。这里数 $M(zv)$ **本身**的第二正根，未用 $H$ 的根替代。

## 换掉用于扣项的端点

取[外窗 (1)](aperture.md)全部假设和相应的 $N,R,T=J(v),l,n,\mu,M_0,b,P$。只沿 $u=xv$，$0\le x\le1$。仍用 $t=J(u)$ 作时间，$h_i=D_iJ(u)$、$a_i=q_i/\sqrt{h_i}$ 不变。在 $u$ 读
$$
 \begin{aligned}
 K^v_{ik}&=\Gamma_{ik}
      -\frac{(D_v\Gamma_{ik})^2}{4\Gamma_{vi}\Gamma_{vk}},\\
 K^v_f&=\Gamma_{ff}
      -\frac{(D_v\Gamma_{ff})^2}{4\Gamma_{vf}^2},
        \qquad A=\frac{M_0 bP^{3/2}}{T\log^3 N}.
 \end{aligned}
$$
可以选出一处 $0<x\le1$ 及一枚非负 $f=\mu\mathbf1_I$，$I\subset E(t)$，$m=|f|>0$，使
$$
 \boxed{\begin{gathered}
  K^v_f\ge c m A,\qquad G_{ff}\lesssim m,\qquad
       c\sqrt{m A}\le q_f(xv)\le C b\sqrt P\,m,\qquad J(xv)g_R\gtrsim1,\\
       A\gtrsim N^{\eta_1},\qquad
          m g_R^2\le M_0 g_R^2\lesssim (R/l)^{1-2\alpha}=o(1).
 \end{gathered}}                                                     \tag{1}
$$
可保留原来的远端核 $K^\infty_{ik}$ 与 $K^v_{ik}$ 的逐项较小者作为下盖的来源，因而[近层 (1)–(4)](collar.md)等可取同一张外窗。

确实，先在有限图用远站 $y$，另一端 $w=v$。按 [09 命中 (3)][hit]，即使交换 $y,w$，根律不变，因子
$$
               B_{ik}=\frac{\Gamma_{yi}\Gamma_{vk}
                               +\Gamma_{yk}\Gamma_{vi}}{\Gamma_{yv}}
$$
也不变。只交换用来选择那两个平移常数的端点，所以联合命中概率至多 $B_{ik}\min(K^y_{ik},K^v_{ik})$，对角两核均为一。继续按原远标作时间，将上式代入同稿 (5) 之前的二次矩，先耗尽再送远。遂[外窗 (4)](aperture.md)对较小核照用，所需非负与 $G_{ik}+q_i q_k$ 上盖俱在。按同稿的二幂档和时间 Cauchy 选择 $x,I$，使
$$
            \sum_{i,k}f_i f_k\min(K^\infty_{ik},K^v_{ik})\ge c m A .
$$
用 [01 扣项 (5)][subtract] 两次，得 (1) 和原远标同窗下盖。这里没有交换定义 $h_i$ 的端点，也没有沿 $v$ 的时间单位作额外求导。

## 单个内模的精确扣除

以下对任意固定非负非零 $v,f$、$F(v)<1$ 和 $0\le y\le x\le1$ 使用。$y$ 现为较早剂量。写 $\lambda_1\ge\lambda_2$ 为 $M(zv)$ 的前两枚正根倒数，按重数计，不足补零。置
$$
     \delta_i=1-x\lambda_i,\qquad V=G_{ff},\qquad
     B_y=q_f(yv)/y,\quad B_0=G_{vf}.
$$
有
$$
 \boxed{\quad
   \sqrt{K^v_f(xv)}
       \le \sqrt V+(1+\sqrt2)x B_y
                       \left(1+\frac{x-y}{\delta_2}\right).
 \quad}                                                             \tag{2}
$$
只需 [01 双窗矩阵][marker] 的无标记部分。用 $D,E$ 为 $v,f$ 的对角块，$Q$ 为交叉块。$D$ 的正谱就是内窗的正倒根。对角项及混合项的 Schur 公式见 [01 内谱 (2)][inside]。具体令
$$
       X=x Q^*(1-xD)^{-1}Q,\qquad
       C=E+X,\qquad Z=Q^*(1-xD)^{-2}Q .
$$
则 $\|E\|_{\rm HS}^2=V$，$q_f(xv)=\operatorname{tr}X$，$\Gamma_{ff}=\operatorname{tr} C^2$，$X'=C'=Z$，$\Gamma_{vf}=\operatorname{tr}Z$。导数均在首根前，预解的微分在算子范数成立，夹 Hilbert–Schmidt 块后得迹范数微分。故以 $S=Z/\operatorname{tr} Z$ 计，
$$
        K^v_f=\|C\|_{\rm HS}^2-\langle C,S\rangle_{\rm HS}^2 .
$$
$S\ge0$，$\operatorname{tr} S=1$，右侧的平方根作为 $C$ 的函数是受 Hilbert–Schmidt 范数上盖的半范数。

取 $D$ 的一枚首向量，记正交投影为 $\Pi$。令 $X_1,Z_1$ 只留这一项，$X_*,Z_*$ 留其余含零谱及负谱的全部项。记 $d=\operatorname{tr}Q^*\Pi Q$。则
$$
       \|X_1\|_{\rm HS}=x d/\delta_1,\qquad
       \operatorname{tr} Z_1=d/\delta_1^2,\qquad
       e=\operatorname{tr} Z_*/\operatorname{tr} Z .
$$
$d>0$ 时两枚首项共用同一秩一方向，该方向在 $S$ 中的权至少 $1-e$。因而
$$
 \begin{aligned}
    \sqrt{K^v_f}&\le\sqrt V+\operatorname{tr} X_*
                                  +\sqrt{2e}\,x d/\delta_1,\\
     e\,d^2/\delta_1^2&\le d\operatorname{tr} Z_* .
 \end{aligned}                                                       \tag{3}
$$
$d=0$ 时首项直接略去。关键为小耦合 $d$ 不被当作分母损失。置 $D_*=1+(x-y)/\delta_2$。在余谱 $z\le\lambda_2$ 上，
$$
            \frac{1-yz}{1-xz}=1+\frac{(x-y)z}{1-xz}\le D_* .
$$
故 $\operatorname{tr}X_*\le xD_* B_y$，$\operatorname{tr}Z_*\le D_*B_y/\delta_2$，且
$d\le(1-y\lambda_1)B_y\le\delta_2 D_*B_y$。代入 (3) 即证 (2)。若无正根可直接用 $D\le0$。对原格可先在大连通有限自由图用 (2)，再按固定试验的整函数与导数收敛传递，根按重数由 Hurwitz 读取。

## 第二根的相对位置

在 (1) 的同一试验上，若 $0\le y\le x$ 且 $B_y=o(\sqrt{m A})$，则
$$
 \boxed{\quad
    1-\lambda_2\le1-x\lambda_2
                 \lesssim (x-y) B_y/\sqrt{m A}.
 \quad}                                                             \tag{4}
$$
直接将 (1) 代入 (2)，吸收 $\sqrt V$ 和不带 $\delta_2^{-1}$ 的项。特别地
$$
 \boxed{\begin{aligned}
   1-x\lambda_2 &\lesssim g_R^2 |v|\sqrt{m/A},\\
   1-x\lambda_2 &\lesssim (x-y)g_R\sqrt{m/A}
                 &&\text{若 }J(yv)=c_*/g_R .
 \end{aligned}}                                                      \tag{5}
$$
首行取 $y=0$，用分离及 $g_R |v|\lesssim1$。第二行是 01 提醒的退步宽度。取模型 $c_*>0$ 充分小，由 (1) 和严格单调性有唯一 $y<x$。按[清洁点 (1)](point.md)，$B_y\le C m g_R^2 J(yv)/y$。若 $y\ge1/2$，直接有 $J(yv)/y\lesssim1/g_R$。若 $y<1/2$，由 [01 正谱 (1)][pencil] 有 $J(yv)/y\le |v|/(1-y^2 F(v)^2)\le 4|v|/3$，仍得同一上盖。因而不要求 $\left|v\right|g_R$ 有正下盖。两行右边均含 $g_R\sqrt{m/A}=o(1)$，第二行更相对 $x-y$ 有这一小量。

## 余谱还须有外向权

设 $q=q_f(xv)$，$q_*= \operatorname{tr}X_*$。由 (3) 另有
$$
 \boxed{\qquad
     q_*\gtrsim mA/q,\qquad
       \operatorname{tr}Z_*\gtrsim m A/G_{vf}.
 \qquad}                                                            \tag{6}
$$
事实上 $x^2 d\operatorname{tr}Z_*\le (xd/\delta_1)\operatorname{tr}X_*$，且 $q_*^2\le x^2 G_{vf}\operatorname{tr}Z_*$，分别用余谱分母不小于 $\delta_1$ 及 Cauchy。故 (3) 中扣掉 $\sqrt V$ 后的平方同时至多为 $C q q_*$ 与 $C G_{vf}\operatorname{tr}Z_*$。以 $\theta>0$ 充分小固定，第二份下盖至少有一半来自
$$
                 1-xz\le \theta^{-1}G_{vf}/\sqrt{m A},\qquad
                 z\in\sigma(D|_{\Pi^\perp}).
$$
确实余下部分的 $\operatorname{tr} Z_*$ 至多 $\theta^2 m A/G_{vf}$。这个窄层内只有其余的正倒根。简单谱时各个 $z$ 在 $\operatorname{tr} Z$ 中的权为 $D_f(z^2)/(2(1-xz)^2)$，用 [01 速度 (1)][flux] 及成对的有号展开即可。也可在固定行上直接对 $q_f(xv)$ 的首极减去主部，再使用 (3) 的两个标量后果。因而 (6) 的首项扣除在取限后不依赖矩阵实现。

实际切线上用[外窗的传递](surplus.md#实际切线上的量词)，在该处列出的几何余量与严格首根前提下，先固定 $N$。$K^v_f$ 与 $K^\infty_f$ 均只是同一对窗的有限阶导数商，前者格上按与 $G_{ff}$ 相同的单位传递，分母 $\Gamma_{vf}\ge G_{vf}>0$。故可保留两份同窗下盖。固定试验的简单性由 [01 水平稿][level] 的远端严格性给出。$x,y$ 各自可传递，或在极限上重选 $y$。上面未由第二根逼近推出更高排名的聚集，也没有对移动窗给出第二根的反向间隙。

[hit]: ../../20261211-ising-c4-09/projection/hit.md
[column]: ../../20261211-ising-c4-09/projection/column.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[subtract]: ../../20261211-c4-01-dilation-order/rank/subtract.md
[inside]: ../../20261211-c4-01-dilation-order/rank/inside.md
[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
[flux]: ../../20261211-c4-01-dilation-order/rank/flux.md
[level]: ../../20261211-c4-01-dilation-order/rank/level.md

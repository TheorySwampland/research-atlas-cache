# 共用三端的任意多三脚星的逆二点符号

ising-c4-06 内部 selection，Lacia，2026-12-12 UTC。有限图证明候选。以下推导只用有限和、双曲函数和线性代数，不依赖实际磁切线的任何候选性质。

## 结论

设有限零场 Ising 图的自旋为 $s_a,s_b,s_c$ 及 $y_1,\ldots,y_n$。允许三端 $a,b,c$ 之间有任意非负有限耦合，允许每个 $y_i$ 与三端分别有任意非负有限耦合，$y_i$ 之间无直接键。记全体自旋组成的列向量为 $\sigma$，概率与 $\exp(\sum_{u<v}J_{uv}\sigma_u\sigma_v)$ 成比例。则 $G=E[\sigma\sigma^\top]$ 可逆，对任意不同的 $u,v$ 有

$$
                \boxed{\qquad -(G^{-1})_{uv}\ge J_{uv}.\qquad}       \tag{1}
$$

若 $n\ge3$ 且 $K_{3,n}$ 的每条跨部键均严格正，则逆矩阵所有非对角元严格负。全支撑保证所用协方差正定。下述证明先处理符号，再补直接键的定量下界。

[逐站平衡稿](../filter/balance.md)末段已处理两枚 $y_i$ 之间的符号。这里处理任意多星时还涉及端点的全部位置。特别是两端之间，消去一枚三次单项式后出现有号的二重和，不能把各星贡献的绝对值相加。

## 单星与端点边际

先设三端之间没有直接键，且每条跨部键严格正。三端间的直接键 $J>0$ 可用一枚额外星细分，向这两个端点各接强度 $d$，其中 $\tanh^2 d=\tanh J$，第三腿为零。消去额外自旋后边际精确恢复原键。零腿或其它缺键可从正强度取极限。逆二点的非对角非正在取可见站子集时保留，因为每消去一枚站，所保留逆矩阵的非对角元要减去两个非正元之积除以正对角元。因此证明这类正星的符号已足够。

写 $\pi=s_as_bs_c$。下式及全文中，$a,b,c$ 在下标位置可作循环置换。令 $u_{ia}=J_{y_i a}$，展开

$$
 \begin{aligned}
 \cosh\left(\sum_{a}u_{ia}s_a\right)
     &=B_i\exp\left(\tfrac12\sum_a t_{ia}s_b s_c\right),\\
 E[y_i\mid s]&=\tanh\left(\sum_a u_{ia}s_a\right)
                      =\sum_a p_{ia}s_a-v_i\pi .
 \end{aligned}                                                        \tag{2}
$$

这里 $\sum_a$ 取三个端点。第一式是对数的偶 Walsh 展开。对 $s_a$ 取正负半差，第二式分别在 $s_bs_c=\pm1$ 上给出

$$
 p_{ia}\mp v_i=
 \frac{\sinh(2u_{ia})}{\cosh(2u_{ia})+\cosh(2u_{ib}\pm 2u_{ic})} .
$$

由第一式，分母在加号、减号下的比为 $e^{2t_{ia}}$，因其为固定 $s_b,s_c$ 后两份双曲余弦乘积的两倍。故 $t_{ia},v_i>0$，且

$$
     p_{ia}/v_i=\coth t_{ia},\qquad
     2 v_i^2 B_i^2=\prod_a\sinh t_{ia}.                              \tag{3}
$$

为验第二式，在 $1-\tanh^2=\cosh^{-2}$ 两边比较 $s_bs_c$ 系数。左侧是 $2v_i^2(\coth t_{ia}-\coth t_{ib}\coth t_{ic})$，右侧是 $B_i^{-2}\prod_a\sinh t_{ia}$ 乘相同括号。三处括号不可能同时为零，因为三个双曲余切均严格大于一。

令 $C_a=\frac12\sum_i t_{ia}$。定义三变量函数

$$
 P(C)=\prod_a\cosh C_a,\quad Q(C)=\prod_a\sinh C_a,\quad
 F=P+Q,\qquad h=P-Q,\qquad h_a=\partial_{C_a}h .
$$

无自变量时在 $C$ 处取值。端点边际权为 $\exp(\sum_a C_as_bs_c)$，整体翻号后四种图样的总权为 $4F$。取 $z=(s_a,s_b,s_c,\pi)^\top$，直接求逆给出

$$
   (Ezz^\top)^{-1}=F H,\qquad H_{jj}=h,\qquad H_{a\pi}=H_{bc}=-h_a .   \tag{4}
$$

确实四种图样的 $z^\top$ 行互相正交，平方长为四。将各图样概率换为倒数、用同一矩阵共轭再除以十六即得 (4)。

## 一枚潜在三次坐标

令 $t_i=(t_{ia},t_{ib},t_{ic})$，$r_{ia}=\coth t_{ia}$，$l_i=(r_{ia},r_{ib},r_{ic},-1)^\top$。给定三端后 $y_i$ 独立。其回归余项 $y_i-v_i l_i^\top z$ 与 $z$ 正交，余项互相正交，各自方差为

$$
 R_i=B_i^{-2} F(C-t_i)/F(C)>0 .
$$

因而增广向量 $(z,y)$ 的逆二点在 $zz$ 块上为 $F T$，在 $z,y_i$ 处为 $-v_i l_i/R_i$，在 $yy$ 块上为 $\operatorname{diag}(R_i^{-1})$，其中由 (3)

$$
       T=H+\sum_i w_i l_i l_i^\top,\qquad
       w_i=\frac{v_i^2}{F R_i}=\frac{\prod_a\sinh t_{ia}}{2F(C-t_i)} .
                                                                    \tag{5}
$$

现在从逆矩阵取 $\pi$ 的 Schur 补。写 $D=G^{-1}$，令

$$
 L_a=\sinh(2C_a),\qquad U_{ia}=r_{ia}-h_a/h
          =\frac{h(C-t_{ia}e_a)}{h\sinh t_{ia}}>0,\qquad W=h+\sum_i w_i .
$$

由 (4)–(5) 直接得到

$$
 \begin{aligned}
 D_{y_i y_j}&=-\frac{v_iv_j}{F W R_iR_j} \qquad(i\ne j),\\
 -D_{b y_k}&=\frac{v_k}{R_k}
           \left(U_{kb}-\frac{\sum_i w_i U_{ib}}{W}\right),\\
 D_{bc}/F&=-\frac{L_a}{2h}+\sum_i w_i U_{ib}U_{ic}
                    -\frac{(\sum_i w_i U_{ib})(\sum_i w_i U_{ic})}{W}.
 \end{aligned}                                                        \tag{6}
$$

末式使用 $h h_a+h_b h_c=\frac12 L_a$，展开 $P-Q$ 即可核对。

## 三列坐标

对任一端点定义

$$
 x_{ia}=\frac{\sinh t_{ia}}{\sinh(2C_a-t_{ia})+\sinh t_{ia}},
 \qquad X_{ia}=1-2x_{ia}=\frac{\tanh(C_a-t_{ia})}{\tanh C_a}.
$$

则 $0<x_{ia}\le1$，且各列分别满足

$$
                     \sum_i x_{ia}\le1 .                            \tag{7}
$$

事实上固定 $A>0$，函数 $x(t)=(1-\tanh(A-t)/\tanh A)/2$ 在 $[0,2A]$ 上递增，导数关于中点对称并向中点递增。在给定长度的子区间中，导数积分在靠边时最小。因 $x(0)=0$，得 $x(t)+x(s)\le x(t+s)$，只需 $s,t\ge0$ 且 $s+t\le2A$。取 $A=C_a$ 后即得 (7)。

令 $\rho=Q/P\in(0,1)$，$d_i=1+\rho X_{ia}X_{ib}X_{ic}>0$。由 $\sinh t_{ia}=2\sinh C_a\cosh(C_a-t_{ia})x_{ia}$ 得

$$
       w_i=4Q\frac{x_{ia}x_{ib}x_{ic}}{d_i},\qquad
       U_{ia}=\frac{1-\rho X_{ia}}{(1-\rho)L_a x_{ia}}.              \tag{8}
$$

## 一端与一星

由 (6)，只需证明 $\sum_i w_i(U_{ib}-U_{kb})/(h U_{kb})<1$。各项按 (8) 为

$$
       \frac{4\rho x_{ia}x_{ic}(x_{kb}-x_{ib})}
                 {d_i(1-\rho X_{kb})}
       < \frac{x_{ia}x_{ic}}{x_{ia}x_{ic}+(1-x_{ia})(1-x_{ic})}.
                                                                    \tag{9}
$$

第一步用 $x_{kb}-x_{ib}\le x_{kb}(1-x_{ib})$ 和 $x_{kb}/(1-\rho X_{kb})\le1/(1+\rho)$。其余正是

$$
 (1+\rho)d_i-\rho(1+X_{ib})(1+X_{ia}X_{ic})
            =(1-\rho X_{ib})(1-\rho X_{ia}X_{ic})>0 .
$$

由 (7)，右端分母至少为 $\sum_j x_{ja}x_{jc}$，因 $(1-x_{ia})(1-x_{ic})\ge\sum_{j\ne i}x_{ja}x_{jc}$。求和证得所需严格不等式。

## 两端的有号和

为简写，置 $x_i=x_{ia},\ Y_i=X_{ib},\ Z_i=X_{ic}$。代 (8) 入 (6)，需证下式非负。

$$
 \begin{aligned}
 \mathcal E
   &:=-\frac{2W D_{bc}}{L_a F}\\
   &= 1-\sum_i\frac{x_i(1-\rho Y_i Z_i)}{d_i}
      -\rho\sum_{i<j}\frac{x_ix_j(Y_i-Y_j)(Z_i-Z_j)}{d_i d_j}.
 \end{aligned}                                                       \tag{10}
$$

具体地，一次求和来自 $2h w_i U_{ib} U_{ic}/L_a-w_i/h$，二次求和来自 $2w_iw_j(U_{ib}-U_{jb})(U_{ic}-U_{jc})/L_a$。后一项可正可负。只用 (7) 逐项抛掉负贡献会损失抵消。

先设 $n\ge2$。记 $l=2C_a$，$q_i=x_i/(1-x_i)=\sinh t_{ia}/\sinh(l-t_{ia})$。精确的 $\sum_i t_{ia}=l$ 给出

$$
             1=\sum_{A\subseteq\{1,\ldots,n\},\ |A|\ge2}
                \frac{\sinh((|A|-1)l)}{\sinh l}\prod_{i\in A}q_i .     \tag{11}
$$

因为 $(1+e^l q_i)/(1+e^{-l}q_i)=e^{2t_{ia}}$，相乘并展开两端即可。令 $a_i=1+\rho Y_i Z_i$，$b_i=1-\rho Y_i Z_i$。于是 $d_i=(a_i+b_i q_i)/(1+q_i)$。把 (10) 乘以 $\prod_i(a_i+b_i q_i)$，所得多项式每个变量至多一次。常数项为 $\prod_i a_i$，一次项消去。以 (11) 替换该常数项，则 $\prod_{i\in A}q_i$ 的系数除以 $\prod_i a_i$ 后为

$$
 \frac{\sinh((k-1)l)}{\sinh l}
   -\prod_{i\in A}\frac{b_i}{a_i}
       \left[k-1+\rho\sum_{i<j\in A}
                    \frac{(Y_i-Y_j)(Z_i-Z_j)}{b_i b_j}\right],
       \qquad k=|A|\ge2.                                           \tag{12}
$$

这里 $i<j\in A$ 表示两者均在 $A$ 中。

## 盒顶点与凸函数

由 (7)，$Y_i+Y_j\ge0$，$Z_i+Z_j\ge0$。恒等式

$$
 a_i a_j-b_i b_j-\rho(Y_i-Y_j)(Z_i-Z_j)
        =\rho(Y_i+Y_j)(Z_i+Z_j)\ge0
$$

说明 (12) 中被减去的整项至多是

$$
     \sum_{i<j\in A}\prod_{m\in A\setminus\{i,j\}} h_m
             -\binom{k-1}{2}\prod_{m\in A}h_m,
      \qquad h_m=b_m/a_m\in[t^{-1},t],\qquad t=\frac{1+\rho}{1-\rho}.
                                                                    \tag{13}
$$

式 (13) 关于每个变量仿射，所以最大值可在盒顶点取得。假设 $p$ 个变量取 $t$，$q$ 个取 $t^{-1}$，$p+q=k$。设 $f(j)=t^{k-2-2j}$，则顶点值为

$$
    \binom p2 f(q)+\left(pq-\binom{k-1}2\right)f(q-1)
                                    +\binom q2 f(q-2).
$$

在整数 $q-1$ 处，向右用 $f(q)-f(q-1)$ 为斜率，向左用 $f(q-1)-f(q-2)$ 为斜率，均从 $f(q-1)$ 出发。由凸性，这条折线在所有整数上低于或等于 $f$。将折线在 $0,\ldots,k-2$ 上求和正好是上述顶点值，因为向右、向左的总步数分别为 $\binom p2,\binom q2$。论证也适用于 $p=0$ 或 $q=0$。故 (13) 至多为

$$
 \sum_{j=0}^{k-2} t^{k-2-2j}
     =\frac{\sinh((k-1)\log t)}{\sinh(\log t)}
     \le\frac{\sinh((k-1)l)}{\sinh l}.
$$

最后一步用 $\rho=\prod_a\tanh C_a\le\tanh C_a$ 给 $\log t\le2C_a=l$，并将有限和正负指数配成双曲余弦。这样 (12) 全部非负，(10) 得证。若 $n=1$，(10) 中 $x_1=1$，直接给零。

当 $n\ge3$ 且各腿严格正，每对 $i,j$ 都有 $Y_i+Y_j,Z_i+Z_j>0$，故任一 $k=2$ 的 (12) 均严格正。再用 (6)、(9) 即得全部非对角严格负。加上端点直接键时，仍可先细分后送额外星的第三腿至零。此时原来的正星在 (6)、(9) 中仍有严格不等式，在 (10)–(12) 中保留任意两枚原星的严格正项，分母连续且正。具体地，三列的 $C_a$ 都有正下界，任一 $t_{ia}$ 与 $2C_a$ 的差也一致离零，故 $q_i$ 有界。最后取 Schur 补只会继续降低非对角元。

## 直接键的定量下界

这里重述[两端粘接稿](../inverse/glue.md)中的微分方法以完成 (1)。固定不同的 $u,v$，只改变允许的直接键 $J=J_{uv}$，令 $s=G_{uv}$，$ds/dJ=1-s^2$。给定 $\sigma_u,\sigma_v$ 后，余下自旋向量 $Y$ 的条件均值由翻号对称写为 $p\sigma_u+q\sigma_v$，与 $J$ 无关。$R=E\operatorname{Cov}(Y\mid\sigma_u,\sigma_v)$ 正定且随 $s$ 仿射。按条件余项正交分块，若 $A=R^{-1}p$，$B=R^{-1}q$，则

$$
 D_{Y,u}=-A,\quad D_{Y,v}=-B,\qquad
           -D_{uv}=s/(1-s^2)-f(s),\qquad f(s)=p^\top R^{-1}q .
$$

已证符号给 $A,B\ge0$。另外 $p,q\ge0$，可由给定一端后另一端的单调性得到。具体地，条件于一端时的其余图仍是铁磁两体模型，每站更新为正号的条件概率随邻站和边界非减。用相同的均匀数及站序逐站更新正、负两种边界，保序耦合在有限全支撑系统中收敛到相应的平稳边际，故均值单调。于是 $0\le f(s)\le s/(1-s^2)$。

对任意两枚余站 $x,y$，有

$$
 \operatorname{Cov}(\sigma_u\sigma_v,\sigma_x\sigma_y)
                 \ge |G_{ux}G_{vy}-G_{uy}G_{vx}|.
$$

取独立副本 $\tau$，令 $\eta_i=\sigma_i\tau_i$。两对自旋积各自减去副本积后相乘并除以二，期望即左边。给定 $\eta$ 后，$\sigma$ 在两种域上是独立的零场倍键铁磁模型，所以这个乘积的条件期望非负，因其为非负因子乘四标自旋积的期望，后者用逐边指数展开即可。再乘 $\eta_u\eta_x$ 后取总期望，展开恰得绝对值内的行列式。

对 $E[Y_xY_y]$ 求 $s$ 导数，以上行列式除以 $1-s^2$ 为 $p_xq_y-p_yq_x$。减去条件均值那一项后得到 $-R'_{xy}\le2 q_xp_y$。故 $f'=-A^\top R'B\le2 f^2$，从而

$$
       \frac{d(-D_{uv})}{dJ}
           \ge (1-s^2)\left(\frac{1+s^2}{(1-s^2)^2}-2 f^2\right)\ge1 .
$$

沿允许的键从零积分即得 (1)。

## 范围与版本

只要条件于三端后各分量是一枚单独自旋，以上方法对分量数没有限制。[六站整图](../../20261211-ising-c4-09/cosine/six.md)涉及更一般的六站图。任一星换成有多个内部站的铁磁图时，(5) 的修正一般不再秩一。本页尚未覆盖这种替换，也没有证明[一般有限图等价命题](../inverse/equivalence.md)，更没有据此得到三维原格的 Comparator C。

本页推导时 atlas 缓存的 HEAD 为 `0ec5a40a9647c1c1a07854b0ac7e8c7c5eb75f74`。相关稿件按当时实际内容的 Git blob 前缀分别为 `53ee99c6c88b`（逐站平衡）、`9b39aede7476`（两端粘接）、`ff969e1a6554`（六站整图）、`628a906f929e`（一般等价命题）。

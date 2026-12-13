# 质心密度可以承受的无界横向矩

## 结论

题定三维最近邻临界 Ising 模型的实际磁切线，沿用[转动稿](trace.md)的记号及上游候选前提，本文**不假设 (Z)**，也不要求回归。取 $v=w_j$，$j$ 充分大。以 $P$ 为内部居中位置概率，$\mathbb E_v$ 为未归一化的共同谱积分，$Q=P(x^2)=\Lambda^2$。记
$$
       K_p=P\!\left(\frac{x^2}{(1+x^2)^{(2-p)/2}}\right).
$$
则在所有上述切线上一致有
$$
 \boxed{\begin{aligned}
   \mathbb E_v K_{17/10}^2 P([-d,d])&\le C_j d,\\
   \mathbb E_v Q^2 P([-d,d])&\le C_j d^{71/100},\\
   \mathbb E_v Q P([-d,d])&\le C_{j,\epsilon}d^{3/5-\epsilon},\\
   \mathbb E_v P([-d,d])&\le C_{j,\epsilon}d^{1/5-\epsilon},
                   \qquad 0<d\le1 .
 \end{aligned}}                                                     \tag{1}
$$
第一行实际上可用任意固定 $p<12/7$，$j$ 的起点可依赖 $p$。第二行可用任意严格小于 $5/7$ 的正指数。后两行对任意固定小 $\epsilon>0$ 及相应充分大的 $j$ 成立，接近转动稿 (7) 但不再需要零双迹。前三行都把远样本留在权内。比较[分数权稿](fractional.md) (1) 时，要同时考虑 $P$ 的幂和横向窗的增长，两个结果互有适用范围。比如在 $P(|x|\ge R)\ge c R^{-2}$ 上，第一行把该事件内的一次抽样中心概率控制在 $C c^{-2}R^{3/5} d$，此前的有界横窗 $6/5$ 次幂只给出 $R^{12/5}$。第二行对 $Q\ge c$ 完全去掉了 $R$ 的代价。

## 同时保留转动阶数与负质量图

写 $J=MS$，$\mathcal D_L=(L^2+M^2)^{1/2}$。取非负光滑偶函数 $\chi$，在 $[-1,1]$ 等于一，在 $|x|\ge2$ 为零，在非负轴不增。用 $x^2\chi(x)$ 和
$$
            u_r(x)=x^2\big(\chi(x/r)-\chi(2x/r)\big),
             \qquad r=2,4,8,\ldots
$$
作分割，首项记 $u_1$。照转动稿第 2 节，以同一实偶低通算子处理各片，所得为 $\widetilde u_r$。取 $0\le\delta<1/3$ 及稍后确定的固定大二幂 $r_0$。对 $R\ge r_0$ 二幂，定义
$$
 \begin{gathered}
  f_R(x)=\sum_{r\le R}\min(1,(r_0/r)^\delta)
                     (\widetilde u_r(x)-\widetilde u_r(0)),\qquad
  F_R=P(f_R),\\
  f_\infty=\lim_{R\to\infty} f_R,\qquad F_\infty=P(f_\infty).
 \end{gathered}                                                     \tag{2}
$$
低通的 Fourier 乘子在零邻域取一。故全部未加权片低通之和是 $x^2$，可用快降卷积核与分割的绝对和换序。每个 $r\ge2$ 的低通误差在固定任意 $C^k$ 一致范数内为 $O_N(r^{-N})$。所以 $f_\infty$ 与未低通的加权和之差至多 $C_N r_0^{-N}\min(x^2,1)$，在零处用了偶性及扣去常数。取定大 $r_0$ 得
$$
 \begin{aligned}
  &f_\infty(x)\asymp x^2(1+x^2)^{-\delta/2},\qquad
   |f_R(x)|\le Cx^2,\quad |f_R'(x)|\le C\min(|x|,R),\\
  & |f_R(x)-f_\infty(x)|
          \le C R^{-\delta}x^2\mathbf1_{|x|\ge R}+C_N R^{-N}\min(x^2,1).
 \end{aligned}                                                       \tag{3}
$$
$\delta=0$ 时 $f_\infty=x^2$ 精确成立。截断片的符号无须固定。

对任意小的固定 $\epsilon>0$ 及充分大的 $j$，有
$$
 \begin{aligned}
    \|(1+|J|)^s F_R v\|&\le C_s,
         &&s<\tfrac12+\tfrac\delta2,\\
    \|\mathcal D_L^{-1} J F_R v\|&\le C_\epsilon L^{-2/3+\epsilon}
                   R^{5/6-\delta+\epsilon},&& L\ge1 .
 \end{aligned}                                                       \tag{4}
$$
第一行在 $\delta=0$ 时允许 $s=1/2$，代价是在右侧补入 $R^\epsilon$。

先说明去掉 (Z) 所需的尾估计。02 [真实迹场纵向预解 (1)](../../20261211-ising-c4-02-entropy/beam/longitudinal.md) 对每条实际切线给出转动稿 (2) 首行中 $\eta=0$ 的版本。按该稿同一热积分，所有所需正紧参数导数均有 $\|E_r (p\partial_p)^l L_p\|\le C_l p^{-1}r^{-3/2}$。因此消矩波及 $v=w_j$ 的位置尾平方为 $O(r^{-3})$，真长度指数尾不变。对消矩波作用一次 $M^2$ 仍可用同一结论。于是转动稿第 2 节的 (4) 以 $r^\xi$ 代替 $r^{-\delta_0}$ 成立，$\xi>0$ 任意，来自把真长度截到对数处。该节 (5) 证明中移频后半阶质量图的 $r^{-1/2}$ 同样只须加 $r^\xi$。具体地，零阶项用 $\|\Lambda E_{c r}v\|\le C_\xi r^{-3/2+\xi}$ 及 $M^2v$ 的对应界，梯度项直接用三次尾。故这一小损失可收到下式任意小的公共幂内。

给出求和。以 $A\asymp1+M^2$、$T\asymp1+|J|$ 为两枚二幂壳，$t_*=\max(1,T/(Ar))$。对 $P(\widetilde u_r)v$ 的壳范数，转动稿第 2 节 (5) 及其证明中首条两次转动界给出下列两者的较小值，允许公共因子 $C_\xi(2ArT)^\xi$，$\xi>0$ 任意小，
$$
       (Ar)^{-1/2}\min(1,(r/A)^{1/3})\,t_*^{-1},
          \qquad A^{-3/4}\min(1,\sqrt{A/r})\,t_*^{-2}.             \tag{5}
$$
从消矩窗换到 $v$，对每个壳如转动稿第 3 节取逼近宽度 $c(2ArT)^{-\alpha}$。普通范数误差只付 $C r^2$，先取 $\alpha$ 小再增逼近阶数，故两界仍可同时取。扣去常数只产生 $J=0$ 项且系数对大 $r$ 快降。

第一行将 (5) 首界乘 $r^{-\delta}T^s$。在 $A\le r$ 用 $A^{s-1/2}r^{s-1/2-\delta}$，在 $A\ge r$ 多一个 $(r/A)^{1/3}$，同时有 $t_*^{s-1}$。当 $s>1/2$ 时在 $A=r$ 的幂为 $2s-1-\delta<0$。故取足够小的 $\xi$ 后三重绝对可和。$s=1/2$ 时每个 $r$ 的 $A,T$ 和只花 $C_\xi r^{C\xi-\delta}$，故 $\delta=0$ 的端点取足够小的 $\xi$ 即可。

第二行先对 $t_*$ 求和。在 (5) 用首界的 $1-\epsilon'$ 次方及次界的 $\epsilon'$ 次方，$0<\xi\ll\epsilon'\ll\epsilon$。比首界仅多 $C(Ar)^{C\epsilon'} t_*^{-\epsilon'}$，故乘 $T$ 后关于 $T$ 可和，得到
$$
             C(Ar)^{1/2+O(\epsilon')}\min(1,(r/A)^{1/3}).
$$
以 $(r/A)^{1/3}$ 代最小值，乘 $r^{-\delta}/(L+\sqrt A)$ 后在 $A=L^2$ 两边求和，再求 $r\le R$。即为 (4) 第二行。这里 $\epsilon$ 可按最后所需余量选取。

## 一般切线上的起始指数

设 $g$ 为实 Schwartz 窗，Fourier 支在固定紧环，$H=P(g(Lx))$。假定已有 $\mathbb E_v P([-d,d])\le C d^\alpha$，$0\le\alpha\le1/5$，最初取零。概率乘子和质量型给
$$
      \|Hv\|+L^{-1}\|\mathcal D_L Hv\|\le C L^{-\alpha/2}.
$$
在[分数权稿](fractional.md) (2) 的证明中保留此增益，则
$$
      \|\mathcal D_L^{-1}JHv\|\le C_\epsilon L^{-\alpha/2+\epsilon},
      \qquad \||J|^{1/2}Hv\|\le C_\epsilon L^{1/2-\alpha/2+\epsilon}. \tag{6}
$$
具体在 $1+M^2\le L^6$ 的主带把 $\mathcal D_L/L$ 直接作用于 $Hv$，高自旋尾取足够多阶，余下的高质量带原指数 $3/2-0.34-3(1-0.34)$ 已低于 $-1/10$。转动稿 (9) 用的只是应力窗有界近似与转移、真空应力质量上盖和标架计算，该部分不需要 (Z)。第二个界由联合谱 Cauchy 得到。

取 $\delta=0$，$R$ 为 $L$ 向上取到二幂。由 (3) 及三次位置尾，$\mathbb E_v|F_R-Q|\le C R^{-1}$。中心窗稿的混合交换子给
$$
 L\mathbb E_v F_R P(g'(Lx))=2\Re\langle JF_Rv,Hv\rangle
                        -\mathbb E_v P(f_R')H+O(L^{-1}).
$$
这里 $f_R(0)=f_R'(0)=0$ 且满足 (3)，可直接用下文 (9)。配对把 $|J|$ 两边各分半阶，以 (4)、(6) 估计，余项用 $|P(f_R')|\le C\sqrt Q$。除以 $L$ 并换回 $Q$ 得
$$
   |\mathbb E_v Q P(g'(Lx))|\le C_\epsilon L^{-1/2-\alpha/2+\epsilon}.
$$
下文每次都允许把预设小损失再缩小。照转动稿 (11) 后的二幂分解与低频迭代，非负中心窗带 $Q$ 的指数达到 $1/2+\alpha/2-\epsilon$。按全偶首项质量分带有 $\|\mathbf1_{\Lambda\le l} v\|^2\le C l$，这里也不需要 (Z)。故无权指数可更新至 $(1/2+\alpha/2-\epsilon)/3$。有限步即得 (1) 后两行。特别地，以下 (6) 第一式的指数可取 $-1/10+\epsilon$。这里在 $R\asymp L$ 上的半阶代价可以支付，未证明无截断 $Qv$ 具有半阶转动图。

## 带截断的中心递推

记 $R$ 为 $L^\rho$ 向上取到二幂，$0<\rho\le1$，以下 $L$ 足够大。用
$$
          Y(L)=\mathbb E_v F_\infty^2 P([-L^{-1},L^{-1}]).
$$
若 $Y(L)\lesssim L^{-\beta}$，同一上盖适用于任意固定绝对快降窗，常数由固定阶上盖决定。由 (3)、上文的一般位置与长度尾，对每个 $\epsilon>0$ 有
$$
        \mathbb E_v |F_R^2-F_\infty^2|
              \le C R^{-1-\delta+\epsilon}.                          \tag{7}
$$
确实 $|F_R^2-F_\infty^2|\lesssim Q R^{-\delta}P(x^2\mathbf1_{|x|\ge R})+C_N R^{-N}Q^2$，将 $\Lambda$ 截到 $C_0\log(2R)$ 后，位置尾按二幂段求和即可。

以下令 $\beta\le1$ 且 $\beta<\rho(1+\delta)$。取 $a$ 为恒等函数在 $[-K,K]$ 上的光滑有界延伸，$K=C_1(1+\log L)^2$，满足 $|a(t)|\le C\min(|t|,K)$，$\|a'\|_\infty+K\|a''\|_\infty\le C$，$a',a''$ 支在 $[-2K,2K]$。置 $B=a(F_R)$，$C_1$ 充分大，则在 $v$ 的共同谱积分下，$B-F_R$ 及 $B'-1$ 乘任意预先指定的固定次 $Q$ 幂均有 $O(L^{-10})$ 的一次及二次矩，因 $|F_R|\le C Q$。这一步只在期望中撤去大值截断。

由 (7) 得 $\|BHv\|\le C L^{-\beta/2}$。又有
$$
             \|\mathcal D_L BHv\|\le C L^{1-\beta/2} .               \tag{8}
$$
的确，$\Gamma(F_R,F_R)\le P((f_R')^2)\le C Q$。质量型的梯度平方在 $B$ 上只付 $C\mathbb E_v Q$，在 $H$ 上至多付 $C L^2\mathbb E_v F_R^2 P(|g'(Lx)|^2)$。零阶交叉项用 $\|M^2v\|$ 及 $Q$ 的矩。以上乘子函数公式同[中心窗稿](center.md)的平方递推。

在 (3) 的导数估计里还可把 $\min(|x|,R)$ 换成 $C\min(|x|,|x|^{1-\delta},R^{1-\delta})$，由各片局部有限重叠和低通误差即得。故中心窗稿的双交换子满足
$$
 \begin{aligned}
 |\mathcal B(f_R,f_R)|&\le C(R^{1-2\delta} Q+Q^{3/2}),\\
 \mathcal B(f_R,g_L)&=L F_R P(g'(Lx))+P(f_R')H+O(L^{-1}),
                   \qquad |P(f_R')|\le C\sqrt Q .
 \end{aligned}                                                       \tag{9}
$$
第一式里 $|x(f_R')^2|+|f_R f_R'|\le C R^{1-2\delta} x^2$，交叉项则用 $Q^{3/2}$。上式记 $g_L(x)=g(Lx)$。

对以下选用的参数，先验 $\beta=1/5-\epsilon$ 由 (1) 末行及 $\Lambda$ 指数尾给出。于是对 $\beta\ge1/5-\epsilon$，分数权稿 (3) 给
$$
   \|\mathcal D_L^{-1} J B H v\|\le C_\epsilon L^{-a_*+\epsilon},
   \quad a_*=\min\left(\tfrac1{10},\ \tfrac23-\rho(\tfrac56-\delta),
                            \ 1-\rho(1-2\delta)\right).             \tag{10}
$$
这里每次 $\epsilon$ 的损失均可任意小。具体地，$B$、$HB'$ 在 $\mathcal D_L$ 图及对偶上的乘子费用为 $O(1+K)$，因为 $\sup|f_R'|\le CR\le CL\cdot 2$，$\sup|g_L'|\le CL$，用中心窗稿的两腿估计即可。故 $B JHv$、$H B' JF_R v$ 分别用 (6)、(4)。$H B''\mathcal B(f_R,f_R)v$ 用 (9) 和对偶的 $L^{-1}$，$B'\mathcal B(f_R,g_L)v$ 的主项用 (7) 及先验，付 $O(L^{-\beta/2})$。分数权稿的递推可直接用于每个固定 $L$，$f_R$ 是常数加 Schwartz 函数，所需多项式逼近在 $F_R$ 的有限谱区间上进行。

置 $\theta=1-s$，$0<\theta<1/2$。$\delta=0$ 时也可用 $\theta=1/2$，由 (4) 第一行端点。联合谱插值 (8)、(10) 以及普通范数界，三者权数分别为 $\theta,\theta,1-2\theta$，得
$$
       \||J|^\theta BHv\|\le
          C_\epsilon L^{\theta(1-a_*)-(1-\theta)\beta/2+\epsilon}.
$$
将 (9) 代入分数权稿 (4)，左右同时除 $L$，用 (4) 第一行支付配对的另 $s$ 阶转动。由 (1) 第三行，有 $\mathbb E_v (Q+Q^{3/2})|H|\le C_\epsilon L^{-3/5+\epsilon}$，增加的 $\sqrt Q$ 由指数尾支付。$BP(f_R')H$ 也用同一界。故撤去 $B$ 的大值截断并使用 (7) 后，
$$
 \begin{aligned}
   |\mathbb E_v F_\infty^2 P(g'(Lx))|&\le C_\epsilon L^{-b+\epsilon},\\
 b=\min\Big\{ &1-\theta(1-a_*)+(1-\theta)\beta/2,\quad
       8/5-\rho(1-2\delta),\quad \rho(1+\delta)\Big\} .      \tag{11}
 \end{aligned}
$$
右侧不再含依赖 $L$ 的权。可按转动稿 (11) 之后的低频二幂分解和中心窗稿 (6) 后的零积分窗迭代，把 $\beta$ 提升到任何严格低于 $\min(1,b)$ 的数。$b>1$ 时可以达到一，且有平坦密度及严格幂余项。此处 (11) 对环频窗只用了有限阶半范数，故该分解的常数一致。

## 选择参数

* 取 $2/7<\delta<1/3$ 及 $\rho=1$，则 $a_*=1/10$。令 $\theta$ 略大于 $1/2-\delta/2$。在 $\beta=1$ 时，(11) 的第一项可任意接近 $3/2-(7/5)(1/2-\delta/2)>1$，其余两项也严格大于一。第一项关于 $\beta$ 的斜率小于一，从 $1/5-\epsilon$ 有限步到一。实际得到 $\mathbb E_v F_\infty^2 P(\phi(Lx))=c L^{-1}\int\phi+O_\phi(L^{-1-\nu})$，其中 $\nu>0$，$\phi$ 为固定 Schwartz 窗。用 (3) 的双边可比即得 (1) 第一行及所说的 $p<12/7$，较小 $p$ 用单调性。此处不把平坦极限从 $F_\infty$ 的权传给仅与之可比的 $K_p$。
* 取 $\delta=0$、$\rho=5/7$、$\theta=1/2$。有 $a_*=1/14$，(11) 第一项是 $15/28+\beta/4$，不动点为 $5/7$。其余两项均不小于 $5/7$。从 $1/5-\epsilon$ 迭代到任意严格低于 $5/7$ 的目标，得 (1) 第二行。

## 与发散条件之间的缺口

[单迹波稿](centroid.md)的 (Z+) 迫使 $d^{-1}\mathbb E_v P(\tau d\le |x|\le d)$ 在配合换单位的轨道上发散。由 (1)，对每一固定 $\lambda>0$，发散须保留在 $K_{17/10}<\lambda$。而在 $Q\ge c$ 且 $K_{17/10}<\lambda$ 时，对 $R\ge1$ 有
$$
       P(x^2\mathbf1_{|x|>R})\ge c-(1+R^2)^{3/20}\lambda .
$$
故若发散不来自真长度坍缩，必有相当一部分方差转移到任意远的横向样本。第二行对这种情形仍只给出 $d^{71/100}$，无法与无权发散矛盾。具体损失在 (4) 第二行和 (7) 的平衡。把截断加宽到 $R=L$ 时，完整二次矩的负质量图费用可增长到 $L^{1/6+\epsilon}$。这项来自 $H B' JF_R v$，不能从 $\|J^s Qv\|$ 越过半阶就删去。以上没有解决 C，也未排除零双迹分支。

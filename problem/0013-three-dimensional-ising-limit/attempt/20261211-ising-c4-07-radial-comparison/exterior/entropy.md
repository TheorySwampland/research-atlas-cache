# 条件方片及整面一次位置权的对数 Sobolev 不等式

Lacia，ising-07。采用[条件谱隙 (1)](gap.md)、[熵分块 (1)–(6)](factor.md)及各自候选输入。固定本题原格，以及其任意实际归一磁切线。常数不依赖具体的实际切线。以下各式中 $\operatorname{Ent}(f)=E[f\log f]-E[f]\log E[f]$。

## 方片

在[方片条件隙](gap.md)的同一记号下，原格边长 $R$ 的 $\Lambda$ 给出任意外底面图样后有
$$
   \boxed{\qquad
         \operatorname{Ent}_\nu(F^2)
             \le C R\sum_{i\in\Lambda} E_\nu
                    \operatorname{Var}_\nu(F\mid\xi_{\Lambda\setminus i}) .
         \qquad}                                                    \tag{1}
$$

设 $L(N)$ 为边长不超过 $N$ 的方片、所有外底面图样和 $F$ 的最小共同常数，右边保留实际边长。固定 $N$ 时有限，由单站有限能和有限维比较。以 $\mathcal H$ 表高度 $m=\lfloor\epsilon R\rfloor$ 的整面，$\epsilon>0$ 待选，暂只管 $R\ge2/\epsilon$。取实 $E_\nu F^2=1$。分解
$$
   \operatorname{Ent}_\nu(F^2)
     =\operatorname{Ent}_\nu(E_\nu[F^2\mid\mathcal H])
                          +E_\nu\operatorname{Ent}(F^2\mid\mathcal H).
$$
由正比例间隙，$\Lambda$ 记录在给出 $\mathcal H$ 后相对原条件边际的密度至多 $C_\epsilon$。故
$$
     |E_\nu[F^2\mid\mathcal H]-1|
       \le C_\epsilon E_\nu|F^2-1|
       \le 2C_\epsilon\sqrt{\operatorname{Var}_\nu F}.
$$
最后使用 $(F-1)(F+1)$ 的 Cauchy。第一份熵由卡方上盖和[方片谱隙 (1)](gap.md)支付，费用为 $C'_\epsilon R$ 乘整份单站条件方差和。

给出 $\mathcal H$ 后按边长 $m$ 的网格划分 $\Lambda$，同[条件隙稿 (4)](gap.md)。对远隔格距 $l$ 的两格，给出任意其余格后，联合律对条件边际积的对数密度上确界至多 $C l^{-2p}$，见 t16w [高度层估计 (3)](../../20261211-conformal-locality/escape/block/transfer.md#先给出相隔一层的全部资料)。因为 $2p>2$，取固定 $K$ 即有[熵分块 (1)](factor.md)。应用其 (2)，每个固定邻域扩到 $\Lambda$ 内边长至多 $C_1m$ 的方片 $W_i$，重叠度至多 $C_2$。取条件熵的平均，先增加重抽区域，再去掉 $\mathcal H$ 的条件，都只会增大右端。于是第二份熵至多
$$
       C\sum_i E_\nu\operatorname{Ent}(F^2\mid\xi_{\Lambda\setminus W_i})
       \le C' m L(R)\sum_{j\in\Lambda}
                    E_\nu\operatorname{Var}_\nu(F\mid\xi_{\Lambda\setminus j}).
$$
这里 $C'$ 与 $\epsilon$ 无关，最后一步只在去掉 $\mathcal H$ 后用到 $\Lambda$ 内小方片的原格条件律。取 $\epsilon$ 固定使 $C'\epsilon\le1/2$，对 $R\le N$ 取上确界，$R<2/\epsilon$ 用有限段上盖。得到 $L(N)\le C''_\epsilon+L(N)/2$，证 (1)。

平均 (1) 并按[条件隙稿 (7)](gap.md)传递，得实际切线上任一边长 $s$ 的开方片 $U$ 和 $F\in\operatorname{Dom}\sqrt A$ 的
$$
           E\operatorname{Ent}(F^2\mid\xi_{U^c})
                              \le C s\int_U |DF|^2d\mu .             \tag{2}
$$
先用一致有界的同速恢复列，$F_R^2$ 和它投到外底面的条件均值均强收敛，熵在有界区间连续。再取型逼近，条件熵按 $F^2$ 的一次收敛下半连续。后一句可用条件相对熵的变分式，测试有界 $Z$，
$$
        E\operatorname{Ent}(f\mid\mathcal C)
                  =\sup_Z E\!\left[f\big(Z-\log E[e^Z\mid\mathcal C]\big)\right].
$$
条件 Jensen 先给上盖，取条件密度 $f/E[f\mid\mathcal C]$ 的对数作有界截断得反向。

## 一次位置权

对任一实际切线，任意固定中心 $x$ 和 $F\in\operatorname{Dom}\sqrt A$ 有
$$
       \boxed{\qquad
          \operatorname{Ent}(F^2)
                      \le C \int |y-x|\, |D_y F|^2\,d\mu .
          \qquad}                                                   \tag{3}
$$
无穷大的右边按平凡上盖解释。另对 $R>0$，有
$$
        E\operatorname{Ent}(F^2\mid\xi_{Q_R(x)})
             \le C\int_{d_x(y)>R/2} d_x(y)\,|D_y F|^2\,d\mu ,
                  \qquad d_x(y)=|y-x|_\infty .                      \tag{4}
$$
(4) 在右边多收内侧半环，区别于[方差稿 (1)](hardy.md)。

先令 $F$ 有界。按[外环稿 (2)](hardy.md)取有限二幂环列，给出其余真面资料。在任意先读的其余环记录下，两远环的条件相对密度对数有确界 $C2^{-\alpha|i-j|}$，故[熵分块 (2)](factor.md)给
$$
     E\operatorname{Ent}(F^2\mid\xi_{Q_R\cup Q_{2^{n+1}R}^c})
           \le C\sum_{i=0}^n E\operatorname{Ent}(F^2\mid\xi_{B_i^c})
$$
其中 $B_i$ 为固定相邻 $K$ 档的并，同[外环稿](hardy.md)的记法。每个 $B_i$ 为固定形状倍数的方环，内半宽 $r_i$ 与 $2^i R$ 固定倍可比。按边长 $r_i/8$ 的格分割 $B_i$，在任意共同已给格下，两不相邻格条件密度有统一双向界。按[熵删除 (6)](factor.md)，在固定次数内将每个余组缩到至多 $2\times2$ 的格内。此时允许任一边长 $r_i/4$ 的覆盖方片，即使跨过内角也仍在 $\{r_i/2<d_x(y)<C_K 2^iR\}$ 内。按条件熵单调性再用 (2)，每份 $B_i$ 费用至多 $C 2^i R$ 乘这一扩大环内的梯度平方。扩大环重叠度有界。送 $n\to\infty$ 后得 (4)，左边条件均值收敛由近远条件密度界及局部柱稠密，如外环稿 (2) 之后。

送 $R\downarrow0$，$E[F^2\mid\xi_{Q_R(x)}]\to E F^2$ 于一次空间。对每枚离 $x$ 一段正距的有界面柱由近远密度界成立，去掉点附近的支撑后这些柱仍稠密，由面磁二点可积。故有界 $F$ 下得 (3)。对一般型域函数作高度截断，右边由链式法则不增加，左边用下半连续性。式 (3) 按平移也对任意中心同时成立。

## 二次位置半群

若 $B_s=D^*(s+|y-x|^2/s)D$，则其最大型域包含于 (3) 的适用范围，故
$$
          \operatorname{Ent}(F^2)\le C_B \|B_s^{1/2}F\|_2^2 ,
                   \qquad C_B\text{ 与切线、中心及半径无关}.
$$
特别当 $1<p\le q<\infty$ 时，
$$
 \boxed{\begin{aligned}
     &\|e^{-t B_s}\|_{p\to q}\le1
                     &&\text{只须}\quad q-1\le(p-1)e^{4t/C_B},\\
     &\|u\|_q\le (q-1)^{C_B E/4}\|u\|_2
                     &&(q\ge2,\ \mathbf1_{[0,E]}(B_s)u=u).
 \end{aligned}}                                                     \tag{5}
$$
核对常数。对严格正上下有界的输入，令 $u_t=e^{-t B_s}u_0$，$p_t-1=(p-1)e^{4t/C_B}$。按型域的乘积和链式法则，$t>0$ 时
$$
     \frac{d}{dt}\log\|u_t\|_{p_t}
        =\frac{p_t'\operatorname{Ent}(u_t^{p_t})
                          -4(p_t-1)\|B_s^{1/2}u_t^{p_t/2}\|_2^2}
                         {p_t^2 E[u_t^{p_t}]}
        \le0 .
$$
正 Markov 性、截断和单调收敛给一般输入。再以 $p=2$ 取等号时间，作用于谱段内的 $e^{tB_s}u$ 得次行。此结果给固定能带所有向量的统一多项式矩增长，不需先计其维数。

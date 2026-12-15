# 高斯平移与最优窗的空间相关和

取[窗内优化 (1)–(6)](optimum.md)的原格 $N$，并用[混合核](kernel.md)及其所引前提。本页允许 $N$ 扩张到任意非负可和格表，方式为有限截断单调取极限。由 $N(v)\le\sum v_i$ 和次可加，扩张在 $\ell^1$ 中连续。

对任意有界支撑的概率测度 $\mu$，记 $\gamma_t$ 为协方差 $t I_3$ 的高斯密度，$f_t=\mu*\gamma_t$。$\mu$ 也可以是一组带权点。取实半径 $R>0$、中心 $a\in\mathbb R^3$，
$$
    x_i=(i-a)/R,\quad v_i=R^{-3} f_t(x_i),\qquad
     W_R(\mu,t)=\int_{[0,1]^3} N(v)\,da .
$$
中心只在一个格胞内平均。若 $\mu=\delta_0$，写 $W(R)=W_R(\delta_0,1)$。有 $W_R(\delta_0,t)=W(R\sqrt t)$。

## 公式

令 $p$ 是 (1) 中 $v$ 的最优表，此处 (1) 指[窗内优化的定义](optimum.md)。令 $P=P_p$ 为[熵二阶核](kernel.md)对应的转移矩阵，从 $p$ 出发得到平稳链 $I_0,I_1,\ldots$。它只在空间位置上走，步数不指格距变化次数。置
$$
   u_i=-\nabla\log f_t(x_i),\quad \bar u=\sum_i p_i u_i,\qquad
   c_k(v)=E[(u_{I_0}-\bar u)\cdot(u_{I_k}-\bar u)] .
$$
用 $N(v)\,da/W_R(\mu,t)$ 对中心作概率平均，记为 $\langle\cdot\rangle$。有
$$
 \boxed{\quad
     -2\partial_t\log W_R(\mu,t)
          =\mathcal I_R(\mu,t):=\left\langle
                             \sum_{k\ge1}c_k(v)\right\rangle,
         \qquad c_k(v)\ge0 .
 \quad}                                                            \tag{1}
$$
特别地，取 $t=1$、$\mu=\delta_0$，$u_i=x_i$，
$$
        -\partial_{\log R}\log W(R)
                 =\left\langle\sum_{k\ge1}
                      E[(x_{I_0}-\bar x)\cdot(x_{I_k}-\bar x)]
                   \right\rangle .                                \tag{2}
$$
从第一步开始求和，零步的方差已被平移项精确抵消。取 $t\ge t_0>0$、$\mu$ 支在半径 $D$ 之内，在 $R\sqrt t$ 充分大时有
$$
      \boxed{\qquad
          0\le\sum_{k>n} c_k(v)
                       \le C t^{-1}\exp(-c n^{1/4}) .
      \qquad}                                                     \tag{3}
$$
常数依赖 $t_0,D$，对 $a$、$R$ 一致。以下先在有限格表算出 (1) 的来源，再证明根数趋无穷时所需的统一估计。

## 有限站的二阶导数

在任意有限全正表上最优点也全正。若 $i$ 为遗漏站，向极大点补 $\epsilon e_i$ 并重新归一。记 $a_i(s)=\partial_i q(sp)$。对于有正权重的 $j\ne i$，
$$
 a_i(s)\le\operatorname{sech}^2(s p_i),\qquad
 a_i(s)\le1-G(i,j)\tanh^2(s p_j).
$$
第一项只留 $i$，第二项只留 $j$，由 GHS 和单点公式成立。故当 $p_j$ 有正下界、$p_i\downarrow0$ 时
$$
  \partial_i(\mathcal H-E_q)(p)
       =\log\frac{d_i(p)}{p_i}
       =\int_0^\infty[\operatorname{sech}^2(s p_i)-a_i(s)]\,ds/s
                      \longrightarrow+\infty .                    \tag{4}
$$
可在固定下端到 $\epsilon_0/p_i$ 之间取严格正的积分下盖，$\epsilon_0$ 依赖这一对站。原有正支撑上的导数连续有限，见[窗内优化 (6)](optimum.md)，故遗漏站不可能。结合[高斯窗稿的严格凹性](gaussian.md#任意有限表的唯一选择)，内点 Hessian 在零质量方向可逆，最优表光滑。

记 $\mathcal P w=w-\sum p_i w_i$。对 $v_i$ 作对数速度为 $w_i$ 的变化，微分 $p_i=v_i d_i(p)/N(v)$，得到
$$
  d\log N(v)=\sum p_i w_i,\qquad
    d\log p=(I-P)^{-1}\mathcal P w ,
$$
逆阵只在零均值空间使用。固定线性方向 $b_i=v_i w_i$，再求导时 $d w_i=-w_i^2$。因此
$$
       \frac{D^2 N(v)[b,b]}{N(v)}
          =\langle\mathcal P w,[(I-P)^{-1}-I]\mathcal P w\rangle_p
          =\sum_{k\ge1}\langle\mathcal P w,P^k\mathcal P w\rangle_p .
                                                                    \tag{5}
$$
$P$ 可逆平衡且半正定，在零均值空间范数小于一。每项都非负。

先把 $v$ 限制在固定有限盒，记 $N_L$ 为此时的数值。由于 $\partial_t v=R^2\Delta_a v/2$、$\nabla_a v_i=v_i u_i/R$，链式法则给
$$
          2\partial_t N_L=R^2\Delta_a N_L
                                 -N_L\sum_{k\ge1}c_{k,L}.          \tag{6}
$$
$L$ 有限时不能把第一项在格胞上的积分直接扔掉。

## 远处站的较弱混合

记 $r=R\sqrt t$、$z_i=(i-a)/r$。可以只取 $a$ 在固定紧盒内，截断盒取足够大以包含 $|z|\le2$，平移其余中心即可。由 $D,t_0$ 的取法，
$$
       v_i\le C r^{-3}e^{-|z_i|^2/4},\qquad
       v_i\ge c r^{-3}\ \ (|z_i|\le1),\qquad
       \sqrt t\,|u_i|\le |z_i|+D/\sqrt{t_0}.
$$
最后一步对高斯平移的混合求梯度即可。用[高斯稿 (5)](gaussian.md)前的内盒试探和平方根估计得
$$
                N_L\asymp g_r,\qquad p_i\le C v_i.                 \tag{7}
$$
此处 $p$ 暂指盒内最优表。

[核稿 (4)–(6)](kernel.md)在这类表上给以下带权版本。存在 $B\subset\{|z|\le C\}$，$p(B)\ge c$，使
$$
      K_p(i,j)\ge c(1+|z_i|)^{-6},\qquad j\in B .                    \tag{8}
$$
确实，先用 (7) 在固定大球内保留至少四分之三质量，在其中取一枚小格作 $B$。在任何另选的固定大球内照用核稿的两个近远情形。更远的 $i$ 同 $B$ 中任取的 $j,k$ 形成一远两近，故三次系数下盖为
$$
        \sum_k p_k U_{ijk}\ge c g_r^2(1+|z_i|)^{-3}.
$$
用到 $G(i,j)\gtrsim\chi_{|i-j|}/|i-j|^3$ 和 $\chi$ 单调。核稿 (6) 的误差仍为 $O(g_r s^3)$，其中站场为 $s p/g_r$。这是因为其证明只需 $\sup_i(Gp)_i\lesssim g_r^2$ 及对应的 Wick 界，它们都由 (7) 的高斯上盖给出。保留 $0<s<c(1+|z_i|)^{-3/2}$ 后对 $ds/g_r$ 积分即得 (8)。

故对任意实向量 $w$，用 $m_B=\sum_{j\in B}p_j w_j/p(B)$，
$$
   \langle w,(I-P)w\rangle_p
       \ge c\sum_i p_i(1+|z_i|)^{-6}(w_i-m_B)^2 .                   \tag{9}
$$
对零均值 $w$ 和 $M\ge1$，在 $|z|>M$ 用 Cauchy–Schwarz、(7) 和 $p(B)\ge c$，得
$$
     \|w\|_{2,p}^2
         \le C(1+M)^6\langle w,(I-P)w\rangle_p
                     +C e^{-c M^2}\|w\|_{4,p}^2 .                  \tag{10}
$$
取 $w=P^j\mathcal P(\sqrt t\,u_\ell)$，$u_\ell$ 是向量 $u$ 的一个分量。平稳性和 Jensen 使四范数有统一上界，半正定性给
$\|w\|_2^2-\|Pw\|_2^2\ge\langle w,(I-P)w\rangle_p$。固定终点 $k$，用同一 $M=k^{1/8}$ 迭代至 $\lfloor k/2\rfloor$，得
$$
            0\le t c_{k,L}\le C e^{-c k^{1/4}} .
$$
相加、略减 $c$ 得 (3)。这里没有假定无界高斯支撑上有统一谱隙。

## 撤去截断

固定 $R$，在 $t>0$、$a$ 的任意紧参数集上撤去截断。下面细节也适用于变化并收敛的参数列。为取 (1)–(2) 只要求 $r$ 足够大。由 (7) 及高斯上盖，盒内极大表相对紧于 $\ell^1$。所得极限 $p$ 的每个固定站都为正。否则可选一个极限正站 $j$，在 (4) 中取遗漏站 $i$，左边却等于 $\log(N_L/v_i)$，一致有界。

有限表磁荷 $q$ 的 $L^1$ Lipschitz 常数至多一，由 GHS 和零场单站导数一。因此可延拓到可和正表。固定 $R$ 的高斯共同上盖下，$E_q$ 连续。小强度用[熵稿 (7)](entropy.md)后分子一次项给出的统一三阶误差，大强度用 $q(sp)\le\sum_i\tanh(s p_i)$，在一至无穷上除以 $s^2$ 的积分可按站由 $C p_i(1+|\log p_i|)$ 控制，高斯尾使其一致可和。同样适用于 $\mathcal H(p)$ 及 $\sum p_i\log v_i$。故极限达到所有相同高斯上盖下的上确界，比较时可先截断任一个试探表并归一。

固定坐标导数在上述收敛下也可传递。对任意 $b>0$，有
$$
     q(h+b e_i)-q(h)
          =\frac{\tanh b}{1+\tanh b\,\langle\sigma_i\rangle_h}
                                        \partial_i q(h).
$$
用 $\exp(b\sigma_i)$ 的显式展开即得，故单站导数通过有限差分传递。对两站同作展开，对固定 $i,j$ 微分其有限有理式即可传递二阶导数。也可对上式再对 $j$ 微分，用
$\partial_i q(h+b e_j)$ 的同一有理式。又
$$
      0\le T(sp)_{ij}\le2\operatorname{sech}(s p_i)
                                     \operatorname{sech}(s p_j)
$$
由对角公式和半正定性成立，故 $K_p(i,j)$ 收敛。

若两个不同的极限表都达到最大值，在它们的开线段上取质量比不同的两个固定站 $i,j$。由 $U_{iij}=2G(i,j)$ 与 (6) 所用的小强度展开，$K_p(i,j)$ 在该线段的中部有正下界。用[熵稿 (3)](entropy.md)的站对损失，先对两个截断归一表的线段积分再取极限，得到严格正的 Jensen 差，矛盾。故极大表唯一，且各步都不依赖于子列。

极限核仍有行和一。对固定 $i$，在 $s$ 的有限区间上用 $T_{ij}\le2$ 及 $\ell^1$ 紧性，余部的行质量从 $s_0$ 起至多 $\operatorname{sech}^2(s_0 p_i)$。故链的任意固定步联合律收敛。高斯上盖、平稳性及 (3) 给整份相关和的收敛与紧参数连续性。

最后取非负光滑紧支权 $\zeta(a)$，满足 $\sum_{j\in\mathbb Z^3}\zeta(a+j)=1$，可用单位格指示与光滑概率核卷积。在 (6) 乘 $\zeta$ 积分，空间导数移到 $\zeta$，再对任意紧时间段积分。送 $L\to\infty$，此时 $N$ 和相关和关于 $a$ 都逐格周期，$\sum_j\Delta\zeta(a+j)=0$ 令第一项精确消失。连续性给 (1)。高斯尺度换元给 (2)。这一步也说明中心平均的权重必须与选定单位相配。

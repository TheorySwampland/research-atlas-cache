# 允许趋零的步长

ising-max-10，Lacia。用[随切线选步长 (1)–(7)](walk.md)（fa475144）及其候选输入。沿用 $\mathcal K,S,F,m,\sigma,g,b,f$。仍假定 $S$ 非空。这里可以同时选全部有界的居中步长，或一族几乎都不移动、偶尔有远尾的步长。

## 条件

设 $p$ 属于任意一族均值为零的概率，有 $v_p=\int t^2dp>0$。允许 $\inf v_p=0$，假设存在 $\kappa,C>0$ 使
$$
            \int t^2 e^{\kappa |t|}dp(t)\le C v_p .                  \tag{1}
$$
则仍有
$$
 \boxed{\quad \exists X\in S\cap\operatorname{supp}m,\qquad
                  \int f_X\,dp\le0\quad \text{对族中全部 }p .
            \quad}                                                   \tag{2}
$$
不要求族的参数空间紧，也不声称此见证集合有正测度。允许并入任一预先指定的有界区间 $[-L,L]$ 上的全部居中概率。这样便可同时要求
$$
                  f_X(t)\le t g(X)\qquad(|t|\le L).                 \tag{3}
$$
确实在 $-l,h$ 取零均值两点分布，得到 $f_X(h)/h\le f_X(-l)/(-l)$，让一个点趋零即可。

## 以二阶矩为时间

沿用上稿的 $k_p$。取
$$
             q_p(dy)=2 k_p(y)dy/v_p .
$$
这是概率，由 (1) 和 Taylor 积分有共同指数尾。取弱闭包 $A$，为紧度量空间，允许含 $\delta_0$。在 $\mathcal K\times A$ 上
$$
   d(X,q)=\int b(\sigma_y X)dq(y),\qquad
                   d(X,q_p)=\frac{2}{v_p}\int f_X(t)dp(t)
$$
是连续函数。每个 $R\ge2$，按紧性取有限批 $p$ 使其最大值与 $A$ 上最大值在全部 $X$ 的差至多 $1/R$。每次选择这一批内使 $d$ 最大的一枚。如此每个 $R$ 内 $v_i$ 即第 $i$ 步的条件二阶矩有正下盖，不要求下盖对 $R$ 一致。

按上稿相同的 $\tau$ 定义
$$
 \nu_R=\frac1{R^2}\int E_X\sum_{i<\tau}
                       v_i\delta_{(\sigma_{Y_i}X,q_{p_i})}\,dm(X).
$$
仍有 $E_X\sum_{i<\tau}v_i\le C' R^2$。对 $\tau\wedge N$ 的停后平方期望恰为对应的期望和，末步中模大于 $B$ 的额外平方费用由 (1) 至多为此和乘 $2C e^{-\kappa B}$，其余同上稿。固定 $R$ 内故有 $E_X\tau<\infty$，停后均值为零。越界尾估计用 (1) 按 $v_i$ 加权求和，有 $l\ge1$ 时
$$
       \Pr_X(|Y_\tau|>R+l)\le C C' R^2 e^{-\kappa l}.
$$
所以 $W_{X,R}$ 的 $O(R\log R)$ 积分误差不变。$v_i q_{p_i}=2k_{p_i}(y)dy$，恰给
$$
         \int\!\!\int h(\sigma_y X)dq(y)d\nu(X,q)=\int h\,dm
                                          \qquad (h\in C_c(S)) .     \tag{4}
$$
这里 $\nu$ 为模糊子列极限。确实有限 $R$ 的右侧误差至多 $C R^{-1}\log R\int |h|dm$。每个 $q$ 在某共同 $[-d,d]$ 有至少一半质量，故上稿 (4) 仍成立。对 $y$ 先作光滑截断，用共同指数尾、该质量界和 $m$ 不变性，即可通过极限。$\nu$ 支在取最大值处且非零。

(4) 放 $b\mathbf1_{B_N}$ 时，把指标移到 $X$ 的误差仍趋零。上稿 (6) 前的单位段证明只须用 $\sup_{q\in A} q\{j\le |y|\le j+1\}$ 付款，无需 $q$ 有密度。因此
$$
            \lim_{N\to\infty}
             \int_{B_N\times A}\max_{q'\in A}d(X,q')d\nu(X,q)=0 .
$$
若 (2) 失败，则支撑上处处最大值严格正，矛盾。可见这里从有限批过渡到整族所用的紧性在归一化核上，未把一列非固定点的极限预设为非固定点。

# 只用二幂档且把放大倍数定死

**条件证明。** 使用[悬浮模板 (1)–(8)](amplify.md)的输入、t13v 的[同尺寸正钉盒](../../20261211-ising-kac-fold/extremal/capacity.md)与 t13s 的[格距连续性](../../20261211-tangent-uniqueness/transport/mesh.md)。不要求单条切线先有尺度律。

固定任意整数列 $m_N\uparrow\infty$。仍用远处悬浮的正盒模板 $P$、最深处的标准站响应 $b$。对 $N$ 枚整数
$$
          n_1\ge m_N,\qquad
          n_{i+1}-n_i\ge m_N
$$
令
$$
    U_N=\bigcup_{i=1}^N P^{(2^{n_i})},\qquad
    R_N=2^{n_N}.
$$
则有
$$
 \boxed{\quad
  \text{Comparator C}
   \quad\Longleftrightarrow\quad
    \lim_{N\to\infty}\sup_{n_1,\ldots,n_N}
      \frac{1}{N}
       \left|\log\frac{b(U_N^{(3R_N)})}{b(U_N)}\right|=0
                          \quad\text{对每个固定 }P.
 \quad}                                                              \tag{1}
$$
上确界按所列不等式取，模板不随 $N$ 变。外层尺度从 $R_N$ 到 $3R_N^2$，没有其它可变放大参数。若 C 失败，对某个固定 $P$，上确界对所有充分大的 $N$ 都有同一严格正下盖。这一页没有得到上确界趋零的证明。

## 两个离散取样

记
$$
          f_P(j)=\log b(P^{(2^j)}),\qquad
          g_P(j)=\log b(P^{(3\cdot2^j)})= f_{P^{(3)}}(j).
$$
各值在 $[-\log2,0]$ 内。为了在 $P\mapsto P^{(3)}$ 下封闭，证明反向时可将[模板条件](amplify.md)收紧为对格胞的**整个物理支撑**要求
$$
   |y-(d,0)|_\infty\le \epsilon_0 d,\qquad
                   1\le z\le\epsilon_0 d .
$$
这里 $d$ 为某个正整数，模板放大三倍后取 $3d$。原稿所有估计在这一较小模板族上不变，且任意固定两份有理立方图样仍可放得足够高再移得足够远。

若所有 $f_P(j)$ 收敛且 $g_P(j)-f_P(j)\to0$，则 C 成立。具体地，对任意两份有理二进立方图样 $K,K'$，取同一二幂 $2^p$ 清掉顶点分母。沿尺度 $2^j$ 读它们即沿尺度 $2^{j-p}$ 读放大后的整数格胞表。用[悬浮模板 (5)](amplify.md)在**同一份**固定 $H,d$ 下分别取 $r=2^{j-p}$ 和 $r=3\cdot2^{j-p}$。两列的左端具有相同极限，分母有正下界。送 $H$ 及 $d/H$ 趋无穷，得这两列上原全格的任意两份硬钉磁荷比都有同一极限。二进有理顶点足够，因为正距长方盒的有界小位移由[固定盒的移动面 (4)](../../20261211-tangent-uniqueness/box/fixed.md)及[远端磁荷连续性](../../20261211-ising-kac-fold/extremal/dichotomy.md)传递。也可以直接在同尺寸稿的稀疏小立方替换中只取二进细度。

由同尺寸识别，方差一场在 $2^j$ 及 $3\cdot 2^j$ 两列只有同一切线 $X$。写 $T_s$ 为按坐标放大 $s$ 后再将同一探针的方差调回一的作用。实际切线的紧性与固定比例换算给 $T_2 X=T_3 X=X$。这两种倍数及其倒数的乘积在正实数中稠密，$T_s$ 对 $s$ 连续，故 $T_s X=X$ 对每个 $s>0$ 成立。任意趋于无穷的正实尺度写为 $2^j u_j$，先取子列使 $u_j$ 在 $[1,2]$ 收敛。格距连续性将其切线仍识别为 $X$，由[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得 C。反向由[单模板极限](amplify.md)成立。

## 令末档兼作公共伸缩

对 (1) 的几何，[乘积 (8)](amplify.md)给归一化的有号对数差
$$
          \frac1N\sum_{i=1}^N
             [g_P(n_N+n_i)-f_P(n_i)]+O_P(2^{-\gamma m_N}).           \tag{2}
$$
若 C 成立，两列同极限，右边一致趋零。若 C 失败且各 $f_P$ 收敛，则有一份 $P$ 使 $f_P,g_P$ 的两个极限不同，(2) 对任意许可档位都给所需分离。

剩下某份 $f=f_P$ 不收敛的情形，记 $g=g_P$。取 $\eta>0$，各选 $N-1$ 枚整数 $s_i,t_i$，两组都满足所需的起始与间距下界，且 $f(s_i)-f(t_i)\ge4\eta$。取 $W$ 大于两组末档加 $m_N$。对 $w$ 在 $W,\ldots,W+K-1$ 均匀取样，固定两组后选 $K$ 足够大，使
$$
                 |E[g(w+s_i)-g(w+t_i)]|\le\eta
$$
同时成立。这只用区间平移后相差至多 $2|s_i-t_i|$ 个位置及 $g$ 有界。故存在同一 $w$，使
$$
    \sum_{i<N}\big[f(s_i)-g(w+s_i)+g(w+t_i)-f(t_i)\big]
                                   \ge 3\eta(N-1).
$$
在两组中保留全组有号差的绝对值至少 $3\eta(N-1)/2$ 的一组，把 $w$ 接在末尾，作为 $n_N$。多付一项至多 $\log2$，而 (2) 的总误差为 $o(N)$。于是 (1) 的上确界至少为 $\eta$，证毕。

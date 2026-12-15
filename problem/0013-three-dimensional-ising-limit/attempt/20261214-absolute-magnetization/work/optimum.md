# 从远端磁化自动选择窗内权重

沿用[远端熵](entropy.md)和[均匀混合](kernel.md)的题定原格输入及核验状态。只读无穷远端 $q$。给一张非负、非零的有限格表 $v$，允许内有空洞，先定义
$$
 \begin{aligned}
   F_v(p)&=\mathcal H(p)-E_q(p)+\sum_i p_i\log v_i,\qquad
   \log N(v)=\max_p F_v(p),\\
   d_i(p)&=\exp(-1-\partial_i E_q(p)),\qquad
   Z_v(p)=\sum_i v_i d_i(p),\qquad
   T_v(p)_i=\frac{v_i d_i(p)}{Z_v(p)} .                             \tag{1}
 \end{aligned}
$$
$p$ 是支在 $\{v>0\}$ 上的概率表，求导和迭代时在正内部。可把 $v$ 乘常数使 $\sum v_i=1$，此时 $F_v(p)=-E_q(p)-\mathrm{KL}(p\Vert v)$。起点 $p^0=v$，用 $p^{k+1}=T_v(p^k)$。无需选择阈值、方差、初始猜测或优化步长。

## 半径一致的结论

固定 $A$，设 $v$ 为支在 $[-AR,AR]^3$ 内的任意概率表，$v_i\le A/R^3$。写 $g_R=\sqrt{G(\lfloor R\rfloor e_1)}$。存在 $C<\infty$、$\rho<1$，使充分大半径上极大点 $p^*$ 唯一，且
$$
 \boxed{\quad
    C^{-1}g_R\le N(v)\le Cg_R,\qquad
    p^k_i,\ p_i^*\le C v_i,\qquad
    0\le\log\frac{N(v)}{Z_v(p^k)}
            +\mathrm{KL}(p^*\Vert p^{k+1})\le C\rho^{k+1}.
 \quad}                                                            \tag{2}
$$
对数项本身也非负。没有让 $k$ 随 $R$ 增大才得到固定精度。原则上 $p^*$ 是由自旋响应决定的形状，和作为输入的 $v$ 可以不同。

## 单站上盖和整窗下盖

为行文方便写 $E=E_q$。先对任何有限概率表 $p$ 证明
$$
                 p_i\le d_i(p)\le C\sqrt{(Gp)_i}
                      \qquad(p_i>0).                               \tag{3}
$$
前式由[核稿 (7)](kernel.md)的逐站单调性和单点公式 $d_i(p_i e_i)=p_i$。记 $a_i(t)=\partial_i q(tp)$，$a_*(t)=\operatorname{sech}^2t$。由 (1) 中的导数及其在单点质量一处取值，
$$
          -\log d_i(p)=\int_0^\infty [a_i(t)-a_*(t)]\,dt/t .
$$
在远点和 $i$ 之间用 GKS 得
$$
          a_i(t)\ge 1-\langle\sigma_i\rangle_{tp}q(tp)
                        \ge 1-t^2(Gp)_i .
$$
末步用 GHS。积分至 $((Gp)_i)^{-1/2}$，余部 $a_i\ge0$，给 (3)。

另一方面，$q(tv)\le\min(t,C_A/g_R)$，用[局部远端泛函 (3)](../../20261211-tangent-uniqueness/transport/charge.md)的原格一次范数界。故 $E(v)\le\log(1/g_R)+C_A$，具体地在 $t=1$ 及 $1/g_R$ 切开积分即可。因此 $F_v(v)\ge\log g_R-C_A$。

## 精确迭代余量

写 $B_E(r,p)=E(p)+D E(p)[r-p]-E(r)$。对正内部的 $p$ 和任意允许的 $r$，
$$
           F_v(r)=\log Z_v(p)-\mathrm{KL}(r\Vert T_v(p))+B_E(r,p).
                                                                    \tag{4}
$$
直接代入 $E(p)=\sum_i p_i\partial_i E(p)+1$。由 $B_E\ge0$ 得
$$
    F_v(p)\le\log Z_v(p)\le F_v(T_v(p))\le\log N(v).                 \tag{5}
$$
特别所有迭代分母至少 $c_A g_R$。

令 $M(p)=\max_{v_i>0}p_i/v_i$。由 $Gv\lesssim_A g_R^2$ 与 (3)，若 $Z_v(p)\ge c_A g_R$，则
$$
                 M(T_v(p))\le C_A\sqrt{M(p)} .
$$
故各步 $M(p^k)$ 一致有界。极大点由有限单纯形的连续性存在。在自身的正支撑内，拉格朗日条件给
$$
           p_i^*=v_i d_i(p^*)/N(v)\quad(p_i^*>0).
$$
分母用 (4) 的同支撑版本或 Euler 公式确定。由于 $N(v)\ge c_A g_R$，相同平方根估计给 $M(p^*)\le C_A$，(3) 也给 $N(v)\le C_A g_R$。这里没有假定极大点在原支撑的内部。

由统一上盖，连接任意两个上述迭代表或极大点的线段都能用[核稿 (2)](kernel.md)。严格凹性给出极大点唯一，且
$$
            B_E(p^*,p^k)\le \rho\,\mathrm{KL}(p^*\Vert p^k)
                                \quad(\rho<1).
$$
在 (4) 取 $r=p^*$，结合 (5) 即得 (2)，起始相对熵至多 $\log M(p^*)$。

## 原格对偶

由 (1)，$N$ 正齐次、保序。还有精确式
$$
      N(v)=\sup_p\sum_i v_i d_i(p),\qquad
      \mathcal H(p)-E(p)=\inf_{v>0}\left\{\log N(v)-\sum p_i\log v_i\right\}.
                                                                    \tag{6}
$$
第一式可只取任意给定含 $v$ 支撑的有限表上的正概率，第二式先在该表上取正 $p$。第一式上界来自 (4) 取 $r=T_v(p)$，该步允许 $v$ 有零项。对正 $v$，在任一极大点用其正支撑内的 Euler 式，再将零坐标补上趋零的正质量，旧支撑上 $d_i$ 收敛。后者由 $a_i(t)\le\operatorname{sech}^2(tp_i)$ 和 (3) 的零端界支配。由连续性或同一支持论证扩到有零项的 $v$。第二式取 $v_i=p_i/d_i(p)$ 达到等号，因为此时 $F_v$ 凹且在 $p$ 的切向导数为零。

因此 $N$ 也凸。对任意平移平均 $\mu*v$，$N(\mu*v)\le N(v)$。若 $\mu$ 是有限概率表，下方还有 $N(\mu*v)\ge e^{-\mathcal H(\mu)}N(v)$，只用最大平移权重与保序即可。后一个下盖一般很粗。

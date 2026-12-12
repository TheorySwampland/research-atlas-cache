# 负半阶通量与搬运的共同估计

**条件证明，ising-c4-05。** 用[陡锥包络 (1)](transport.md)、[体积余项 (1)–(2)](../obstacle/deficit.md)和[周期共轭](dual.md)。给出没有逐点正下盖时的近均匀组约束，并将两边的压力几何写成同一个优化问题。保留前述候选输入。

在周期 $P$ 的格方胞上写 $q_i=c_0$，$p_i\ge0$，$\sum_i p_i=c_0P^2$。水平函数用周期提升，第一变量的和只取一个周期，记
$$
      \mathcal D(v)=\sum_i\sum_{j\in\mathbb Z^2,\ j\ne i}
                       \frac{(v_i-v_j)^2}{|i-j|_\infty^3},
       \qquad
      \mathcal J(p)=\sup_{\operatorname{Lip}(v)\le1}
                     [(p-q)\cdot v-\mathcal D(v)] .
$$
$v$ 在 $\mathcal J$ 中允许实值，距离取周期最大范数。$c(f)$ 仍是任一格胞倍率的向上单胞容量，$c^*$ 是其在**整数**图上定义的共轭。则
$$
 \boxed{\qquad
        c_1\mathcal J(p)-C P^2 \le c^*(p)\le C\mathcal J(p).
 \qquad}                                                            \tag{1}
$$
这里的加性面积误差来自整数舍入，在按周期立方归一后趋零。

## 证明

令 $L$ 取[陡锥稿](transport.md)中的固定整数。对 $L$-Lipschitz 整数图 $u$ 有
$$
                       E(u)\ge c_L\mathcal D(u).
$$
确实令 $g=G_1(u)$、$w=g-u$。对 $w_i>w_j$ 的项，用 $w_i-w_j\le\min(w_i,(L+1)|i-j|)$ 分距离档，得
$$
                 \sum_{j\ne i}\frac{(w_i-w_j)_+^2}{|i-j|^3}
                             \le C(L+1)w_i .
$$
所以 $\mathcal D(u)\le C_L(\mathcal D(g)+\sum w_i)$，用[体积余项 (1)–(2)](../obstacle/deficit.md)即得。对任意整数 $f$ 令 $U=G_L(f)$，于是
$$
       p\cdot f-c(f)
          \le(p-q)\cdot U-c_2\mathcal D(U)-\sum_i p_i(U_i-f_i).
                                                                       \tag{2}
$$
取 $v=bU$，$0<b\le\min(1/L,c_2)$，得 (1) 上盖。保留一半二次项还得到，若 $p\cdot f-c(f)\ge c^*(p)-eP^3$，则
$$
              \mathcal D(U)+\sum_i p_i(U_i-f_i)
                          \le C(\mathcal J(p)+eP^3).                \tag{3}
$$

反向取任意实值 $1$-Lipschitz 图 $v$ 及固定小 $0<b<1$。用 $f_i=\lfloor b v_i+t\rfloor$，$t$ 在 $[0,1]$ 共同均匀。$f$ 仍为 $1$-Lipschitz，期望为 $bv$。又 $\mathcal D(f)\le2b^2\mathcal D(v)+CP^2$，因为舍入差至多一且二维逆三次核可和。故
$$
             c^*(p)\ge b(p-q)\cdot v-Cb^2\mathcal D(v)-CP^2 .
$$
取足够小的固定 $b$，对 $v$ 取上确界即证下盖。

## 等价的拆分

对总和零的实向量 $u$，定义
$$
     \|u\|_{-1/2}^2=4\sup_v [u\cdot v-\mathcal D(v)],
       \qquad
     \|u\|_{\rm tr}=\sup_{\operatorname{Lip}(v)\le1}u\cdot v .
$$
则
$$
           \mathcal J(p)
              =\min_{u+w=p-q}
                   \left[\tfrac14\|u\|_{-1/2}^2+\|w\|_{\rm tr}\right].
                                                                       \tag{4}
$$
两份向量都取总和零。上盖直接逐项比较。反向在固定均值零后取到 $\mathcal J$ 的 $v$，令 $u=\nabla\mathcal D(v)$，$w=p-q-u$。二次式在 $v$ 取到其无约束上确界，最大化的方向导数不等式则给 $w\cdot(v'-v)\le0$ 对每个可行 $v'$ 成立。这证明等号。若 $w$ 是两个非负同总质量向量的差，则第二项由任何相应搬运表的费用上盖，这里不需另外调用最优运输对偶。

## 近均匀组约束

分组直径至多 $l$，允许单站组取 $l=0$。假设每组的 $p$ 平均至多 $(1+\epsilon)c_0$，$0\le\epsilon\le1$。则
$$
 \boxed{\qquad
    c^*(p)\le C\mathcal J(p)\le C'\big(l P^2+\epsilon^{3/2}P^3\big).
 \qquad}                                                            \tag{5}
$$
对 (3) 的近最优图，还有
$$
          c_0 P^2\max f-c(f)
                 \le CP^3\left[(l/P)^{1/3}+\sqrt{\epsilon}+e^{1/3}\right].
                                                                       \tag{6}
$$
这可与[允许零通量的近均匀组](../obstacle/block.md)比较。不需要 $p_i$ 处处为正。

令 $p'$ 为在各组把 $p$ 换成组均值，组内搬运费用至多 $c_0lP^2$。令 $u=p'-q$，则 $\|u\|_\infty\le c_0$，$\sum |u_i|\le 2c_0\epsilon P^2$。在 (4) 取 $w=p-p'$。以下直接证明
$$
                 \|u\|_{-1/2}^2
                        \le C\|u\|_\infty^{1/2}\|u\|_1^{3/2}.
$$
用不归一的离散 Fourier 变换 $\widehat u(k)=\sum_j u_j e^{-2\pi i j\cdot k/P}$，$k$ 取最短代表。$\mathcal D$ 在 $k\ne0$ 的符号与 $|k|/P$ 可比。按[平壁符号 (9)](../height.md)的分壳证明，用的是同一个全格逆三次核。因此左侧至多 $C P^{-1}\sum_{k\ne0}|\widehat u(k)|^2/|k|$。若 $u\ne0$，取 $R=P\sqrt{\|u\|_\infty/\|u\|_1}\in[1,P]$。$|k|\le R$ 的和用 $|\widehat u|\le\|u\|_1$，其余用 Parseval，得
$$
       C P^{-1}R\|u\|_1^2+C P R^{-1}\|u\|_\infty\|u\|_1
          \le C'\|u\|_\infty^{1/2}\|u\|_1^{3/2}.
$$
由此得 (5)。

最后 $\max U=\max f$，$U$ 是固定 $L$-Lipschitz 图，故 $\operatorname{osc} U\le C_L\mathcal D(U)^{1/3}$。在离其均值至少振幅一半的点，对半宽为振幅除以 $8L$ 的方片取平均，仍保留固定比例振幅；小振幅用单站。每个半宽 $s\ge1$ 的片与二倍片的平均差至多 $C\sqrt{\mathcal D(U)/s}$，由两片间两重和及 Cauchy 给出。向外加倍至整周期求和便得所需振幅界，见[压力稿 (4)](../obstacle/pressure.md)。再用陡锥下盖 $c(f)\ge c_0\sum U_i$、(3) 及 (5)，得 (6)。

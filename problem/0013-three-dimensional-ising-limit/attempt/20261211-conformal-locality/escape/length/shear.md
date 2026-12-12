# 短距离端已有尺度律时的自旋二首项

固定实际切线 $X$，$K_X(r)$ 为分离磁二点，$K_X(1)=1$。只假设
$$
           X(r\,\cdot)/\sqrt{K_X(r)}
                   \ \longrightarrow\ Q\qquad (r\downarrow0)
$$
且 $Q$ 有磁维数 $\Delta$。记 $C_T>0$ 为 $Q$ 的[应力二点系数 (2)](../../radial/coefficient.md)，$T_{12}$ 不加下标时为 $X$ 的应力。采用[双镜奇单纯性 (1)–(2)](../../../20261211-scale-rigidity/mirror/level.md)、[球壳报告](../../choice/spectrum/ring.md)、[局部点插入](../../local/point.md)与[分离核连续性](../../trace/compact.md)及其候选输入。

## 结论

记 $\mathcal E_R$ 为中心球半径 $R$ 以外的场资料，$e_1,e_2$ 正交单位向量，$e_\pm=(e_1\pm e_2)/\sqrt2$。置
$$
 \begin{aligned}
   O_e(r)&=X(-re/2) X(re/2)/K_X(r),\\
   F_r&=O_{e_+}(r)-O_{e_-}(r),\qquad
   c_*=-\frac{3\Delta}{4\pi C_T}.
 \end{aligned}
$$
在一切外配对中，$F_r$ 用两点各自的半径 $r/16$ 薄壳代表相乘。对某个 $r_0>0$、$\gamma>0$ 和 $\varepsilon(r)\to0$，有
$$
  \left\| E_X[F_r-c_*r^3 T_{12}(0)\mid\mathcal E_R]\right\|_2
         \le C (r/R)^3[\varepsilon(r)+(r/R)^\gamma]
                    \qquad(0<r<R\le r_0).                          \tag{1}
$$
读数只按外端条件均值使用。这里的 $r_0$ 可依赖 $X$。无需向 $Q$ 收敛的速率。

## 两份报告的奇异值

把全场翻号偶、关于第一及第二坐标反射均为奇的子空间记为 $\mathcal U$。用球心为共同原点的反射。对大常数 $m$，考虑从 $B_r$ 内二次空间到 $\mathcal E_{mr/2}$ 的条件算子 $A_{r,m}$，限制于 $\mathcal U$。有
$$
     \limsup_{r\to0}s_1(A_{r,m})\le C_Q m^{-3},
      \qquad
     \limsup_{r\to0}s_2(A_{r,m})\le C_Q m^{-3-\delta}
                                                                      \tag{2}
$$
对某个 $\delta>0$ 成立。$s_2$ 可直接读成到秩至多一算子的算子范数距离。先固定 $m$ 取上极限，右边常数不依赖充分大的 $m$。

说明 (2)。在 $[e^4 r,e^5 r]$ 和 $[e^{-6}mr,e^{-5}mr]$ 两份开壳上加独立白噪声，各自在自身单位取强度 $K^{3/2-\Delta}$，$K$ 为二幂。两端直接配对可用各自给定相邻报告后的条件均值配对代替，算子误差上极限至多 $C_N K^{-N}$。确实，先用内报告作一次[屏蔽 (4)](../transport.md)，再把所得读数作为内端用外报告作一次。固定 $m,K$ 时，所需的每个小长度单位比值在 $r\to0$ 时趋于 $Q$ 的比值，故屏蔽估计中实际强度与标称强度的比较常数最终可取二。这里不使用传递稿中的幂速假设。具体地，在原格逼近上每一报告的观测长度与壳半径除以 $K$ 在统一常数下可比，再由[错配屏蔽](../../../20261211-tangent-uniqueness/box/mismatch.md)传到该固定切线。任一次比较只须估计从一端穿过一份有缓冲的壳。

两端到报告的算子都是压缩。对固定 $m,K$，报告间的配对算子用白噪声密度平方根搬运后，在 Hilbert–Schmidt 范数中趋于 $Q$ 下的算子。由固定强度报告密度的强收敛及[传递稿 (5)](../transport.md)的 Lipschitz 比较即得。全部操作保持 $\mathcal U$。在 $Q$ 上，由两壳之间的径向传递及[双镜谱隙](../../../20261211-scale-rigidity/mirror/level.md)，配对算子的前两个奇异值分别至多 $C_Q m^{-3},C_Q m^{-3-\delta}$，因为对数间隔为 $\log m-11$。上极限后送 $K\to\infty$ 得 (2)。

## 用准确的应力列消去第一项

写 $D_r$ 为 $r^3 T_{12}(0)$ 在半径 $r/2$ 球外的条件代表。它仅读 $B_r$ 内，范数有界。取 $G_R=F_{4R}$，只读半径 $R$ 外，范数一致有界。对固定 $m$，在 $r\to0$ 时
$$
       m^3 E_X[D_r G_{mr}]\ \longrightarrow\ c_Q\ne0.              \tag{3}
$$
事实上只把长度换到 $mr$ 单位，$D_r$ 在该配对中就是 $m^{-3}T_{12}(0)$，右端由[应力与两磁点 (3)](../../radial/coefficient.md)在 $Q$ 上直接给出，非零且与 $m$ 无关。对任意 $U\in L^2(B_r)\cap\mathcal U$ 定义
$$
     c_r(U)=\frac{E_X[U G_{mr}]}{E_X[D_r G_{mr}]} .
$$
由 (2)–(3)，$m$ 固定且 $r$ 足够小时，$|c_r(U)|\le C\|U\|_2$，还有
$$
        \|A_{r,m}(U-c_r(U)D_r)\|_2
                             \le C m^{-3-\delta}\|U\|_2 .          \tag{4}
$$
用任一外端单位读数配对，乘以 (3) 的分母，所得二阶行列式由 $s_1s_2$ 乘四个端点范数的积控制。由此得到 (4)，常数对充分大的 $m$ 一致。

## 沿半径重复消去

固定 $m$ 足够大使 (4) 右边系数至多 $m^{-3-\gamma}$，$0<\gamma<\delta$。再取 $r_0$ 足够小使每步都可用。令 $r_j=m^j r$，$U_0=F_r$，$U_{j+1}=A_{r_j,m}(U_j-c_{r_j}(U_j)D_{r_j})$。按[开壳条件独立](../../../20261211-tangent-uniqueness/box/markov.md)，每个输出在其条件球面外任意薄壳上可读，故可在 $B_{r_{j+1}}$ 中使用。于是
$$
 \begin{aligned}
        \|U_j\|_2&\le C m^{-(3+\gamma)j},\\
        F_r&= C_j(r)\,r^3 T_{12}(0)+U_j
                   \qquad\text{在 }\mathcal E_{r_j}\text{ 的配对中},\\
        C_j(r)&=\sum_{i<j} m^{3i} c_{r_i}(U_i).
 \end{aligned}
$$
$C_j$ 的第 $i$ 个增量有共同上盖 $C m^{-\gamma i}$。令 $J(r)$ 为 $r_j\le r_0$ 的末个整数，$C_{J(r)}(r)$ 与任一较早的 $C_j(r)$ 相差至多 $C m^{-\gamma j}$。

对固定 $j\ge1$，将上述第二式配 $G_{r_j}$，分母 $E[r^3 T_{12}(0)G_{r_j}]$ 与 $m^{-3j}$ 可比。故
$$
  \limsup_{r\downarrow0}
     \left|C_{J(r)}(r)-
       \frac{E_Q[F_1 G_{m^j}]}
            {E_Q[T_{12}(0)G_{m^j}]}\right|\le C m^{-\gamma j}.
$$
这里比值内的所有场均用 $Q$。由 $Q$ 上的[径向应力投影](../../radial/coefficient.md#正交投影的读数)，单位二点态的应力分量是
$-3\Delta\,\mathsf T_{ee^\top-I/3}/(8\pi C_T)$。两方向相减有 $e_+e_+^\top-e_-e_-^\top=e_1e_2^\top+e_2e_1^\top$，给 $c_*\mathsf T_{12}$，其余分量按双镜谱隙严格更快。故比值在 $j\to\infty$ 时趋于 $c_*$。令 $\varepsilon(r)=|C_{J(r)}(r)-c_*|$，在任意 $r_j\le R<r_{j+1}$ 使用 $U_j$ 的范数界和 $R^3 T_{12}$ 的外代表上盖，即得 (1)。

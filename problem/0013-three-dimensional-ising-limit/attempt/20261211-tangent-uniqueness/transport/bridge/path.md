# 已读自旋的线性预测余项有一条正的两步路径上盖

固定有限零场铁磁 Ising 图，记 $K_{uv}=E\sigma_u\sigma_v$。取一个未读端点 $i$ 和不含 $i$ 的格站表 $A$。定义
$$
 M_i(A)=E[\sigma_i\mid\sigma_A],\qquad
 H_i(A)=\sum_{j\in A}K_{ij}\sigma_j-M_i(A).
$$
$H_i(A)$ 对各个钉值递增，而且对任一站 $w$，
$$
 0\le E[\sigma_w H_i(A)]
 \le \sum_{j,l\in A:\ j\ne l} K_{ij}K_{jl}K_{lw}.                 \tag{1}
$$
右侧以**有序对**计数，$w$ 允许属于 $A$。不要求 $A$ 内行和小。单枚钉的余项为零。结论是有限图不等式，用 [Ding–Song–Sun 的有场差比较](../../box/posterior.md)和 FKG。无限自由态的有限表由自由耗尽得到。

## 增量与费用

钉住 $A\setminus\{j\}$ 时，$M_i(A)$ 关于第 $j$ 站的半差落在 $[0,K_{ij}]$。下端用 FKG。上端把 $j$ 站的正负钉视作相反的场，保留其余钉作任意共同背景，用有场差比较撤去该背景，零场半差恰为 $K_{ij}$。故 $H_i(A)$ 递增，由 FKG 得 (1) 左边。

对 $B\subset A$，记 $C_{uv}(B)=\operatorname{Cov}(\sigma_u,\sigma_v\mid \sigma_B)$。协方差比较给 $0\le C_{uv}(B)\le K_{uv}$。预测余项的递增性和全协方差公式给出
$$
  0\le K_{uv}-E C_{uv}(B)=E[M_u(B)\sigma_v]
            \le\sum_{l\in B}K_{ul}K_{lv}.                        \tag{2}
$$
若 $u\in B$，最后一步直接保留 $l=u$。

固定任意揭示顺序，在 $j$ 前的已读表记为 $B_j$，$V_j=C_{jj}(B_j)$。真实有限场下 $0<V_j\le1$。依次预测 $\sigma_i,\sigma_w$，二值回归给两枚预测鞅同一步增量的条件乘积期望为 $C_{ij}(B_j)C_{jw}(B_j)/V_j$，故
$$
 E[M_i(A)\sigma_w]=\sum_{j\in A}E\frac{C_{ij}(B_j)C_{jw}(B_j)}{V_j}.
$$
把右边每一项自 $K_{ij}K_{jw}$ 减去，用 $V_j\le1$ 及两项协方差的逐项上下盖，所得差上盖为
$$
 K_{jw}(K_{ij}-E C_{ij}(B_j))+K_{ij}(K_{jw}-E C_{jw}(B_j)).
$$
代入 (2)，对每对 $l$ 先于 $j$，恰收取 $i,l,j,w$ 与 $i,j,l,w$ 各一次，证明 (1)。

## 条件端点与任意保序计划

给定两份同图外场 $\pm h$，$h\ge0$，把它们接成一枚零场鬼点 $w$，鬼键强为 $h$。下文 $K$ **包含鬼点**，$a_j^0=K_{jw}$。取任意保序耦合的端点 $\sigma_A^\pm$，只要求两端各自有给定边际。记 $D_j=(\sigma_j^+-\sigma_j^-)/2$ 及
$$
 e_i(A)=\tfrac12\big[H_i(A)(\sigma_A^+)-H_i(A)(\sigma_A^-)\big].
$$
$M_i(A)$ 用未给出鬼点的边际，故这是一份两端共用的函数。两端的任一联合抽法都有
$$
 0\le e_i(A),\qquad
 E e_i(A)\le \sum_{j,l\in A:\ j\ne l}K_{ij}K_{jl}a_l^0.             \tag{3}
$$
若用独立概率 $p$ 读预定表 $A_0$，且固定抽样表后各端仍有指定边际，则
$$
 E e_i(A)\le p^2
       \sum_{j,l\in A_0:\ j\ne l}K_{ij}K_{jl}a_l^0.                 \tag{4}
$$
也可只要求每对不同站同入表的概率至多 $p^2$。这里无需按两端发生同翻的稀有事件改变测度。对任意一组已发生的正变化，逐次改变其中各站时的线性预测亏损总和也至多 $e_i(A)$，因为余项沿整条有序路径递增。

同样在固定 $A$ 下，若给出 $\sigma_A$ 以后仍用两端各自的鬼点条件，则
$$
 \tfrac12\big(E[\sigma_i\mid\sigma_A^+,w=+]-E[\sigma_i\mid\sigma_A^-,w=-]\big)
        \ge \sum_{j\in A}K_{ij}D_j-e_i(A).                          \tag{5}
$$
这是先在两端各自撤去鬼点条件，按 FKG 只减小左侧。对大量远钉直接使用 (5) 会付全表的两步路径和。[局部传回](local.md)只付靠近目标的费用。

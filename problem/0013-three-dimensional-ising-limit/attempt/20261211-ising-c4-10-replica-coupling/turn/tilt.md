# 一枚倾斜剪切的符号

ising-max-10，Lacia。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。取全体 $K_X(1)=1$ 的实际磁切线。采用 t16w [应力两份正谱 (3)–(6)](../../20261211-conformal-locality/choice/comparison/mass.md)（Git blob 126e1edc）、[迹判据](../../20261211-conformal-locality/stress/trace.md)（f2a203cd）、[切线连续性 (1)](../../20261211-conformal-locality/trace/compact.md)（bd57fdcc）及 02 [回归 (1)、(6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）和各自候选输入。本页用点值，不含接触。

## 两个剪切分量

以 $e_3$ 为分离方向，置
$$
  t_X(r)=\langle T_{12}(0)T_{12}(re_3)\rangle,\quad
  v_X(r)=-\langle T_{13}(0)T_{13}(re_3)\rangle,\quad
                    b=(e_2+e_3)/\sqrt2 .
$$
$t,v$ 均为非负反射范数平方，真实**不反射极化**的倾斜读数为
$$
       j_X(r)=\langle T_{1b}(0)T_{1b}(re_3)\rangle
                         =\tfrac12(t_X(r)-v_X(r)).
$$
两个混合项由 $e_2$ 反射消去。则
$$
    \boxed{\qquad
        \text{完整 Comparator C}\quad\Longleftrightarrow\quad
               j_X(1)\ge0\quad\text{对所有实际切线}.
              \qquad}                                               \tag{1}
$$
若失败，必有一枚非固定切线 $j_X(1)<0$。在固定点上 $j_X(r)=0$。未证普遍下盖。

## 精确导数

沿用上述两份正谱 $\rho_0,\rho_2$ 的规范，$\rho_i([0,M])\le C M$。令 $D=r\partial_r$，
$$
 \begin{split}
         F_i(r)&=\frac1{4\pi r}\int e^{-mr}d\rho_i(m),\\
         B_i(r)&=(2-D)(4-D)^2 [r^2 F_i(r)]\\
               &=\frac r{4\pi}\int e^{-mr}
                      (9+9mr+4m^2r^2+m^3r^3)d\rho_i(m).
 \end{split}
$$
均在给定 $X$ 上，必要时写 $B_{i,X}$。则
$$
 \boxed{\qquad
      r^6(v_X(r)-t_X(r))=\tfrac14 B_{0,X}(r)+D B_{2,X}(r).
        \qquad}                                                     \tag{2}
$$
$B_0$ 在非固定切线上逐点严格正。$B_i$ 与固定阶 $D$ 导数均一致有界。

确实，写 $L_{ij}=\partial_i\partial_j-\delta_{ij}\Delta$。用 $1/(m^2+|p|^2)$ 的三维逆 Fourier 核，在 $r>0$，$T_{ij}$ 与自身的配对（$i\ne j$）为
$$
           L_{ii}L_{jj} F_2 + \tfrac14\partial_i^2\partial_j^2 F_0 .
$$
这由 t16w 两份正谱 (4) 的交叉两项相消所得。可先截质量再在分离处用指数收敛取极限；在动量分布中截断由该稿 (6) 给多项式支配。核的逆变换也可由 $(-\Delta+m^2)e^{-mr}/(4\pi r)=\delta_0$ 验证。

在 $re_3$ 处用 $r^k$ 记录径向 Euler 多项式，取出 $k(k-2)r^{k-4}$，再依次读 $t,v$ 的系数，
$$
 \begin{array}{c|cc}
   &t&v\\\hline
   F_2 &(k+1)(k-3)+1&-2(k-1)\\
   F_0/4&1&-(k-3)
 \end{array}
$$
例如 $L_{11}L_{22}=\partial_3^2\Delta+\partial_1^2\partial_2^2$，换 $2,3$ 得另一份，再带上 $v$ 的负号。两行相减分别为 $4-k^2$ 和 $2-k$。乘回因子并对 $r^2F$ 使用 $k=D-2$ 即得 (2)。$B_0=0$ 当且仅当 $\rho_0=0$，由同稿 (5)–(6) 和平面迹积分等价于迹二点恒零，故由迹判据得严格性。

## 回归只用一份连续函数

$X\mapsto B_{2,X}(1)$ 连续，且 $B_{2,\sigma_s X}(1)=B_{2,X}(e^s)$，$\sigma_s$ 为取长度单位 $e^s$。连续性可按 t16w 切线连续性稿的张量窗证明先取任意分离应力点的分量，再用 $C|x|^{-6}$ 上盖积分得两份谱稿中的平面剪切 $k_2(t)$ 连续。正测度 $m^3d\rho_2$ 以此为 Laplace 变换，故随切线模糊收敛。去低质量和大质量尾分别用 $CM$ 与指数上盖，即得 $B_2$ 的连续性。换单位后 $k_2(t)$ 变为 $e^{4s} k_2(e^s t)$，等价于 $\rho_2$ 变为质量放大 $e^s$ 的推前再乘 $e^s$。固定点上 $B_2$ 为常数，故 $j=0$。

若 (1) 右侧成立，则 $-D B_{2,X}(1)\ge B_{0,X}(1)/4$，在非固定集严格正。若该集非空，02 回归稿 (6)–(7) 的单侧可积结论应用于这个有界连续函数的负轨道导数，负部为零，积分应为零，矛盾。也可直接对单位段差用 (6)。全体固定后，按[副本稿末段](copy.md#逐条切线)的 07 排慢漂移等候选输入得完整 C。反之完整 C 的单一归一化切线为固定点，已给等号。

本页的见证按 $B_2$ 选择，与其它磁波回归稿的见证未要求相同。

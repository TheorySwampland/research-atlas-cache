# 强观测的后验剩余和可恢复噪声分别有正的白噪声极限

采用[分区稿](sector.md)的全尺度输入和[任意幂屏蔽](mismatch.md)。在原无限格场上逐站观察
$$
 Y_i=\sqrt\lambda\,\sigma_i+Z_i,\qquad Z_i\text{ 独立标准高斯},\qquad
          c_0\le\lambda\chi_r\le C_0,\qquad \chi_r=r^3q_r .
$$
$\lambda$ 可依赖 $r$，$r\ge1$。在分母 $R\to\infty$ 时只要求 $N=R/r\to\infty$。实际报告可在固定物理开盒 $D$ 内读取或在整个格上读取。取实 $f\in C_c^\infty(D)$，写 $f_i=R^{-3/2}f(i/R)$，$Z(f)=\sum_i f_i Z_i$。定义
$$
       S(f)=\mathbb E[Z(f)\mid Y],\qquad
       T(f)=Z(f)-S(f) .
$$
于是 $-T(f)$ 也等于以 $\sqrt\lambda$ 为单位的真实自旋线性读数减去全部报告下的最佳估计。

**结论。** 有只依赖 $\lambda$ 的 $c(\lambda)$，且有 $c_*>0$ 使
$$
    c_*\le c(\lambda)\le1-c_*,
 \qquad
 \log\mathbb E[e^{zT(f)}\mid Y]
              -\tfrac12 z^2 c(\lambda)\|f\|_{L^2}^2
                       \longrightarrow0 \quad\text{于 }L^1           \tag{1}
$$
对每个实 $z$ 成立。沿任意磁切线且 $c(\lambda)\to c$ 的子列，$S,T$ 在有限组测试下趋于方差密度分别为 $1-c,c$ 的两份独立白噪声，且二者都独立于磁场极限。这里的方差分配允许依子列而变。尤其已读报告在宏观白噪声里保留一个严格正的可估计比例。此结论没有假设两点已唯一。

## 平均后验核的长度矩

先用全格报告，写 $C_Y(i,j)=\operatorname{Cov}(\sigma_i,\sigma_j\mid Y)$，$\bar C(i-j)=\mathbb E C_Y(i,j)$。两核非负，且 $C_Y(i,j)\le G(i-j)$。可先取自由宿主和有限报告域，再对固定原格尺度增域，用条件均值的鞅收敛。对每个 $k$ 和 $d=|i-j|_\infty$，
$$
                 \bar C(i-j)\le C_k q_{1\vee d}(1+d/r)^{-k}.          \tag{2}
$$
只要报告域含 $i$ 周围半径 $3d/4$ 的盒，同一上盖也适用于有限报告下的平均后验核。确实，$d\gg r$ 时，在距 $i$ 约 $d/4,d/2$ 的两个表面之间用[错配稿 (3)](mismatch.md)。单站 $i$ 到第一面、末面到单站 $j$ 的转移，各自振幅收缩系数由[任意实场比较](posterior.md)至多为 $C g_d$。中间段的振幅再乘该段极端交叉比的常数倍，由[逐层振幅乘积](mismatch.md)。乘起即得 (2)。小 $d$ 用原二点上盖。若远端 $j$ 更远，只需在 $i$ 周围有一个与 $d$ 同阶的完整报告盒，固定几何比例可任意缩减。

于是有
$$
    c(\lambda):=\lambda\sum_{z\in\mathbb Z^3}\bar C(z),\qquad
       \lambda\sum_z (1+|z|^2/r^2)\bar C(z)\le C .                   \tag{3}
$$
对近距用 $\lambda\chi_r\asymp1$，远距按二幂环用任意幂。全格报告下，$Z$ 的条件协方差恰为 $\lambda C_Y$，故 $S$ 的协方差是 $I-\lambda\bar C$。取越来越宽的常数窗得到 $c(\lambda)\le1$。

## 两端都留有固定余量

先证 $c(\lambda)>c_*$。取 $s=\lfloor\kappa r\rfloor$，$\kappa$ 足够小，先考虑 $r$ 足够大。令 $M=\sum_{i\in B_s}\sigma_i$，其方差至少 $c v_s^2$，$v_s=s^3g_s$。给出 $B_{Ls}$ 外的全部真实自旋，条件均值绝对值至多 $C s^3g_{Ls}$，由正负边界单臂。先取固定大 $L$，平均条件方差仍至少 $c' v_s^2$。在已知外自旋后，再加入盒内报告。对报告强度从零至 $\lambda$，条件方差的平均损失为
$$
       \int_0^\lambda\sum_{i\in B_{Ls}}
              \mathbb E\operatorname{Cov}_u(M,\sigma_i)^2\,du
                          \le C\lambda\chi_{Ls} v_s^2 .
$$
等式为[高斯后验方差导数](../entropy/density.md)。平方和用 DSS 上盖于 $G{\bf1}_{B_s}$ 在大盒内的平方范数。其最大项至多 $C\chi_s$，一范数至多 $C s^3\chi_{Ls}$。再取 $\kappa$ 足够小，损失小于初始下盖的一半。撤去已知的外自旋、保留全部报告只增大平均方差，因此
$$
               |B_s|c(\lambda)\ge\lambda\mathbb E\operatorname{Var}(M\mid Y)
                                            \ge c\lambda v_s^2.
$$
$\lambda\chi_s$ 有固定正下界。$r$ 有界时给定其余自旋，在单站高斯通道上用有限能及有界强度得到同一结论。

再证严格上界。取 $\ell=\lceil Lr\rceil$，$L$ 为大固定数，以一枚尺度 $\ell$ 的实光滑格窗 $u$ 满足 $\sum_i u_i^2=1$，$\sum_i(u_i-u_{i+z})^2\le C |z|^2/\ell^2$。由 (3)，
$$
 \operatorname{Var} S(u)=1-c(\lambda)
         +\tfrac12\lambda\sum_{i,z}\bar C(z)(u_i-u_{i+z})^2
                \le 1-c(\lambda)+C L^{-2}.
$$
另一方面，$\mathbb E S(u)Y(u)=\mathbb E Z(u)Y(u)=1$，而 $\operatorname{Var}Y(u)\le 1+C\lambda\chi_\ell\le C' L^{2-2\delta}$，来自 $\chi_\ell/\chi_r$ 的严格上幂。故
$$
                        1-c(\lambda)\ge c L^{-2+2\delta}-C L^{-2}.
$$
选固定充分大的 $L$ 即可。这个证明只用了平均后验核局部化和原二点的上幂隙。

## 条件方差在物理大窗上自平均

写 $V_f(Y)=\operatorname{Var}(Z(f)\mid Y)=\lambda\sum f_i f_j C_Y(i,j)$。首先
$$
                     V_f(Y)-c(\lambda)\|f\|_2^2
                             \longrightarrow0\quad\text{于 }L^2 .     \tag{4}
$$
对全格报告，期望的结论由 (3) 对位移差平方求和直接得到。以下给出自平均及换成有限报告的理由。

把含测试支撑的格盒分成边长 $r$ 的小立方。相距超过 $Lr$ 的两块，在 $V_f$ 中的贡献合计绝对值的期望至多 $C_{f,k}L^{-k}$，先取 $L\ge10$ 固定，用 (2)。若测试支撑近外边界，则按支撑距边界的固定正比例选 (2) 的几何参数。近对块中，每对的贡献
$$
              \lambda\operatorname{Cov}_Y
                 \left(\sum_{i\in J} f_i\sigma_i,\sum_{j\in J'} f_j\sigma_j\right)
$$
绝对值至多 $C_f N^{-3}$，由任意实场下的二点上盖及每块内的行和。将这一对的条件化改为只读围绕它的 $Mr$ 盒的报告，$M\gg L$。由[错配稿 (3)](mismatch.md)，平均改变量至多 $C_{f,k} N^{-3} M^{-k}$。具体地，在 $Mr$ 盒的中间厚壳上应用相对混合，给端点记录乘除外部场后，$J\cup J'$ 联合分布的双向对数密度差至多为一个有界、均值 $\le C_k M^{-k}$ 的随机量。先在原条件均值处中心化两块读数，比较中心化乘积和两项均值，再用两块的条件二阶矩上盖，得到所述费用。该做法允许 $f$ 变号。

局部化后的和可按第一块归组，每组只读 $O(Mr)$ 邻域，大小至多 $C_{f,L}N^{-3}$。两组中心相距 $d\ge C M r$ 时，其协方差绝对值至多
$$
              C_{f,L} N^{-6}(Mr/d)^{1/2+\delta},
$$
因为原自旋联合记录有[相对混合](../fk/mixing.md)，各处再独立加噪声。较近的组直接用一致上界。先固定 $L,M$ 令 $N\to\infty$，局部化和的方差趋零。全格和有限报告中的局部化和完全相同。再送 $M$ 及 $L$ 到无穷即得 $L^1$ 收敛。由 $0\le V_f\le\mathbb E[Z(f)^2\mid Y]$，所有固定阶矩有界，故得到 (4)。

## 高斯平移给全部高阶

给定报告，$Z(f)$ 的条件对数矩母函数在 $u$ 处的二阶导数恰为 $V_f(Y-u f)$。因 $Z(f)=Y(f)-\sqrt\lambda\sum_i f_i\sigma_i$，乘以 $\exp(uZ(f))$ 就是把报告中的自然场换成 $Y-u f$，条件方差不受常量平移影响。对有限或无限报告都只涉及 $f$ 的有限支撑。也可条件于其余报告直接计算。中心化后
$$
      \log\mathbb E[e^{zT(f)}\mid Y]
                    =z^2\int_0^1(1-v)V_f(Y-vzf)\,dv .
$$
把高斯噪声平移 $-vzf$ 所生报告密度比的二次矩至多 $\exp(z^2\sum_i f_i^2)$，由先在带真实场的生成律上计算、再条件平均得出。于是 (4) 在这些平移下于 $L^1$ 一致成立，证明 (1)。同法有
$$
                 S(f;Y+u f)-S(f;Y)
                      =u\sum_i f_i^2-u\int_0^1V_f(Y+vu f)\,dv ,
$$
从而固定宏观平移下，噪声估计的响应在 $L^1$ 中趋于 $u(1-c(\lambda))\|f\|_2^2$，偏差趋零。

对有限组报告，沿 $c(\lambda)\to c$ 用线性组合和条件矩母函数得到 $T$ 的条件弱收敛，极限与一切由报告产生的紧变量独立。可先沿任意子列再取一列，让可数个有理测试系数和实有理 $z$ 的 (1) 同时几乎必收敛。这给条件律紧性和每个极限的高斯识别，再回到依概率收敛。$Y(f)/\sqrt{\lambda\chi_R}$ 与磁场读数之差在均方趋零，因为 $\lambda\chi_R\to\infty$。真实 $Z$ 与磁场独立，且 $Z=S+T$。在任一联合极限中用特征函数除去 $T$ 的非零高斯因子，得 $S$ 是白噪声，方差密度 $1-c$，且与磁场独立。

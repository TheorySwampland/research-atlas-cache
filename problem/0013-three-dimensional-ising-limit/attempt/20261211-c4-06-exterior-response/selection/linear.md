# 后验与线性预测的算子比较

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。沿用[薄表 (1)](thin.md)的真实报告与记号，$\psi=\sqrt{\eta\log(e/\eta)}$。该页只用每档预算，以下另记整行预算为 $\chi$。本页不要求初始二点矩阵的逆有任何非对角符号，也不要求点集规则。得到一条任意有限点表的算子估计，以及 t16v [数字表后验行和][row]中对数余项的一项幂次替换。

## 主估计

只取正精度站，写 $T=\operatorname{diag}(t_i)$，$G$ 为这些站上的原零场二点，$\chi=\max_i\sum_j G_{ij}t_j$。$T$ 内积记为 $\langle f,g\rangle_T=f^\mathsf T T g$。在[真实报告路径](generator.md)上，时刻 $s$ 的后验协方差和磁荷一阶导记为 $C_s,b_s$。引入核在 $T$ 内积下的作用

$$
   K=GT,\qquad X_s=C_s T,\qquad
   A_s=K(I+sK)^{-1},\qquad a_s=(I+sK)^{-1}\mathbf1.
$$

$A_s$ 是用全部报告作最佳线性预测后的残差协方差再乘 $T$。只须把报告写成 $\sqrt s T^{1/2}\sigma+N$ 并用线性回归。$X_s,A_s$ 自伴半正定，$K$ 的范数至多 $\chi$。

对任一确定向量 $f$ 与 $0\le s\le1$ 有

$$
 \boxed{\begin{aligned}
 E\|(X_s-A_s)f\|_T^2&\le C s\psi^2\chi^3\|f\|_T^2,\\
 0\preceq A_s-E X_s&\preceq C s^2\psi^2\chi^3 I,\\
 E\|b_s-a_s\|_T^2&\le C s\psi^2\chi(1+s\chi)^2\|\mathbf1\|_T^2,\\
 \|E b_s-a_s\|_T&\le C s^2\psi^2\chi^2(1+s\chi)\|\mathbf1\|_T .
 \end{aligned}}                                                     \tag{1}
$$

常数不依赖总点数、总精度或 $\chi$。首式在均方内对每个确定输入成立，未把算子范数的上确界移到期望以内。

另有逐点的结论。若 $\chi\le L<\infty$ 固定，$\eta$ 对 $L$ 充分小，则对任意固定 $p\ge2$，

$$
 \begin{aligned}
  \max_{i,j}\frac{\|(X_s-A_s)_{ij}\|_p}{G_{ij}t_j}
      +\max_i\|(b_s-a_s)_i\|_p&\le C_{p,L}\psi,\\
  \max_{i,j}\frac{|(E X_s-A_s)_{ij}|}{G_{ij}t_j}
      +\max_i|(E b_s-a_s)_i|&\le C_L\psi^2 .
 \end{aligned}                                                       \tag{2}
$$

(2) 的常数允许随 $L$ 增长。特别有 $(A_s)_{ij}\ge-C_L\psi^2 G_{ij}t_j$ 及 $-C_L\psi^2\le(a_s)_i\le1+C_L\psi^2$。这是加观测后的线性预测估计，并未把一般的有限图逆二点判为 M 矩阵。

## 漂移和噪声

由[生成元 (2)](generator.md)有

$$
 \begin{aligned}
 dX_r&=dM_r-X_r^2\,dr,\qquad
              (dM_r)_{ij}=t_j\sum_l\sqrt{t_l}\,C_{ijl}(h_r)dI_l(r),\\
 db_r&=dN_r-X_r b_r\,dr,\qquad
              (dN_r)_i=\sum_l\sqrt{t_l}\,B_{il}(h_r)dI_l(r).
 \end{aligned}                                                       \tag{3}
$$

用 $M_l',N_l'$ 表对应的第 $l$ 个创新系数。每个中间时刻等于精度 $rt_j$ 的一次真实观测，故薄表的同一 $\psi$ 有效。由该页 (1) 和[生成元 (3)](generator.md)中增加一个标号的比较，

$$
        \|C_{ijl}(h_r)\|_p\le C_p\psi G_{ij}(g_{il}+g_{jl}),
            \qquad \|B_{il}(h_r)\|_p\le C_p\psi g_{il}.
$$

于是对确定向量 $v$，

$$
 \begin{aligned}
 \left(\sum_l E|(M_l'v)_i|^2\right)^{1/2}
          &\le C\psi\sqrt\chi\,(K|v|)_i,\\
          \sum_l E|(N_l')_i|^2&\le C\psi^2\chi .
 \end{aligned}                                                       \tag{4}
$$

第一式先按 $j$ 作 Minkowski，再用 $g_{il}^2\le C G_{il}$。在 $i$ 上按 $T$ 加权得 $\sum_l E\|M_l'v\|_T^2\le C\psi^2\chi^3\|v\|_T^2$。

## 去掉一侧漂移

记 $D_r=X_r-A_r$。因 $A_r'=-A_r^2$，

$$
                    dD_r=dM_r-X_r D_r\,dr-D_r A_r\,dr .
$$

固定终时 $s$，取 $v_r=(I+rK)(I+sK)^{-1}f$，有 $v_r'=A_r v_r$、$\|v_r\|_T\le\|f\|_T$，$v_s=f$。故

$$
               d(D_r v_r)=dM_r v_r-X_r D_r v_r\,dr .
$$

初值零，平方范数中的剩余漂移非正。用 (4) 积分得 (1) 首式。令 $P_r=A_r-E X_r$，有

$$
         P_r'=-A_rP_r-P_r A_r+E D_r^2,\qquad P_0=0 .
$$

以 $v_r$ 从两侧配对再积分，得 (1) 第二式。正性也可由全部预测和线性预测的正交分解直接看出。

令 $e_r=b_r-a_r$，则 $de_r=dN_r-X_r e_r\,dr-D_r a_r\,dr$。取

$$
                     w_r=(r-s)a_s .
$$

由 $a_r=(I+rK)^{-1}\mathbf1$ 可核实 $w_r'-A_r w_r=a_r$，$w_s=0$。因此

$$
        d(e_r+D_r w_r)=dN_r+dM_r w_r
                                      -X_r(e_r+D_r w_r)\,dr .
$$

同样用 (4) 及 $\|w_r\|_T\le s\|\mathbf1\|_T$，得 (1) 第三式。最后

$$
         (E e_r)'=-A_r E e_r+P_r a_r-E[D_r e_r].
$$

将末项与任意确定单位向量配对，利用 $D_r$ 自伴和已证两份平方上盖，控制于 $C r\psi^2\chi^2(1+r\chi)\|\mathbf1\|_T$。第二项不超过 $C r^2\psi^2\chi^3\|\mathbf1\|_T$。因第一项耗散，积分即得 (1) 的最后一式。

## 固定行和下的逐点比较

对任一矩阵写 $|Y|_*=\max_{ij}|Y_{ij}|/(G_{ij}t_j)$。由三个站中总有一段中转距离至少为首尾距离一半，及原格滑动幂，

$$
           \sum_k t_k G_{ik}G_{kj}\le C\chi G_{ij},\qquad
                     |YZ|_*\le C\chi |Y|_*|Z|_* .                  \tag{5}
$$

另有 $\|Yv\|_\infty\le\chi|Y|_*\|v\|_\infty$。先将 $X_s,b_s$ 各自减去期望。用 (3)，鞅在每个坐标的 $p$ 阶范数分别由 $C_p\psi\sqrt\chi G_{ij}t_j$ 和 $C_p\psi\sqrt\chi$ 控制，按 (4) 的逐行证明和鞅矩界即可。漂移中心化时将乘积减去一份独立复本的乘积再条件平均，每项作一次差，另一个因子用 $0\le C_s\le G,\ 0\le b_s\le1$ 的逐项界。故若 $Z_s$ 是 (2) 第一行左侧改为各自减去期望时的值，则

$$
                   Z_s\le C_p\psi\sqrt\chi
                                 +C\chi\int_0^s Z_r\,dr .
$$

用 Gronwall 得 $Z_s\le C_{p,L}\psi$。特别是 $E X_s^2-(E X_s)^2$ 的 $|\cdot|_*$ 与 $E[X_s b_s]-(E X_s)(E b_s)$ 的上确界范数均至多 $C_L\psi^2$，按 (5) 与 Cauchy 逐项求和。

令 $Y_s=E X_s$。由 (3) 及 $A_s=Y_s+P_s$，

$$
          P_s'=-Y_s P_s-P_sY_s-P_s^2+E[(X_s-Y_s)^2] .
$$

先在 $|P_s|_*\le1$ 的区间上使用 (5)，有 $|P_s|_*\le C_L\psi^2$。取 $\eta$ 充分小，这严格小于一，由连续性延至全程。对 $E b_s-a_s$ 的方程以 $Y_s$ 作为线性项，有 $a_s'=-A_s a_s$ 且 $|A_s|_*\le2$，故先有 $\sup_s\|a_s\|_\infty\le C_L$。用刚证的 $P_s$ 及中心乘积界再作一次 Gronwall，即得均值差的 (2)。配合 $Z_s$ 得第一式。

## 临界数字表的幂次余项

固定 [t16v 的数字表][digit]，层数 $n$，点数 $M$，统一精度 $t\in(0,t_0]$。和该端[行和稿][row]相同，允许先以 $e^{b'H}$ 倾斜，$|b'|\le1$，$H$ 为该稿固定的体窗。记 $C$ 为所有报告后的后验协方差。则

$$
     \boxed{\quad
       0\le1-\frac tM E\sum_{i,j} C_{ij}
               \le C_H\left[\frac1{1+(n+1)t}
                              +(t\log(e/t))^{1/5}\right] .
     \quad}                                                         \tag{6}
$$

若无初始倾斜，后一幂可取 $1/4$。本页只用该端的数字表计数、初始行和方差和[行和稿 (7)][row]的逐样本比较，不使用其三阶递推。

先对一个完整 $m$ 层块，只读本块报告，零场先验。$T=tI$，$\chi\asymp t(m+1)$，$\eta\le Ct$。以 $v$ 为 $T$ 内积中的归一常向量，$\bar\chi=\langle v,Kv\rangle_T$。数字表 (3) 给

$$
      \bar\chi\asymp\chi,\qquad
               \|(K-\bar\chi)v\|_T^2\le C t^2(m+1).
$$

所以

$$
  1-\langle v,A_1v\rangle_T
         =\langle v,(I+K)^{-1}v\rangle_T\le C/(1+\chi).
$$

事实上当 $\chi\ge1$ 时，$K<\bar\chi/2$ 的谱质量至多 $C/(m+1)$，其余谱上直接用上界，$\chi<1$ 时显然。由 (1) 首式，将 $A_1$ 换成零场后验 $X_1$，在平方均值中取根的误差至多 $C\psi\chi^{3/2}$。报告律改成带体窗倾斜时，仍在同一报告值上代入**零场**后验函数。该报告密度比有一致二次矩，由先验倾斜的 Wick 上盖和边际条件期望得出。因此均值误差仍至多 $C_H\psi\chi^{3/2}$。无体窗时可直接用 (1) 第二式的 $C\psi^2\chi^3$。

把整张表分成这样的完整块。由正关联，计算总和下盖时可略去跨块项。应用[行和稿 (7)][row]，在每块内把全后验换成只读本块报告的零场后验，逐项误差至多 $C_H g_{r_m}g_{ij}$，$r_m$ 为所在层的块宽。按数字表逐档计数，$g_{r_m}\sum_j g_{ij}\le C$，故归一损失至多 $C_H t$。这个步骤先处理所有真实体窗和块外报告，只对未倾斜的块函数使用 (1)。

现在令 $q=t\log(e/t)$，取 $m=\min(n,\lfloor t^{-1}q^{-1/5}\rfloor)$。则 $\psi\chi^{3/2}\le Cq^{1/5}$，且 $(1+\chi)^{-1}\le C[(1+(n+1)t)^{-1}+q^{1/5}]$。无体窗时把 $1/5$ 换成 $1/4$ 并用 $\psi^2\chi^3$ 即可。左侧非负只需用报告和本身估计自旋总和。这证明 (6)。

## 适用边界与版本

幂次余项使 (6) 对数时间积分的尾部更小。它未给出在任意多次失配辨认后仍有统一正同翻比例，也未推出 Comparator C。[薄表](thin.md)与 t16v 数字表、行和稿的 Git blob 前缀依次为 `39e25a69e860`、`a109deafa89b`、`de394c8d2a50`。写作时 atlas 缓存 HEAD 为 `8ed0a3d593c03c50d44bcd0a1f866ed09cefbf01`。

[digit]: ../../20261211-tangent-uniqueness/transport/bridge/digit.md
[row]: ../../20261211-tangent-uniqueness/transport/bridge/row.md

# 逆二点序、任意线性预测与正谱的位置

ising-04，Lacia。先给出有限图的结论，再用[键镜上的正星表](plane.md)。候选输入为[鬼点逆矩阵序 (1)–(2)](../riccati.md#有限图的单侧矩阵序)、[平面两标号](sheet.md)及其所列同题前提。这里密度可以取 $H$ 的一个固定小正幂。原格上的异常方差若存在，几乎全部落在一个明确的对数谱位置，也能在每处任选中心或远窗来线性恢复。

## 有限图的所有非正方向

设零场有限铁磁图加新键，记总增量为 $\tfrac12\sigma^{\mathsf T}J\sigma$，$J$ 实对称、无对角、逐项非负。取一张包含全部新键端点的有限站表。$C_0,C$ 分别是加键前、后在这张表上的二点矩阵。置
$$
             A=C^{1/2}J C^{1/2},\qquad
        Y=f^{\mathsf T}\sigma,\qquad v=C^{1/2}f .
$$
则
$$
 \boxed{\qquad
    C^{-1}+J\succeq C_0^{-1},\qquad \mathbf1+A\succ0,\qquad
        v^{\mathsf T}(\mathbf1+A)^{-1}v\le f^{\mathsf T}C_0 f .
       \qquad}                                                      \tag{1}
$$
确实沿正键插值，根据[有限图 Riccati 式](../riccati.md#有限图的单侧矩阵序)有 $C_s'\preceq C_s J C_s$。该式压到所取站表仍然成立，因为 $J$ 只支在其中。再取逆积分，即得 (1)。有限扰动的无限体积自由耗尽亦成立，因固定站表的矩阵元收敛，所有图样的正概率保证极限正定。

任取一份线性观测，系数张成子空间 $\mathcal H$。记
$$
      \mathcal E_C(f,\mathcal H)
        =\inf_{h\in\mathcal H}(f-h)^{\mathsf T}C(f-h).
$$
若 $J$ 在 $\mathcal H^\perp$ 上为非正二次型，正交补按普通坐标内积取，则
$$
 \boxed{\quad
    \mathcal E_C(f,\mathcal H)
       \le\mathcal E_{C_0}(f,\mathcal H)
       \le f^{\mathsf T}C_0 f .
       \quad}                                                       \tag{2}
$$
事实上
$$
       \mathcal E_C(f,\mathcal H)
        =\sup_{x\in\mathcal H^\perp}
                 [2 f^{\mathsf T}x-x^{\mathsf T}C^{-1}x] .
$$
可直接代入 (1)。这项结论针对最优线性预测的剩余，包括任意有号 $f$。

允许观测改变时还可精确求值。定义 $\mathcal C_A=\{u:u^{\mathsf T}A u\le0\}$，不必凸。则
$$
    \inf_{\mathcal H:\ J|_{\mathcal H^\perp}\preceq0}
        \big[f^{\mathsf T}C f-\mathcal E_C(f,\mathcal H)\big]
                      =\operatorname{dist}(v,\mathcal C_A)^2 .
                                                                    \tag{3}
$$
因为令 $x=C^{1/2}u$，上式所用的各个允许子空间的并恰为 $\mathcal C_A$，每条非正射线连同其反向都是一种选择。配方即得。故最大的可留剩余由一个二次型锥给出。式 (2) 迫使该锥在 $v$ 上的最优投影平方不超过旧方差。

若新键为一组星，令 $s_i$ 为星心自旋的坐标列，$a_i$ 为本处远窗的非负系数列，
$$
             J=\sum_i(s_i a_i^{\mathsf T}+a_i s_i^{\mathsf T}).
$$
每处任选 $s_i$ 或 $a_i$ 作观测，所得 $\mathcal H$ 均满足 (2)。亦可任取矩阵 $B$，$B+B^{\mathsf T}\succeq0$，观察所有
$$
                   a_i+\sum_j B_{ij}s_j .
$$
因在相应的正交补上 $x^{\mathsf T}Jx=-z^{\mathsf T}(B+B^{\mathsf T})z$，$z_i=s_i^{\mathsf T}x$。这允许在不同局部半径之间混合观测，不要求 $B$ 逐项非负。

## 平面密度的小幂放大

沿用[平面稿](plane.md#在两半格分别加星)的全部几何，固定充分小的 $\delta>0$，只把表宽和公共强度改为
$$
        n=\lfloor H^{\delta/2}/c_H\rfloor,\qquad N=n^2,\qquad
                 t=1/(N c_H),\qquad N c_H^2\sim H^\delta .
$$
这里 $H=\lceil e^S\rceil$，$R\le S$。以下只用该稿的二次矩，不直接引用固定密度下的噪声公式。

核对[稀疏平面稿](sheet.md)的范围。取那里 (3) 的 $\eta>0$，再取
$$
             0<\delta<\min(\eta/8,(1-b)/2).
$$
此时 $D\asymp H/n\ge cH^{1-b-\delta/2}$，故初始小胞相对于间距仍指数小。该稿 [式 (6)](sheet.md#全程小量与两标号) 中的内部损失指数另记为 $\delta'<\eta/16$。只需在未标号量的第二行另乘 $H^\delta$，因为 $(H/D)^2 g_H^2\le C H^\delta$，所得上盖仍趋零。其余标号估计和 Cauchy 差仍然指数小。故[平面稿 (1)–(5)](plane.md#方差与分离)继续成立。特别
$$
           f^{\mathsf T} C f=E_*Y^2
                   \longrightarrow a_0^2\mathcal K_X(w),\qquad
           f^{\mathsf T} C_0 f=E Y^2\le C H^{-\delta}.              \tag{4}
$$
后式可直接验证。对角至多 $4Nt^2$。原格异站一格差在两个互离缓冲分别用[梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)，距离 $d$ 的二点至多 $C g_d^2/d^2$。$g_d^2\le C d^{-2a}$，$2+2a>2$，故平面行和一致有界。

在此表上任何上述非正方向的观测都能在均方误差 $C H^{-\delta}$ 内恢复 $Y$。特别可以只读全部远窗，或在每处各自选择星心或远窗。这里允许利用全表协方差选择最优线性系数，不是逐处求预测后直接相加。将表限制在任一子区域求同样的一格差，(2) 仍可用，但观测须覆盖所有新增星。

## 谱位置

记 $\mathfrak m$ 为 $A$ 在 $v$ 上的谱测度，总质量为改图方差。对任意 $0<\varepsilon<\delta$，
$$
 \boxed{\qquad
         \mathfrak m((-1,H^{\delta-\varepsilon}])
                                   \le C H^{-\varepsilon},\qquad
              \|A\|\le C S^{C'} H^\delta .
         \qquad}                                                    \tag{5}
$$
第一项直接来自 (1) 的 $\int(1+x)^{-1}d\mathfrak m(x)$ 和 (4)。第二项令 $P,Q$ 分别以所有 $s_i,a_i$ 为列。由
$$
               \|A\|\le2\|P^{\mathsf T} C P\|^{1/2}
                            \|Q^{\mathsf T} C Q\|^{1/2}
$$
只需检查两张压缩的绝对行和。每处读数的绝对值至多 $C S^b$，一次远磁荷至多 $S$ 的固定幂，因支撑半宽至多 $3S^2$。在异处按[平面投影 (2)](sheet.md#陈述)处理相应 $F_i$ 乘读数的奇插入，绝对二点至多 $C S^{C'}g_d^2$。同处直接用最大值。$2b<2$ 保证 $\sum_{j\ne i}g_{d(i,j)}^2\le C N g_H^2$，得 (5)。

因此上述星图的真实高谱投影量满足
$$
    \mathfrak m([H^{\delta-\varepsilon},H^{\delta+\varepsilon}])
                  \longrightarrow a_0^2\mathcal K_X(w) .             \tag{6}
$$
若 C 失败，在某列上总质量有严格正下盖，全部非消失部分位于对数位置 $\delta$。若能在这一固定宽度的谱带上对全部 $S\ge R^2$ 证明 $o(1)$，由[平面判据 (2)](plane.md#方差与分离)即可得到完整 C。

**缺口。** 逆序 (1) 只压低小谱量，未压低 (6) 中的正谱。由 (2) 得到的强预测也不意味着预测本身小。在第二类改用不同星强度时，(1)–(5) 的相同上盖全部保留，而在 $R=S$ 时 (6) 的极限就可非零，见[正星稿的校准检验](dimer.md#逆矩阵序的位置)。

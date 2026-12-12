# 双曲面上只看圆盘的排序上界

ising-c4-02，Lacia。承接 [截锥排序](../sort.md)。本页是有限矩阵与双曲几何的独立引理。对每份调节先让辅助旋转副本数趋于无穷，结论控制任一**固定有限组**交并操作。后续的模图极限只需对这组做，见 [接入](limit.md)。

## 假设

在双曲平面 $\mathbb H^2$ 取随机局部有限点集，每个点有有限矩阵因子，任意有限组有相容联合态。允许把一个额外的理论标签作为抽样的一部分。记 $S(A)$ 为给定这份抽样后，区域 $A$ 中各因子的边际熵。需要两件事。

* 在任何相对紧集内，所有点的矩阵阶数的对数之和有有限期望。
* 圆盘的期望熵只依赖双曲半径。所用有限表的交并熵在绕选定中心 $o$ 转动后期望不变。若整份带态抽样在双曲等距变换下不变，且期望对数阶数强度为面积的有限倍，则这些条件成立。以下为方便直接取这种不变情形。

面积除 $2\pi$ 作坐标 $z=\cosh r-1$，记半径 $r$ 的圆盘期望熵为 $s(z)$。有 $s(0)=0$ 且 $s$ 为 Lipschitz 函数，用嵌套圆盘的对称差内各矩阵阶数的对数之和上界熵差即可。所有公式对固定调节成立，Lipschitz 常数允许随调节发散。

## 结论

任取 $k$ 枚含 $o$ 为内点的开圆盘 $D_i$，半径为 $r_i$，圆心距 $o$ 为 $\beta_i<r_i$。用 $m\in S^1$ 表方向，$\rho_i(m)$ 为沿该方向到 $D_i$ 边界的距离。令
$$
 z_i=\cosh r_i-1,\qquad Z_i(m)=\cosh\rho_i(m)-1,
 \qquad J_i=s(z_i)-\int s(Z_i(m))\,dm
$$
其中 $dm$ 是均匀概率。$dA=\sinh r\,dr\,d\theta$ 给 $\int Z_i\,dm=z_i$。

设 $\mathcal N$ 是任意固定有限次交换，即把当前表中一对集合 $A,B$ 换成 $A\cap B,A\cup B$，其余不动。输出 $E_1,\dots,E_k$ 不必已经排好序。则
$$
  \boxed{\displaystyle
 0\le \mathbb E\!\left[\sum_i S(D_i)-\sum_i S(E_i)\right]
                        \le\sum_i J_i .}                             \tag{1}
$$
特别 $k=1$ 时 $J_i\ge0$。$s$ 在整个正半轴上凹。

**证明。** 下界是强次可加性，每次交换减去一份条件互信息。对上界，取 $N$ 份整组的独立均匀旋转，彼此共用**同一份点集和量子态**。先在每组内执行原 $\mathcal N$，再将全部 $Nk$ 个集合用普通交并网络排序。对任意固定抽样，总熵继续非增。期望的第一阶段损失恰为 (1) 中间项的 $N$ 倍。

第二阶段终点只取决于每一点落在全部输入中的频率 $\widehat p_N(x)$。最后 $Nk$ 个熵的平均恰为
$$
                   \int_0^1 S(\{x:\widehat p_N(x)>u\})\,du .        \tag{2}
$$
给定抽样，所需点数有限。大数定律使所有频率趋于
$$
 p(x)=\frac1k\sum_i \Pr_m(Z_i(m)>\cosh d(o,x)-1).
$$
除有限个阈值 $u$，(2) 被积式最终取相同因子组，故受积区域的对数阶数和支配，可先送 $N\to\infty$ 再取期望。$p$ 为径向非增，故 $\{p>u\}$ 是一枚圆盘，边界内外是否含入不影响期望。若 $u$ 均匀，其面积坐标服从均匀选 $i$ 后取 $Z_i(m)$ 的分布，这是分位数公式。于是 (2) 在极限中的期望为 $\sum_i\int s(Z_i(m))dm/k$。用两阶段总损失支配第一阶段即得 (1)。这里辅助旋转的两个作用是严格保留指定的交换损失和使最后的熵只看常半径盘。

固定 $r>0$，取一枚移动中心的盘，令 $m$ 与移动方向的夹角为 $\theta$。边界满足
$$
            \cosh\beta\cosh\rho-\sinh\beta\sinh\rho\cos\theta
                         =\cosh r .
$$
故 $\rho=r+\beta\cos\theta+O_r(\beta^2)$，$Z-z=\beta\sinh r\cos\theta+O_r(\beta^2)$，在小 $\beta$ 下一致。给定 $z$，如果 $s-\varphi$ 在 $z$ 局部取最小，$\varphi$ 二次连续可微，则
$$
        \varphi(z)\ge\int\varphi(Z)\,dm .
$$
取小 $\beta$，用均值精确抵消一次项、方差 $\beta^2\sinh^2r/2+O_r(\beta^3)$，有 $\varphi''(z)\le0$。若 $s$ 在某弦内低于弦，在弦线中加入充分小的正倍 $(x-a)(x-b)$，$a,b$ 是两端横坐标，差就会在内部有局部最小，矛盾。凹性得证。

## 对数总量

固定 $\beta>0$。双曲三角不等式给，在充分大的 $z$ 上有 $c_\beta z\le Z\le C_\beta z$。写 $\nu=-s''$，是非负 Radon 测度。对 $z$ 为面积坐标的单盘，记相应的 $J_\beta(z)$。用 $\int Z=z$ 以及凹函数的折线积分表达，得
$$
 J_\beta(z)
 =\int \left(\mathbb E[(Z-v)_+]-(z-v)_+\right)\nu(dv)
 \le C_\beta z\,\nu([c_\beta z,C_\beta z]).                         \tag{3}
$$
还有 $c'_\beta z\,\nu([(1-\gamma_\beta)z,(1+\gamma_\beta)z])\le J_\beta(z)$，其中 $c'_\beta,\gamma_\beta>0$。事实上 $Z/z$ 一致趋于 $(\cosh\beta-\sinh\beta\cos\theta)^{-1}$，在一的两侧各有统一正质量，(3) 的核在指定区间内有正倍 $z$ 的下盖。

对 $z\in[z_0,L]$ 积分并交换次序，得到
$$
 \int_{z_0}^L J_\beta(z)\frac{dz}z
 \le C'_\beta\int_{(0,C_\beta L]} v\,\nu(dv)
 = C'_\beta\left(s(C_\beta L)-C_\beta L\,s'_+(C_\beta L)\right).
                                                                    \tag{4}
$$
所以若 $s(z)=a z+o(\log z)$，则所有固定有限组的第一阶段平均损失在大尺度的对数平均趋零。确实凹性给 $a=\lim s'_+$。反过来，若单盘的 $J_\beta$ 有正的对数平均下限，则 $s(z)-az\gtrsim\log z$。单有 $s(z)=O(z)$ 不排除这种增长。

## 多个调节

设每个 $j$ 取一份抽样和 $L_j\to\infty$。对于所有同数量级的盘（固定有限倍），若
$$
       \int_{[c\sqrt{L_j},\,C L_j]} v\,\nu_j(dv)=o(\log L_j)
                  \quad\text{对每个固定 }0<c<C,                    \tag{5}
$$
则 (3)–(4) 只在 $[\sqrt{L_j},L_j]$ 上使用，仍保证可在这个窗口选同一个面积尺度，使指定有限表的总损失趋零。允许 $z_i$ 是主面积参数 $z$ 的固定光滑递增函数，只需 $z_i\asymp z$ 且 $d\log z_i/d\log z$ 一致有正下界。对可数多个固定表，先包住有限前缀，再按慢对角选取。该版本不要求控制 $z\ll\sqrt L$ 上的曲率，也不要求先固定调节再选一条无限远列。

# 两个独立平移给出一次阶的正负指标

ising-max-07，Lacia。题定三维最近邻单位键、精确临界、零场、无限体积自由态。固定任意实际切线 $X$。承接[相反光荷 (1)–(4)](commutator.md)（13a1d511）和[单轴计数 (1)–(5)](index.md)（a3ed3c5c），含该两稿的候选前提。继续用 $4ab=k^2+M^2$。用 08 [单磁压力 (1)](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)（b280a038）的内部型 $\mathcal J$。外部坐标与 08 相差 $\sqrt2$，下文直接核系数。没有把 08 的法向二阶式计作本端新结果。

## 门槛

保持前稿的 $\mathcal D_\lambda$ 与 $N_X^\pm(\lambda,\epsilon)$，即在**全部**光荷分别不超过 $\lambda$ 的单磁波上计 $\Im\langle Q_+v,Q_-v\rangle$ 的正负指标。若该切线上线段双原函数 $P_X(r,w)$ 不恒零，则有 $c,\epsilon>0$，使
$$
     \boxed{\qquad \min_{\pm}N_X^\pm(\lambda,\epsilon)
                      \ge c\lambda\qquad(\lambda\gg_X1).\qquad}      \tag{1}
$$
每个所选子空间仍有每阶物理能量的统一算子上盖。这把前稿的平方根阶提高到一次阶。还可在固定的紧动量窗内实现至任意负幂误差。若 C 失败，按前稿有一枚满足斜率检验的 $X$ 适用。若 C 成立则每个 $X$ 有尺度律，前稿末节给两个数全零。故检验所选切线族上每个 $\epsilon>0$ 的 $\liminf_{\lambda\to\infty}\lambda^{-1}N_X^+(\lambda,\epsilon)=0$ 就足够。没有证明该小量。

## 共同横移后再移动一条零轴

保持 $A=Q_+$，$B=Q_-$，$S=A+B$，$P_x=b-a$，$P_y=-k$，推进为 $K$，$C[v]=\Im\langle Av,Bv\rangle$。只在单磁光滑紧动量波上运算，取支撑离开能量零点，允许质量到零，磁振幅在 $(a,b,k)$ 上光滑。此类波在[前稿 (2)](index.md#把磁点放进真谱带)的各次平移和两荷图中。用紧支光滑延拓到三个独立类时动量坐标，再代平方根变量的平方即可。以下方括号按型移到两槽。由前稿 (4)，写 $C_2$ 为 $C[e^{iyP_y}v]$ 的二次系数，则
$$
 \begin{aligned}
       C_2&=\tfrac i2[S,P_x]-K,\\
       D&=\left.\partial_s C_2[e^{isa}\,\cdot\,]\right|_0
         =i[C_2,a]=a+\tfrac12[[A,a],a].
 \end{aligned}                                                       \tag{2}
$$
确实 $i[K,a]=-a$，$A$ 与 $b$ 对易，$B$ 与 $a$ 对易，且 $a,b$ 对易。等式也可在有平移参数的原配对上直接求导，不需 $Av$ 属于 $a$ 域。

在外部 $b,k$ 表示，令 $v_{b,k}$ 为内部向量。对 $b$ 支在正紧段的上述波，有
$$
 \boxed{\begin{aligned}
    D[v]&=\int \frac{db\,dk}{b}\,
                 \frac{\mathcal J(v_{b,k},v_{b,k})}{32b},\\
    \mathcal J(z,z)
       &=2\Re\langle\Lambda M^4 z,\Lambda z\rangle
                     -2\|\Lambda M^2z\|^2+8\|Mz\|^2.
 \end{aligned}}                                                      \tag{3}
$$
事实上 $A=b(-\partial_k^2+\Lambda^2)$，$a=(k^2+M^2)/(4b)$。横向二阶微分与 $k^2$ 的双交换子为 $-8k^2$，乘 $1/(32b)$ 正好消去 (2) 的 $a$ 中的第一项。其余即为 (3)。这是 08 [零面压力 (2)](../../20261211-ising-c4-08-even-spectrum/charge/flux.md)（24e3a12d）的内部型，本文从两荷的弱交换子取三次平移差直接恢复。要解释为有序极限中的应力迹，仍需 08 的实时间输入。

若 $P_X$ 不恒零，可取实光滑紧支 $f(m)=f_0(m^2)$ 使 $\mathcal J(J_X f,J_X f)\ne0$，$J_X$ 是内部磁嵌入。否则极化并按[单磁图 (3)](../../20261211-conformal-locality/light/scalar.md)之后的连续性送到热窗 $u_s(m)=e^{-sm^2}$。取
$$
          d(s,t)=\langle u_s',u_t'\rangle_{\rho_X}
                  -\langle\Lambda J_X u_s,\Lambda J_X u_t\rangle .
$$
有 $0=\mathcal J(J_Xu_s,J_Xu_t)=-(\partial_s-\partial_t)^2d(s,t)$，这是因为在参考导数型上取相同的双差给 $-8\langle m u_s,m u_t\rangle$。故 $d$ 在 $s+t$ 固定时仿射，且两端极限均为零，由热窗图上盖即得。这与[单条线段 (1)](../../20261211-conformal-locality/light/single.md)及 $P_X$ 不恒零矛盾。下文记 $\eta=\operatorname{sign}\mathcal J(J_X f,J_X f)$。

## 在同一动量窗内排两维格点

取光滑紧支实函数 $g(b,k)$，支在 $b>0$，在某个正面积矩形内等于一。记 $w_{b,k}=g(b,k)J_X f$。选常数步长 $L>0$ 使该矩形包含边长 $2\pi/L$ 的正方形。对 $R\to\infty$，令 $n=\lfloor R/L\rfloor$，$z=(z_{jl})_{1\le j,l\le n}$，置
$$
           Vz=\sum_{j,l} z_{jl}e^{iL(jb+l P_y)}w .
$$
则常数与 $R$ 无关地有
$$
           \|Vz\|\asymp\|z\|,\qquad
                \eta D[Vz]\ge c_1\|z\|^2.                            \tag{4}
$$
前者用 $|g|^2/b$，后者用 $|g|^2/b^2$，将两权分别按正方格折回，每份都有共同的正下界和有限上界。不可将 $D$ 换成 $C_2$ 后仍声称两变量均为乘法。

令 $W_\pm=(1\pm ia)V$，固定的实常数一取当前物理单位。由导数的极化和精确二次多项式，
$$
 \begin{aligned}
     2D[Vz]&= C_2[W_+ z]-C_2[W_- z],\\
     2R^2 C_2[W_\pm z]
        &= C[T_R W_\pm z]+C[T_{-R}W_\pm z]-2C[W_\pm z],
                  \qquad T_y=e^{iyP_y}.
 \end{aligned}                                                       \tag{5}
$$
这六份实际波有共同的紧能带，且每个映射都保留固定上下范数界。尤其乘 $1\pm ia$ 不会在 $a=0$ 降低向量的范数。

按前稿 (3) 将每份每列换为 $\mathcal D_{C_0R^2}$ 的单磁波。唯一增加的是调制相位中另有 $Lj b$，仍为 $R$ 倍有界系数二次式，故三份平方根变量的相同非驻相估计给所有阶负幂精度。总列数 $O(R^2)$，两份光荷在换后每列上的范数 $O(R^2)$，所以 (5) 合并后的矩阵误差为 $o(R^2)$。映射的上下范数界不变，能带外的每阶物理能量图误差也为任意负幂。

因此六份 $\pm C$ 的加权和以 $c_2 R^2$ 下盖系数空间的单位阵，权重的绝对值和为八。若每份大于等于 $c_2 R^2/16$ 的谱子空间都小于 $n^2/6$ 维，六份低谱空间便有共同非零向量，矛盾。取相应像空间和 $R=\sqrt{\lambda/C_0}$ 即得一个符号的 (1)，反射 $x$ 给另一符号。正负两个空间不必预设正交。

本证明只计入在单磁子空间中的输入。两份输出取全重数。若 (1) 所列的增长可以被排除，则[斜率回归](../exterior/normal.md)排除非固定切线，[共轭稿](../sphere/conjugacy.md)排除固定点之间的慢漂移。仍须依这些候选稿的前提，不从一枚尺度律见证直接推出完整 C。

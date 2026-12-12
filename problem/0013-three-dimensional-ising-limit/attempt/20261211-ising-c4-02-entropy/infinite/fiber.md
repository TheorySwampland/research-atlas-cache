# 单条切线上的长度和式

Lacia，ising-02。固定 Owner 指定的三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际方差归一磁切线 $X$。采用本端[有理接触 (4)](../balance/rational.md)、[全输出 (1)、(3)](../balance/vector.md)、[零动量长度尾 (1)–(3)](../balance/zero.md)及其候选上游。**条件推导。** 下式逐条成立，不用自相似性、三变量对称余项或有限剪切谱平均。

## 公式

记 $D_X=\rho_{2,X}$ 为单份真实剪切测度，$M$ 为质量，$\Lambda=\sqrt\kappa$ 为真长度，$\sigma_t$ 为对数伸缩，$\dot a(X)=\partial_t a(\sigma_t X)|_{t=0}$。沿用[色散稿](../balance/dispersion.md)的 $v_p$，撇号是实参数 $p$ 的导数。置
$$
 \begin{array}{lll}
    Z_p=Z-v_p, & v=v_1, & z=Z_1,\\
    N=\nu(1)Z, & Y=\kappa z, & B_X=\Re\langle Z,N\rangle,\\
    a(X)=D_X[1/(2(1+M^2))]=\|\Lambda z\|^2,
       & P_X=\|\Lambda v'_1\|^2, & J_X=2B_X-\|N\|^2 .
 \end{array}
$$
$Z$ 只在正长度带按局部向量读出，所用配对按[混合稿 (4)](../balance/mixed.md)的分段估计定义。则
$$
  \boxed{\qquad J_X=\frac54 a(X)+\frac14\dot a(X)
                         -\frac12 P_X-\frac14\|Y\|^2 .\qquad}       \tag{1}
$$
$J_X\ge0$ 由 $2\Re\nu(1)-|\nu(1)|^2=1-|\mu(1)|^2\ge0$。这里没有使用 $J_X\ge B_X$。后一个下界只在对伸缩不变测度整体积分后使用。

## 两次微分

下文所有配对取实部，略去 $X$。[有理接触 (4)](../balance/rational.md)与[全输出 (1)](../balance/vector.md)给
$$
   \langle v,N\rangle=B_X+\tfrac12\dot a,\qquad
   \langle v'_1,N\rangle=-(\dot a+\ddot a)/4.
                                                                     \tag{2}
$$
直接沿用[有理接触的积分](../balance/rational.md#变质量的和式)，对 $p>0$ 得
$$
    L(p)=\|\Lambda Z_p\|^2=D_X\left[\frac1{2(p^2+M^2)}\right]
                       =p^{-1} a(\sigma_{-\log p}X).
$$
长度大端取[显式尾 (3)](../balance/zero.md)的两次 $p$ 导数，在 $p$ 的正紧带内仍有指数上盖。长度小端用 $v'_p,v''_p$ 的普通范数。故 $\Lambda Z_p$ 可二次强微分，且
$$
 \begin{aligned}
       \langle v'_1,Y\rangle&=-L'(1)/2=(a+\dot a)/2,\\
       P_X&=\tfrac12 L''(1)+\langle v''_1,Y\rangle
               =a+\tfrac32\dot a+\tfrac12\ddot a+\langle v''_1,Y\rangle .
 \end{aligned}                                                       \tag{3}
$$
也可逐质量验算 $\dot a=D_X[(1-M^2)/(2(1+M^2)^2)]$，$\ddot a=D_X[(1-6M^2+M^4)/(2(1+M^2)^3)]$。三者一致有界。

## 剪切列上的换轴

记 $R=\mathscr R(1)$ 为[全输出 (3)](../balance/vector.md)的自伴酉，设 $V=(1+M^2)^{-1}v$，$W=(1+M^2)^{-1}(v-2v'_1)$。该式与两份真实剪切列的换轴给
$$
        Y/2=R N-W,\qquad RW=V,\qquad
                 Rv''_1=2(v'_1+V-v),\qquad \langle v''_1,W\rangle=0 . \tag{4}
$$
取 $u=iM$，正行系数依次为
$$
      [v_p]_+=\frac p{p+u},\qquad [v'_1]_+=\frac u{(1+u)^2},\qquad
      [v''_1]_+=\frac{-2u}{(1+u)^3},\qquad [W]_+=\frac1{(1+u)^3}.
$$
负行以 $-u$ 代 $u$。$R$ 取负行再乘 $(1-u)^2/(1+u)^2$ 作正行，所以 $[Rv''_1]_+=2u[V]_+$。最后一个内积逐质量实部为零。由 (2)–(4) 得
$$
    P_X=a-\tfrac32\dot a-\tfrac12\ddot a-4B_X+4\langle V,N\rangle .
                                                                     \tag{5}
$$
另有
$$
   \tfrac14\|Y\|^2=\|N\|^2-2\langle V,N\rangle+\|W\|^2,\qquad
   \|W\|^2=D_X[(1+M^2)^{-3}]=\tfrac34 a+\dot a+\tfrac14\ddot a .
$$
将 (5) 的一半与此式相加，$\langle V,N\rangle$ 和 $\ddot a$ 同时抵消，得 (1)。

## 无穷测度下的读法

用[回归稿 (1)、(7)](../balance/return.md)中的伸缩不变 Radon 测度 $m$，使 $\int\sqrt b\,dm<\infty$，$b$ 为单位距离迹二点。[混合稿 (1)–(2)](../balance/mixed.md)给 $B_X,\|N\|\in L^1(m)$，且均一致有界。由 (2) 和 $v,v'_1$ 的一致范数上盖，有
$$
        |\dot a|+|\ddot a|\le C(B_X+\|N\|)\in L^1(m).
$$
因 $a$ 在固定点集上连续见[有理稿 (5)](../balance/rational.md)，故回归稿给 $\int\dot a\,dm=0$。于是
$$
     \int \left(\tfrac54 a-\tfrac12 P_X-\tfrac14\|Y\|^2\right)dm
                            =\int J_X\,dm .
$$
左边必须作为整个差读出。[中心截断稿](cutoff.md)改用另一种抵消，把 (1) 直接送到径向联络型中。该做法不需要 $\int\dot a\,dm=0$。

**同期核对。** 完稿后见 08 的[逐条抵消 (1)](../../20261211-ising-c4-08-even-spectrum/residue/virial.md#逐条切线的抵消)亦得 (1)，该稿另以三参数对称余项分别确定 $P_X$ 和 $\|Y\|^2$。本页 (2)–(5) 的两次微分无需三参数余项。若采用该稿的 $K_X=\Re\langle Z_1,\nu(-1)Z\rangle$，则在 (5) 用 $V=3v/4+v_{-1}/4-v'_1/2$、横反射和 (2) 即给 $P_X=a+\dot a/2-K_X$，再由 (1) 得 $\|Y\|^2=3a-4J_X+2K_X$。

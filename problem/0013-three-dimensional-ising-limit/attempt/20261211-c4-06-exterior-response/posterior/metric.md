# 两个动量导数的完整度量

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 用[动量导数稿 (1)–(10)](radial.md)、[纵向稿 (7)–(8)](longitudinal.md)、[梯形公式稿 (1)–(6)](trapezoid.md)及候选前提。与光面二阶矩的比较另用 02 端[有理和式 (4)][rational]和[完整两光线等式 (1)][vector]。固定任一枚实际切线，不假设纯幂磁谱。

写 $k=rn\ne0$，$\theta$ 为其方向角，$P_k=J_kJ_k^*$ 为实际面梯度像的投影。$D_n(k),W(k)=r^2D_n(k),\mathcal P_X(r)=\|W(k)\|^2/2,\widehat R_{ij},F$ 沿用上面各稿。$\widehat R_I=\widehat R_{11}+\widehat R_{22}$。这里在动量导数稿的迹之外读出每个分量。

## 结论

有逐动量的恒等式
$$
 \boxed{\begin{aligned}
    \|r\partial_r D_n(k)\|^2&=\|D_n(k)\|^2,\qquad
                   P_k\partial_r D_n(k)=0,\\
    \|\partial_\theta D_n(k)\|^2&=3\|D_n(k)\|^2+
                                     2r^{-2}\widehat R_I(k).
 \end{aligned}}                                                     \tag{1}
$$
两行的范数平方均与 $r$ 可比。令 $d_X(r)=\|D_n(k)\|^2$，则有与切线无关的 $\delta>0$ 使
$$
                   \left|\frac{r d_X'(r)}{d_X(r)}\right|
                                       \le 2-\delta .              \tag{2}
$$
若另用文首的 02 输入，记 $\Lambda_{\rm int}$ 为真实光面剖面的内部长度，$Z_r^{\rm int}$ 为 02 [零动量接触 (1)–(3)][zero]的 $Z_r$，则
$$
 \boxed{\begin{aligned}
    d_X(r)+\|F(k)\|^2+2r^{-2}\widehat R_I(k)
                           &=4r^2\|\Lambda_{\rm int} Z_r^{\rm int}\|^2,\\
    \|\partial_\theta D_n(k)\|^2+\|F(k)\|^2
                           &=2d_X(r)+4r^2\|\Lambda_{\rm int}Z_r^{\rm int}\|^2.
 \end{aligned}}                                                     \tag{3}
$$
这两式中的右侧用到真面和光面的两种表示。没有把 $\Lambda_{\rm int}$ 与真面的 $\Lambda_k$ 等同。

## 由三点对称性取两个不同分量

置 $h(x)=e^{-ik\cdot x}-1+i k\cdot x$，
$$
                    G_{ij}(k)=
                     (\partial_{k_i}W(k),\partial_{k_j}W(k)).
$$
内积本身为实数，因 $\partial_iW=-iP_0(x_i h(x))$，同时将 $x,y$ 反向使积分取复共轭。按[动量导数稿 (4)](radial.md)的计算，但在[仿射式 (1)][affine]两端分别放 $x_i h(x),x_j h(x)$。固定 $x$ 时，$\mathcal N(0,x,y)$ 和三边对称截断都对过 $0,x$ 的反射不变。因此在对角项中有
$$
       \frac{x_i x_j}{|x|^2}x\cdot y\,|h(x)|^2
                         \quad\longmapsto\quad x_i y_j\,|h(x)|^2
$$
而不改积分。另一对角项固定 $y$ 用同样操作。混合项不动，取实部得到
$$
             G_{ij}(k)=\tfrac12\mathrm{pv}\iint
                      x_i y_j |h(x)-h(y)|^2\mathcal N(0,x,y)
                                                       \,d^2x\,d^2y .
                                                                    \tag{4}
$$
可先在 $h$ 上作径向光滑大、小截断使两份 $x_i h$ 避开原点，再去掉三边截断，最后去掉函数截断。对固定函数截断，原仿射式在 $x=y$ 的实极化对称被积权为二次零点。靠近 $x=0$ 或 $y=0$，对角项的一次奇部按融合消去。置换以后的 (4) 可直接采用[动量导数稿的两档估计](radial.md#三点核里的同一份差)，因为 $|x_i y_j|\le|x||y|$，且小端的单次因子仍对径向首项消去。这也给出两种截断同时去掉的极限。

在 (4) 将 $|h(x)-h(y)|^2$ 展开。只含 $k\cdot(x-y)$ 的两项与该稿同理，给 $-2\widehat R_{ij}$。剩余项交换 $x,y$，将
$$
      -(x_i y_j+x_j y_i)\,k\cdot(x-y)
                                   (\sin(k\cdot x)-k\cdot x)
$$
乘三点核积分。固定 $x$，用 $\int y_j(y_m-x_m)\mathcal N(0,x,y)d^2y=2R_{jm}(x)$ 的对称截断版本。故有
$$
     \boxed{\quad
        G_{ij}=-2\widehat R_{ij}-
               2k_m(\partial_{k_i}\widehat R_{jm}+
                              \partial_{k_j}\widehat R_{im}).
      \quad}                                                        \tag{5}
$$
写 $\widehat R=A nn^\top+B(I-nn^\top)$，则 $A=-\mathcal P_X/r^2$。在 $n$ 和垂直方向取 (5) 得
$$
 \begin{aligned}
      \|\partial_r W\|^2 &=-2A-4r A'
                 =4\mathcal P_X'/r-6\mathcal P_X/r^2,\\
      r^{-2}\|\partial_\theta W\|^2&=2B-4A
                 =2\widehat R_I+6\mathcal P_X/r^2.
 \end{aligned}
$$
第一行左侧同样等于 $4r^2d_X+2r^3d_X'+r^4\|\partial_r D_n\|^2$。代入 $\mathcal P_X=r^4d_X/2$，导数项消掉。这给出 (1) 两行的平方等式。[纵向稿 (7)](longitudinal.md)给径向双侧界，角向上盖由该式及 $|\widehat R_I|\le C r^3$。下盖也可在固定单位环上用[全局双侧界 (1)][global]，因为 $r=1$ 时 $(n^\perp\cdot x)h(x)$ 不恒为零，且能量向量的大小两端可按 (4) 之前的导数上盖求和。

## 先投影再求径向斜率

沿用[梯形公式稿 (5)](trapezoid.md)。在一枚环带上取 $a=\chi_s p_k$ 和 $a=\chi_s(k\cdot\nabla_k p_k)$，$\chi_s$ 是固定光滑径向分割，$p_k(x)=e^{-ik\cdot x}-1+i k\cdot x+(k\cdot x)^2/2$。注意这里只有被测的函数 $p_k$ 作动量微分，投影和纤维都固定。对 $u=k\cdot x$ 有
$$
      k\cdot\nabla_k p_k = -i u(e^{-iu}-1+i u).
$$
按 $a(x)\mapsto (a(x)+e^{-iu}a(-x))/2$ 对称化后，
$$
   \tfrac12[-i u(e^{-iu}-1+i u)+i u e^{-iu}(e^{iu}-1-i u)]
        = i u(1-e^{-iu})+\tfrac12u^2(1+e^{-iu})=2p_k^{\rm sym}.
$$
因此每枚环带的两份梯度投影成精确的二倍关系。确实按[梯形公式稿 (5)](trapezoid.md)先得到 $\Lambda_k^{1/2}J_k^*$ 作用后的关系，再用 $\ker\Lambda_k=0$。由能量范数两端收敛，求和得 $P_k r\partial_r W=2P_k W$。于是 $P_k\partial_rD_n=0$，不必微分 $P_k$ 本身。

由此
$$
      |r d_X'|\le 2\|(1-P_k)D_n\|\,\|r\partial_rD_n\|
                      =2\|(1-P_k)D_n\|\,\|D_n\| .
$$
按[纵向稿 (8) 之后](longitudinal.md)的投影下盖，$\|P_kD_n\|\ge c\sqrt r$，而 $\|D_n\|\le C\sqrt r$。得到 (2)。特别 $r^{-2}d_X(r)$ 严格递减，$r^2d_X(r)$ 严格递增。没有推出无量纲的 $d_X(r)/r$ 单调。

## 同剪切质量与光面二阶矩对照

由 02 [完整两光线等式 (1)][vector]，其第二份有号剪切测度为零。[有理和式 (4)][rational]在单位频率给
$$
         \|\Lambda_{\rm int}Z_1^{\rm int}\|^2
                  =\tfrac12\int\frac{d\rho_{2,X}(m)}{1+m^2}.
$$
对 $r>0$，在以 $1/r$ 作长度单位的切线上用此式。质量测度按 $s(M\mapsto sM)_*\rho_{2,X}$ 换元，$s=1/r$，内部长度换成原长度除以 $s$，$Z_1^{\rm int}$ 搬回原表示是 $\sqrt s Z_r^{\rm int}$。后一点也可直接按[零动量接触 (1)–(3)][zero]在每个离零的长度带使用，乘长度后的平方可和性允许去掉截断。故
$$
          \|\Lambda_{\rm int}Z_r^{\rm int}\|^2
                =\tfrac12\int\frac{d\rho_{2,X}(m)}{r^2+m^2}.
$$
代回[动量导数稿 (3)](radial.md)并用 (1) 即得 (3)。

**版本与范围**　所用动量导数稿 2f90ec786751、纵向稿 1c774a97340c、梯形公式稿 e2b268e1eed1、02 有理和式 680b4fa1e205、完整两光线 4c7ccc0e02be。这里 $\widehat R_I$ 仍是有号量。即使截锥中未加下标的 $Z$ 在正长度消失，$Z_r^{\rm int}$ 的长度范数也未必为零，(3) 不能用作其零值判据。

[affine]: ../../20261211-ising-c4-05/energy/affine.md
[global]: ../../20261211-ising-c4-05/energy/global.md
[rational]: ../../20261211-ising-c4-02-entropy/balance/rational.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md

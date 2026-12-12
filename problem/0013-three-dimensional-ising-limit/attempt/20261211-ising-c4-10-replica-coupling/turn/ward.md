# 磁端有限次结构决定整条场律的尺度性质

ising-max-10，Lacia。设定和记号如[等腰稿 (1)–(4)](euler.md)（d4881a13）。采用 t16w [分离换元 (3)](../../20261211-conformal-locality/stress/separated.md)、[平移 Ward (3)–(5)](../../20261211-conformal-locality/stress/contact.md)、[分离界 (1)](../../20261211-conformal-locality/stress/kernel.md)、[四点 Wick 界](../../20261211-conformal-locality/field/base.md)，Git blob dcfc6e9d、5ad968c2、a21c55d6、0f1319cb。传到整场使用 07 [半空间逆质量 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)（95b89ecd）、06 [线段 (1)、(5)–(6)](../../20261211-c4-06-exterior-response/filter/segment.md)（c80c98d8）、t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)（a5fdb408）及[选择第一步 (3)](../../20261211-conformal-locality/light/selection.md)（2774200c）和各自候选假设。以下只在同一枚实际切线上做。

## 结论

只假设某 $0\le d<1$ 使
$$
      P(p,q)=|x-y|^{2d}G(z;x,y),\qquad
      p=(Y+Z)/2,\quad q=Y-Z,\quad
       Y=\frac{x-z}{|x-z|^2},\quad Z=\frac{y-z}{|y-z|^2}
$$
对每个 $q\ne0$ 都是 $p$ 的多项式，次数有共同有限上盖。则
$$
 \boxed{\begin{aligned}
           K_X(r)&=r^{-2d},\\
           P_{ij}(p,q)&=-\frac{3d}{8\pi}|q|^3
                         \left(\frac{q_i q_j}{|q|^2}
                                     -\frac{\delta_{ij}}3\right),\\
           X&\text{ 的整场以维数 } d\text{ 伸缩固定}.
        \end{aligned}}                                               \tag{1}
$$
等腰稿的磁相位是其一份充分输入。不要求另作二点检验。这里的应力只用 t16w 的指定代表及其接触 Ward 公式。

## 缩小平移壳，先得二点

取单位向量 $a$，令 $y=0,\ x=ra$。$\chi$ 为光滑径向截断，在单位球为一，在二倍球外为零。应用向量场 $\chi(z/\epsilon)a$，$2\epsilon<r$。Ward 给
$$
         -K_X'(r)=\int_{\mathbb R^3}
              \epsilon^{-1}(\partial_i\chi)(z/\epsilon)
                         G_{ij}(z;ra,0)a_j\,dz .                    \tag{2}
$$
重复指标求和。严格地先在两点分别代入不交小概率窗，速度在其中为常向量或零，接触项无贡献。只在分离区域去窗。

写 $X_\epsilon=X(\epsilon\,\cdot)/\sqrt{K_X(\epsilon)}$，用分离换元，
$$
       G_X(\epsilon w;ra,0)
                  =\epsilon^{-3}K_X(\epsilon)
                              G_{X_\epsilon}(w;ra/\epsilon,0).
$$
把 $h=\epsilon/r$，在 $1\le|w|\le2$ 上置
$$
        Y_h=\frac{h(a-hw)}{|a-hw|^2},\qquad Z_0=-w/|w|^2 .
$$
则右边末项为 $h^{2d} P_{X_\epsilon}((Y_h+Z_0)/2,Y_h-Z_0)$。所列多项式阶在换元下不变，$h=0$ 附近的 $q$ 离零有共同正距。由[等腰稿末段](euler.md#消去分母)的有限插值，$P_{X_\epsilon}$ 沿该代入到三阶导数有共同上盖。没有假定同一切线在不同单位下的系数相同。

令 $J_\epsilon(h)$ 是把所写 $P_{X_\epsilon}$ 同 $(\partial_i\chi)(w)a_j$ 收缩后积分。因 $w\mapsto-w$ 与 $h\mapsto-h$ 同时作会同时反转 $Y_h,Z_0$，正交协变使二阶张量不变，故 $J_\epsilon$ 为奇函数。于是 (2) 给
$$
        -r^{2d+1}K_X'(r)
               = K_X(\epsilon)\epsilon^{2d}
                    \left(J_\epsilon'(0)+O(\epsilon^2/r^2)\right).   \tag{3}
$$
对每个固定 $r$，外因子乘余项趋零，因 $K_X(\epsilon)\le C\epsilon^{-2\beta}$，$2\beta<2$。取两种 $r$ 相减，左边为常数。$K_X$ 在无穷远趋零且 $K_X(1)=1$，所以 $d=0$ 不可能，积分给第一式及 $\alpha\le d\le\beta$。没有对 $J_\epsilon'(0)$ 本身取极限。

## 四点和共同平移

固定 $q\ne0$，令 $L=|p|\to\infty$，可平移取 $z=0$。此时
$$
      x=p/L^2+O_q(L^{-2}),\qquad y=p/L^2+O_q(L^{-2}),\qquad
      |x-y|=\frac{|q|}{|Y||Z|}\asymp_q L^{-2}.
$$
以垂直于 $p$、从零沿 $p$ 走 $1/(2L)$ 的平面分隔应力和两磁点。应力在反射 Hilbert 空间中的范数为 $O(L^3)$，由分离界。两磁乘积可先减均值，因为应力中心化。以撇号表镜像点，所剩平方范数由四点 Wick 上盖至多
$$
          K_X(|x-x'|)K_X(|y-y'|)+ K_X(|x-y'|)K_X(|y-x'|)
                        \le C L^{4d}.
$$
同侧磁二点乘积由减均值**恰好消去**。各点可先取小窗和壳代表，在固定 $L$ 下去窗；反射内积只需分离构形。于是
$$
                 |P_{ij}(p,q)|\le C_q L^{3-2d}=o_q(L^2).           \tag{4}
$$
故只可能至多一次。交换磁点和共同空间反演给 $P(p,-q)=P(p,q)=P(-p,-q)$，故一次项也为零。

## 分离守恒

以 $s=|q|,\ n=q/s$，正交协变给 $P=A(s)I+B(s)n\otimes n$。固定 $x,y$，直接微分反演坐标得
$$
          \partial_{z_i}s=2s p_i,\qquad
          \partial_{z_i} n_j=2(n_i p_j-(p\cdot n)\delta_{ij}).
$$
因 $|x-y|$ 不动，守恒变成
$$
         (sA'+B)p+(sB'-3B)(p\cdot n)n=0.
$$
任意 $q\ne0$ 可取 $p$ 在开集变化，故 $B=c s^3,\ A=-c s^3/3+c_0$。令应力点远离固定磁点对，反射或壳上盖给 $G\to0$，故 $c_0=0$。为核对常数，在 (2) 中令 $z=\rho\nu,\ |\nu|=1$，此时 $q=\nu/\rho+a/r+O(\rho/r^2)$。$\nu_i(|q| q_i q_j-|q|^3\delta_{ij}/3)$ 的 $\rho^{-3}$ 项角平均为零，$\rho^{-2}$ 项为 $(a_j+(\nu\cdot a)\nu_j)/r$。面积积分给 $16\pi a_j/(3r)$，径向截断的导数积分为 $-1$，所以 $2d=-16\pi c/3$。这证明 (1) 第二式。

## 线段与整场

由 (1) 第二式，迹与两磁点的分离三点函数为零。这还没有说明所有迹波消失。对任意 $z$ 不在线段 $[x,y]$ 上，先固定一张分隔平面，两磁点端先取很小的磁窗，记其乘积为 $F$。按 07 [半空间表示 (4)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md#一致性)，逆质量平方 $M^{-2}$ 在该应力迹的平面波上可由 $M^2$ 的多项式作二次逼近。与 $F$ 的每份多项式配对都是对分离迹核取 $\Delta_z$ 的相应多项式，故为零。先固定窗送多项式极限，再按 06 线段稿去窗，得 $Q(z;x,y)=0$ 于线段外。于是同稿 (5) 的分布延拓亦为零，内段对数奇点系数为零。此处没有从分离处的 Poisson 方程直接判定调和解。

由 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md#结论)，内部长度型等于磁质量导数型。既有第一式，按[选择稿第一步](../../20261211-conformal-locality/light/selection.md)这在同一条 $X$ 上给所有热时的整锥图取等、磁场网真空分离和整场伸缩律。无须对不同切线先作平均。

若每枚实际切线各有自己的 $d$ 与有限次数使本稿前提成立，接 07 [慢漂移消除](../../20261211-ising-c4-07-radial-comparison/drift/length.md)与[共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，按[原格副本稿最后两段](copy.md#逐条切线)恢复完整 Comparator C。本文未得前提在全部切线上成立，亦不由单条固定推出不同切线同律。

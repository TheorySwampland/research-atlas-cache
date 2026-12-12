# 一条有限正磁线段足够

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[正磁源稿的中线表示](source.md#中线表示)、[原格射线的平面传递](line.md)及其候选前提。这里给出独立于[专门 Mellin 计算](mellin.md)的正核判据。通过比较两份测度的凸序，可以将原格输入截成一条固定长度的正线段。未证明未来锥上界。

## 格点读数

沿用[原格射线](line.md)的 $R,g_R,T_1,\Sigma$ 和[整数格面](lattice.md)的有限表 $\mathcal A$、替换表 $A_N$。原格取 **$R-1$ 枚同轴自旋**，其中 $R$ 是趋于无穷的整数尺度，置

$$
 \begin{aligned}
     U_R&=\frac1{R g_R}\sum_{j=1}^{R-1}
                            (1-j/R)T_1^j\Sigma,\\
     \mathcal T&=\sup_{\mathcal A}\lim_{N\to\infty}\limsup_{R\to\infty}
       \Big(4\Re[U_R^* A_N]_R
                -2[A_N^*A_N]_R-2[A_N A_N^*]_R-[U_R^* U_R]_R\Big).
 \end{aligned}
$$

真空内积的格点实现为

$$
 \begin{aligned}
 [U_R^* A_N]_R&=\frac1{R g_R}\sum_{j=1}^{R-1}
              (1-j/R)E[\sigma_{-je_0}\, A_N^{\rm lat}],\\
 [U_R^* U_R]_R&=\frac1{R^2g_R^2}\sum_{j,k=1}^{R-1}
                         (1-j/R)(1-k/R)G((j+k)e_0).
 \end{aligned}
$$

则

$$
            \boxed{\qquad\mathcal T\le0
                  \quad\Longrightarrow\quad
                       \text{完整 Comparator C}.\qquad}            \tag{1}
$$

确实原格射线稿的反射范数、两次极限与有界单调条件均值证明，在近零端只要求权一致有界，此处又没有无穷尾。得到

$$
      \mathcal T=\sup_X\langle v_X,(2R_X-1)v_X\rangle ,
                   \qquad
      v_X=\int_0^1(1-t)\psi_t dt .
$$

$R_X$ 取磁场网的整未来锥图第一块。单磁波 $v_X$ 在普通能量 $E$ 上的系数为

$$
      f(E)=\int_0^1(1-t)e^{-tE}dt
                      =\frac{E-1+e^{-E}}{E^2}.
$$

## 一类正核

下面的证明对任一具有以下条件的 $f$ 都给出同一连续判据。$f$ 在第一象限内解析且在闭象限连续，正实轴上实值且不恒为零，$|f(z)|\le C/(1+|z|)$。另要求

$$
      K_f(E,F)=\frac{\Re(\overline{f(iE)}f(iF))}{\pi(E+F)}>0
                              \quad\text{几乎处处于 }E,F>0 .
$$

线段的 $f$ 满足这些要求，因

$$
     f(iE)=\frac{1-\cos E}{E^2}
                          -i\frac{E-\sin E}{E^2}.
$$

特别两份边值的相位都在闭第四象限，虚部严格为负。正射线稿的 $f(E)=(1+E)^{-1}$ 也适用。

取 $S(E)=2\pi\rho_X([0,E])$，记 $\alpha=2\delta_-,\ \beta=2\delta_+$，有 $0<\alpha\le\beta<1$。沿用正磁源稿的 $P,V,b$ 与 $p(u)=1/(\pi\cosh u)$。将其 (3) 的分母改为 $f(iE)$ 乘子，得到

$$
      2\langle v_X,(1-R_X)v_X\rangle
           =\iint K_f(E,F)\langle b(E),b(F)\rangle dE\,dF .
                                                                    \tag{2}
$$

因 $|f(E e^{i\theta})|$ 的共同衰减保证同一模谱图延拓，取实部只用到 $b$ 的共同实结构。对 $0<c<1/2$ 定义有限正测度与两个实变量

$$
 \begin{gathered}
        d\nu_c=K_f(E,F)(EF)^c\,dE\,dF,\qquad
        T=\tfrac12(\log E+\log F),\qquad
        D=\tfrac12(\log E-\log F).
 \end{gathered}
$$

有精确的推前公式

$$
     \boxed{\quad
     T_*\nu_c= f(e^t)^2e^{(1+2c)t}\,dt .
       \quad}                                                       \tag{3}
$$

为证，先在 $L^2(dE)$ 上取酉伸缩 $e^{isD_0}g(E)=e^{s/2}g(e^sE)$，与此处的变量 $D$ 无关。对 $0<b_0<1/2$，实波 $g(E)=E^{b_0}f(E)$ 在二次空间中。实共轭将 $D_0$ 送到 $-D_0$，故其 $\tanh(\pi D_0)$ 期望为零。中线值 $e^{-\pi D_0/2}g$ 是常相位乘 $E^{b_0}f(iE)$，由共同衰减和开象限解析性得到。因此按 (2) 相同的 $\operatorname{sech}$ 核，

$$
        \iint K_f(E,F)(EF)^{b_0}dE\,dF
                        =\int E^{2b_0} f(E)^2dE .
$$

令 $b_0=c+\lambda/2$，即得 (3) 两边在 $\lambda=0$ 邻域的双侧 Laplace 变换相等。这里比较用的 $D_0$ 只是普通函数空间的酉伸缩，未假定物理磁场服从它。

## 凸序差

令 $U$ 具有概率密度 $p$，$\varepsilon$ 等概率取正负一。两者独立，置 $B=U+\varepsilon D$，期望 $\mathbb E$ 仅作用在这两个变量上，故给定 $E,F$ 后 $\mathbb E B=0$。记 $h_c(x)=e^{-2cx} S(e^x)$。设对每条实际切线，(2) 左端不小于 $\|v_X\|^2$。则对所有 $s\in\mathbb R$，

$$
       \int d\nu_c\,\mathbb E h_c(s+T+B)
                    \ \ge\ \int d\nu_c\, h_c(s+T) .                \tag{4}
$$

当 $X$ 非固定时对每个 $c,s$ 都严格。确实先取 $s=0$。右边由 (3) 等于 $\|v_X\|^2$。左边的两个等概率项分别将 $T$ 换成 $\log E$ 和 $\log F$ 再加 $U$，所以按[正磁源稿的算术几何平均](source.md#纯幂比较及严格性)给出 (2) 右边的上盖。取等号时先迫使标准磁质量为全部，再迫使 $S(E)$ 是 $E^{2c}$ 的正常数倍，且 $b(E)=E^c b_0$。利用 $K_f>0$ 几乎处处，严格性证明与正磁源稿相同，故整场固定。最后取切线 $\sigma_{-s}X$，其 $S$ 是 $S(e^s E)$ 乘共同正常数。解除归一后得 (4)。

取非负非零的 $\eta\in C_c^\infty(\mathbb R)$，置 $h_c^\eta(x)=\int\eta(u)h_c(x+u)du$。将 (4) 按同一权平均。对给定 $E,F$，条件均值为零使一阶 Taylor 项消失。故正函数

$$
    \Phi_c(X,s)=\int d\nu_c\,\mathbb E
          \left[ B^2\int_0^1(1-v)
                      h_c^\eta(s+T+vB)\,dv\right]
$$

满足

$$
       \partial_s^2\Phi_c(X,s)\ge0 ,
          \qquad \partial_s^2\Phi_c(X,s)>0
                           \quad(X\text{ 非固定}).
                                                                    \tag{5}
$$

为说明换序，$h_c^\eta$ 及其任何固定阶导数的绝对值受
$C(e^{(\alpha-2c)x}+e^{(\beta-2c)x})$ 控制。每一指数权沿 $0\le v\le1$ 可由两端权的和上盖。将 $d\nu_c$ 中的 $(EF)^c$ 乘入，所得幂次对为

$$
       (r/2,r/2),\quad (r-c,c),\quad (c,r-c),
                                  \qquad r=\alpha,\beta .
$$

同时对 $U$ 只用指数 $r-2c$。由
$K_f\le C/((1+E)(1+F)(E+F))$，其双 Mellin 积分在 $|a|,|b|<1$、$|a+b|<1$ 时有限，按 $E<F$ 和 $F<E$ 分片直接积分即可。$U$ 的绝对指数矩在一以下有限。所有上述参数在 $c$ 的任一内紧段都距边界有正余量，足以吸收任意固定次对数及 $B^2$。因此 $\Phi_c$ 沿 $s$ 光滑，且关于 $c$ 在内紧段的小复邻域解析。也有

$$
      0<\Phi_c(X,s)\le C_c\left(e^{(\alpha-2c)s}
                                     +e^{(\beta-2c)s}\right).
                                                                    \tag{6}
$$

联合连续性只需 $S(E)$ 在极限切线的连续点收敛和同一组共同可积上盖，见正磁源稿末节。对 $\partial_s\Phi_c$ 同样适用。

## 回归

选 $0<c_-<\alpha/2$，$\beta/2<c_+<1/2$。由 (6)，$\Phi_{c_-}$ 在负无穷趋零，$\Phi_{c_+}$ 在正无穷趋零。正凸函数在其趋零一端与任意固定点之间的割线斜率给

$$
              \partial_s\Phi_{c_-}(X,s)>0,\qquad
              \partial_s\Phi_{c_+}(X,s)<0 .
$$

因此 $\partial_s\Phi_c(X,s)$ 在 $[c_-,c_+]$ 上只有有限多个零点。取

$$
          F(X)=\int_{c_-}^{c_+}
                     \mathbf1_{\{\partial_s\Phi_c(X,0)>0\}}dc .
$$

它连续有界。换元 $X\mapsto\sigma_{-s}X$ 对 $\Phi_c$ 只平移自变量并乘正数，所以 (5) 使 $F(\sigma_{-s}X)$ 在非固定轨道上严格递增。具体在任意两个不同的 $s$ 之间取一中间时刻，在此时刻必有某个 $c$ 使导数为零。严格凸性使两端的导数对该 $c$ 异号，连续性使异号在一段 $c$ 上保持，且其余 $c$ 不会反向。沿单位时间平均 $F$ 后得到严格负的正向轨道导数。由正磁源稿所引的 02 端点平衡和 07 固定点选择得到 (1)。

# 一条切线上跨虚轴的质量乘子

Lacia，ising-max-02。沿用题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，固定一枚实际磁切线，增广网。用 06 [短长度 (1)][short]、本端[定自旋的反局域性](../front/source.md#定自旋的反局域性)、t16w [磁余弦支撑 (1)–(2)][mass]及其候选前提（Git blob 78a1551cde6d、29f0cefb585b、5064b92927dc）。下文的断言对非零余弦传播速度至多一的抽象情形也成立，末段才用短长度。

## 一对波

记 $M$ 为非负内部质量，$\Lambda$ 为真实长度。只用
$$
      \cos(tM)\mathbf1_{\Lambda\le r}\mathcal K
                    \subset\mathbf1_{\Lambda\le r+|t|}\mathcal K .
$$
取 $f$ 在 $\Re z>0$ 全纯，连续至边界的非零点。设存在 $l\ge0,\ N\ge0,\ 0\le\beta<1$，
$$
  |f(z)|\le C(1+|z|)^N(1+|z|^{-\beta}) e^{l|\Im z|},
           \qquad d_f(y)=f(iy)-f(-iy)\not\equiv0\quad(y>0).
$$
例如 $z^\alpha$ 取右半平面分支，$\Re\alpha>-1,\ \alpha\notin 2\mathbb N_0$，还有乘对数的幂与有限和，只要跳跃非零。若 $v\in\operatorname{Dom} f(M)$ 且
$$
    \mathbf1_{\Lambda\le a}v=v,\qquad
    \mathbf1_{\Lambda\le b}f(M)v=f(M)v ,
$$
则对每个有界 Borel 函数 $g$，
$$
 \boxed{\quad
       \mathbf1_{\Lambda\le \max(b,a+l)}g(M)v=g(M)v .
       \quad}                                                       \tag{1}
$$
在零质量没有另定 $f(0)$ 的问题，以下在 $M>0$ 上工作。$g$ 可为锐的质量投影。

取 $A>\max(b,a+l)$ 且 $w$ 支在 $\Lambda>A$，置
$$
            F(s)=\langle w,\cos(sM)v\rangle ,
       \qquad G(s)=\langle w,\cos(sM)f(M)v\rangle .
$$
它们有界连续且偶，分别在 $|s|<A-a,\ |s|<A-b$ 为零。右线性内积。以偶谱测度写 $F$，则 $G$ 乘了 $f(|m|)$。归一化 $k=(2\pi)^{-1}\int e^{itm} f(|m|)\,dm$，在 $|t|>l$ 有
$$
               k(t)=\frac i{2\pi}\int_0^\infty e^{-|t|y}d_f(y)\,dy .
                                                                    \tag{2}
$$
具体先乘 $e^{-\epsilon |m|}$，在正负两半积分转向正负虚轴，$t<0$ 用偶性。大圆弧由 $\epsilon\Re z+(|t|-l)|\Im z|$ 消去，小圆弧由 $\beta<1$ 消去。可先在开象限转到内射线再取极限。此时跳跃换成 $e^{-i\epsilon y} f(iy)-e^{i\epsilon y} f(-iy)$。

对 $|t|<\min(A-b,A-a-l)$，可直接微分两次得
$$
      0=G''(t)=\frac i\pi\int_0^\infty y^2 d_f(y) \cosh(ty)
                       \left(\int_{A-a}^\infty e^{-s y}F(s)\,ds\right)dy .
                                                                    \tag{3}
$$
确实固定 $\epsilon>0$，正则核的二阶导在全轴可积，在无穷端用 (2) 为 $O((1+|t|)^{-3+\beta})$，常数对小 $\epsilon$ 一致。故与 $F$ 卷积可逐谱计算，得正则 $G$ 的二阶导。去正则时左侧在分布中收敛，右侧局部一致收敛，由间隔与 $F$ 的零段控制。未把两份一般缓增分布直接卷积。

右端在 $|\Re t|<A-a-l$ 全纯。在虚轴取值，余弦变换单射给出 $d_f(y)\int_{A-a}^\infty e^{-sy}F(s)ds=0$。跳跃在一个开段非零，Laplace 变换唯一性给 $F\equiv0$。再由偶谱唯一性，$w$ 消去每个 $g(M)v$。降 $A$ 得 (1)。

## 短长度时的排除

令 $\mathcal U_{r,j}$ 表磁翻号奇、$|S|\le j$、$\Lambda\le r$ 的闭子空间交。若 $v$ 属于这类固定自旋带且满足 (1) 的输入条件，则存在一个只依赖 $j$ 的 $\kappa_j>0$ 使
$$
        \boxed{\qquad
           \mathbf1_{M\le\kappa_j/\max(b,a+l)}v=0 .
              \qquad}                                              \tag{4}
$$
只写正半径。由 $M$ 和 $S$ 强对易，(1) 的每枚质量截断仍在该带。06 短长度与滑动幂给 $\mathbf1_{M\le u}$ 在 $\mathcal U_{r,j}$ 上的算子范数至多 $C_j(ur)^{\delta_-}$，$ur\le1$，$0<\delta_-<1/4$。取右侧小于一，用于截断自己即可。这里没有排除只活在正下界以上的一般内部向量。

特别对每个 $X$、每枚非零偶整 Schwartz 质量窗 $\chi$，其 Fourier 原像紧支，若 $f\chi\in L^2(d\rho_X)$，则
$$
           \mathbf1_{\Lambda>R}J_X[f\chi]\ne0\qquad(0<R<\infty).
                                                                    \tag{5}
$$
因为 $v=J_X\chi$ 本身在有限长度且在任意小的正质量段非零。后一点由 $\rho_X([0,u])\asymp h_X(u)^2>0$、无零质量及 $\chi$ 的零点孤立给出。不需假定正质量谱没有原子。取 $f(z)=e^{icz},\ c\in\mathbb R\setminus\{0\}$，可在一枚固定半径排除[位移反测](delay.md)的磁标量版本，先乘上述 $\chi$ 及原来的偶 Bessel 窗即可，毋须取得整列小半径。

[short]: ../../20261211-c4-06-exterior-response/disk/short.md#低质量首项
[mass]: ../../20261211-conformal-locality/light/scalar.md#长度支撑

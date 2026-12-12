# 高质量端的换轴主项

本端 ising-c2-08，Lacia。采用伸缩不变概率和增广网。物理输入为[联络型](../ward/connection.md)、[余波二阶域](../ward/trace.md)、[完整换轴](../../20261211-ising-c4-07-radial-comparison/global/vector.md)及 02 的[逐切线式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)所列上游候选。下列计算使用真正的全部输出向量及自旋方向。只用逐质量范数等式得不到这里的相位。

## 假设

用 $\lambda=\sqrt\kappa>0$ 作真长度，内部质量算子为 $\mathsf M$，在 $L^2(\mathbb R_+,dm;\mathcal V)$ 上乘以 $m$，伸缩为 $f(m)\mapsto\sqrt a f(am)$。自旋 $S$ 在 $\mathcal V$ 上取整数谱，$\mathfrak r$ 为横反射，$\mathfrak r S\mathfrak r=-S$。置
$$
 \begin{gathered}
  R_p(m)=\left(\frac{p-im}{p+im}\right)^S\mathfrak r,\qquad
   G(g)=\int g(x)\mu(dx),\quad
   N_p=G(1-e^{ipx})Z,\quad H=1+\mathsf M^2,\quad N=N_1,\\
  Z=\sqrt{\pi/2}\,d/\lambda,\quad Z_p=Z-v_p,\quad
  v_p=J_t\frac{p^2}{m^2+p^2}-J_w\frac{mp}{m^2+p^2},
         \qquad d=u_t(1).
 \end{gathered}
$$
$Z,Z_p$ 只在正长度带上出现，真剪切两列没有零长度分量，由完整换轴式给出的零位置原子消去保证。$R_p$ 为自伴酉。设 $d\ne0$，将 $J_t,J_w,Z$ 等全部应力波同时除以 $\|d\|$，以下记 $\|d\|=1$。长度纤维中 $\mu$ 读无量纲概率测度 $\nu$ 的 $\lambda y$，置
$$
      \rho(dy)=(d,\nu(dy)d),\qquad X=|y|,\qquad
               \mathbb E X^2=1 .
$$
$\rho$ 是偶概率。采用的额外前提为
$$
  Cd=0\quad\text{于 }\mathcal V_A^*,\qquad
        Cv_1\in L^2(d\lambda;\mathcal N).                             \tag{1}
$$
第二条可先按型解释。它只约束一枚波。由[余波稿 (5)–(6)](../ward/trace.md#余向量的零端)的论证可用 $\mathsf M^2(I-P)\kappa Z_1$ 存在代替，$P$ 为逐长度投影到 $d$。不另设 $C$ 自伴或与 $A$ 强对易。

## 向量式

记 $\mathcal H$ 为[三半阶变换](../tail.md)，$J_d=d\mathcal H$。由 [trace (2)](../ward/trace.md) 第一行，$J_d$ 是质量及伸缩交织等距，$P=J_dJ_d^*$ 约化 $\mathsf M$，$PJ_t=J_d,\ PJ_w=0$。因此在上述质量表示中，$J_d f(m)=e f(m)$，$e\in\mathcal V$ 是一枚固定单位向量，$\mathfrak r e=e$。有
$$
  \boxed{\qquad (1+m^2)R_1(m)N(m)=e+E(m),\quad
     E=2iCv_1\in L^2(dm;\mathcal V),\quad
                      (e,E(m))=0\ \text{几乎处处}.\qquad}            \tag{2}
$$
$Cv_1$ 先在长度侧形成再变到质量表示。等式在任意正质量紧带上读，常量 $e$ 不属于全轴二次空间。

确实，按 02 的[换轴式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)，
$$
           R_1N=\tfrac12\kappa Z_1+H^{-1}(v_1-2v'_1) .
$$
在 $P$ 上有
$$
  J_d^*\kappa Z_1/2=\frac{m^2(m^2+5)}{(1+m^2)^3},\qquad
      J_d^*(v_1-2v'_1)=\frac{1-3m^2}{(1+m^2)^2}.
$$
第一项见 [gain (8) 前](../ward/gain.md#上界与下界)，第二项直接微分。第一项乘 $1+m^2$ 再与第二项相加正好为一。在补空间上记 $D=\lambda\partial_\lambda,\ z=(I-P)Z_1=-(I-P)v_1$。由 [trace (6)](../ward/trace.md) 用 $\lambda^2$ 截断取极限，
$$
      H\kappa z/2=-(1+2D+2iC)z,\qquad
        (I-P)(v_1-2v'_1)=(1+2D)z .
$$
后式用 $v_p(\lambda)=p v_1(p\lambda)$ 于 $p>0$。相加得到 $2iCv_1$，由 $Cd=0$ 在每个长度点与 $d$ 正交。因 $P$ 约化质量，该正交逐质量成立。这给出 (2)，也避开[高能稿](../helicity/high.md)的余波与奇异源交叉项。

## 真长度投影和自旋方向

按 [spin (3)–(4)](../helicity/spin.md#质量上端和第三矩)，
$$
  \begin{aligned}
    n(m)&=(e,N(m))=\mathbb E\left[\frac X{2m}
                    \log\frac{m+X}{|m-X|}\right],\\
    b(m)&=m^2 n(m)=\mathbb E[X^2 A(m/X)],\qquad
       A(u)=\frac u2\log\frac{1+u}{|1-u|},\\
    \int_0^R(1-b(m))dm&=\mathbb E[X^3 H_*(R/X)],\\
    H_*(t)&=\frac t2-\frac{t^2-1}4\log\frac{t+1}{|t-1|}
                                  \asymp \min(t,1/t)\qquad(t>0).
  \end{aligned}                                                       \tag{3}
$$
$X=0$ 的各项取零。第一行用 $\mathcal H$ 作用于 $\sqrt{\pi/2}(1-\int\cos(\lambda y)d\rho)/\lambda$，只需 $P$ 的约化。最后两行直接积分。$\int_0^R b(m)dm/R\to1$，因为 $X^3 H_*(R/X)/R\le C X^2$ 且逐点趋零。又 $n\ge0$ 且 $\int n=(\pi^2/4)\mathbb E X<\infty$，可由对数级数在零与无穷两段积分。对 (2) 先左乘 $R_1$，再配 $e$ 并取上述均值。$E$ 平均范数为 $O(R^{-1/2})$，故
$$
            (e,R_0e)=1,\qquad R_0=(-1)^S\mathfrak r,\qquad
            R_0 e=e .
$$
特别 $e$ 只含偶数自旋。以 $\Pi_j$ 表自旋投影，记 $a_j=\|\Pi_j e\|^2$，$a_j=a_{-j}$，置
$$
       D_m=1-(e,R_1(m)e)
             =\sum_j a_j(1-\cos(2j\arctan(1/m)))\ge0.
$$
(2) 中的逐质量正交很重要，给出
$$
    \boxed{\quad
         |1-b(m)-D_m-n(m)|\le\sqrt{2D_m}\,\|E(m)\| .
          \quad}                                                     \tag{4}
$$
确实等号左边为 $|(R_1 e-e,E)|$。这比直接使用 $\|E(m)\|$ 多一个相位差因子。

## 离零剖面

对 $g\in C_c^\infty(\mathbb R^\times)$，在质量表示有
$$
  \boxed{\quad
   m^2[G(g)Z](m)=g''(2S/m)e+E_g(m),\qquad
                              E_g\in L^2(dm;\mathcal V).
  \quad}                                                             \tag{5}
$$
自旋取反向定义时将 $2S$ 改成 $-2S$。后文只用偶 $g$。

先将 (2) 伸缩及反射到 $p\ne0$，得
$$
      m^2N_p(m)=p^2\left(e^{2iS\arctan(p/m)}e+e_p(m)\right),
               \qquad \|e_p\|_2\le |p|^{1/2}(\|E\|+\|N\|).
$$
这里 $e_p=R_p E_p-N_p$，$E_p(m)=E(m/p)$ 于 $p>0$，负参数按反射。对 $g(x)=\int\widehat g(p)e^{ipx}dp$ 有 $G(g)Z=-\int\widehat g(p)N_p\,dp$。在质量紧带上可直接代入，$e_p$ 部分在全轴二次空间绝对可积。设 $h(p)=-p^2\widehat g(p)$。对 $m\ge1$ 作变量代换 $\tau=m\arctan(p/m)$，则
$$
 \left\|\mathbf1_{|\tau|<\pi m/2}\,h(m\tan(\tau/m))\sec^2(\tau/m)-h(\tau)\right\|_{L^1(d\tau)}
                          \le C_g m^{-2}.
$$
在 $|\tau|\le m/2$，两处替换误差分别有 $C|\tau|^3/m^2$ 和 $C\tau^2/m^2$ 的上盖，配 $h,h'$ 的迅降即可。其余段分别用 $p,\tau$ 的迅降。故指数中的 $\arctan(p/m)$ 可换为 $p/m$，对所有 $j$ 一致，积分给 $g''(2S/m)e$。在 $0<m<1$ 用 $h$ 的一次范数即够。得 (5)。

**适用范围。** (2)–(5) 没有用 $X$ 的超过二阶的矩。[临界矩稿](moment.md)将借 (5) 与角梯度给出三阶矩。这里没有假定 $P$ 约化自旋，也没有把 $g''(2S/m)$ 当作位置算子本身。

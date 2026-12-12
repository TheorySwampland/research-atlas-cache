# 单枚磁预解窗给高端的有号上盖

Lacia，ising-07。前提、初值和符号同[初值能量 (1)–(4)](harmonic.md)。另用 10 [实磁源 (4)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)及本端[固定点选择](../sphere/conjugacy.md)的候选输入。固定实际切线 $X$，固定历史有界且提取了 $D,C$ 的一列。无穷远磁源的径向密度 $D$ 非增，$D(q)\le C_0(1+q^{-\tau})$，$\tau<1/2$。本页给一族只需该密度和一个普通磁质量分母的尖锐检验。

## 结论

任取 $1/2<\Delta<3/4$，$\delta=\Delta-1/2$，$\nu=1-\delta$。下文 $\nu$ 只作指数，前稿初值的测度改记为 $\sigma_C$。在正半轴用以下概率密度和卷积，所有函数在负轴补零，
$$
 \begin{gathered}
    a(u)=\frac{2^{-\nu}}{\Gamma(\nu)}u^{-1-\nu}e^{-1/(2u)},
           \qquad b(u)=u a(u),\\
    A(q)=2(a*a)(2q),\qquad B(q)=2(b*b)(2q),\qquad
    W_\nu(q)=2A(q)-(2\nu-1)B(q)/q .
 \end{gathered}
$$
其中只有 $a,A$ 称为概率密度。则对每个 $z>0$ 有
$$
 \boxed{\qquad
          \int_0^\infty W_\nu(q/z)D(q)dq
                 \ \ge\ \frac{1}{4\mathcal R_X(z)},\qquad
        \mathcal R_X(z)=\int_0^\infty\frac{d\rho_X(m)}{m^2+z}.
       \qquad}                                                      \tag{1}
$$

$W_\nu$ 在小端为正且快降，**在无穷远为负**，$W_\nu(q)\sim -c_\nu q^{-2\nu}$，$c_\nu>0$。因而负部的积分受正部的紧段读数减去右端控制。

只要**一枚** $z,\Delta$ 在 (1) 取等，就有
$$
       K_X(r)=r^{-2\Delta},\qquad
       D(q)=\frac{\sqrt\pi\,\Gamma(\Delta)}2 q^{-\delta},
                        \qquad X\text{ 整场尺度固定}.              \tag{2}
$$
反过来，若 $X$ 以 $\Delta$ 伸缩，则上述历史有界，且每个 $z$ 取等。因而若对每条实际切线各有一列、一个 $z$ 和一个 $\Delta$ 满足历史假设及 (1) 的反向，就足以给完整 C。反向须另证。这里不把 $D$ 在正部上的上盖当成已知。

## 由初值取比较

固定 $z>0$，取
$$
   f_z(\lambda)=\int_0^\infty e^{-zu\lambda^2/2}a(u)du
       =\frac1{\Gamma(\nu)}\int_0^\infty
                         x^{\nu-1} e^{-x-z\lambda^2/(4x)}dx .
$$
这是 t16y [单半径稿 (1)–(3)](../../20261211-scale-rigidity/lacunary/bessel.md) 的同一枚窗，参数 $t=\sqrt z$。采用该稿的零端逼近、变分及取等结论。尤其 $f_z(0)=1$，$f_z(\Lambda)C$ 在质量型域，磁点迹为 $c$，并有
$$
      \frac{c^2}{\mathcal R_X(z)}
         \le \|(H+z)^{1/2} f_z(\Lambda) C\|^2,\qquad
            \text{等号}\ \Longrightarrow\ X\text{ 满足整场尺度律，维数 }\Delta .
                                                                    \tag{3}
$$
本页与 t16y [正热窗 (1)–(2)](../../20261211-scale-rigidity/lacunary/beta.md) 的用法不同，这里保留检测参数，直接利用径向差的单调性。

取 $v=f_z(\Lambda)C$，令 $F(q)=\|e^{-q\Lambda^2/2}C\|^2$。利用[初值能量 (1)](harmonic.md)的磁点迹及质量图，再用 Tonelli，有
$$
 \begin{aligned}
    \frac{c^2}{\mathcal R_X(z)}
         &\le\|(H+z)^{1/2}v\|^2\\
         &=\iint \left[zF(q)-z^2ut F'(q)\right]
                a(u)a(t)\,du\,dt,\qquad q=z(u+t)/2\\
         &=\int A(q/z)F(q)dq +\int zB(q/z)(-F'(q))dq .
 \end{aligned}                                                      \tag{4}
$$
这里 $c^2=1/(8\pi)$。特别两次比较都是正的。乘 $2\pi$，再由[初值能量 (3)](harmonic.md)将 $2\pi F$ 和 $-2\pi F' dq$ 分别放大为 $D,-dD$。得到
$$
        \frac1{4\mathcal R_X(z)}
            \le\int A(q/z)D(q)dq+\int zB(q/z)(-dD(q)).
                                                                    \tag{5}
$$

写 $w=t(1-t)$，则以 $k_\nu=2^{-\nu}/\Gamma(\nu)$ 有
$$
       B(q)=2 k_\nu^2(2q)^{1-2\nu}
                  \int_0^1 w^{-\nu}e^{-1/(4qw)}dt .
$$
积分内多乘 $(4q^2 w)^{-1}$ 就是 $A(q)$。故
$B'(q)=(1-2\nu) B(q)/q+A(q)$，右边两项在零端快降。在无穷远用 $\nu<1$ 可在 $B(q)$ 内送指数趋一，另由卷积的一份参数至少为 $q$ 得 $A(q)=O(q^{-1-\nu})$。从而 $A+B'$ 正是所列 $W_\nu$，在大端有该负主项。在小端 $B(q)\le q^2 A(q)$，故为正。(5) 分部无端项，即得 (1)。

## 常数及全场选择

若 (1) 取等，(4)、(5) 的每次放大都取等。由 (3) 直接有整场尺度律。$A(q)>0$ 又给 $D=2\pi F$ 几乎处处。反过来在整场固定时，10 实磁源 (7) 及缩放给 (2) 的 $D$ 和历史上盖。磁谱此时为
$$
    d\rho_X(m)=\frac{m^{2\delta-1}dm}{2\pi\Gamma(2\delta)},\qquad
    \mathcal R_X(z)=\frac{z^{-\nu}}{4\Gamma(2\delta)\sin\pi\delta}.
$$
核的实幂矩为
$$
    \int_0^\infty W_\nu(q)q^{-\gamma}dq
       =4^\gamma
          \frac{\Gamma(2\nu+\gamma-1)\Gamma(\nu+\gamma)^2}
               {\Gamma(\nu)^2\Gamma(2\nu+2\gamma-1)}
                \qquad(\gamma\ge0).
                                                                    \tag{6}
$$
事实上以 $A+B'$ 分部后该积分为 $\int A(q)q^{-\gamma}dq +\gamma\int B(q)q^{-1-\gamma}dq$。独立的 $u,t$ 取密度 $a$，则 $x=1/(2u),y=1/(2t)$ 为形状 $\nu$、速率一的独立 Gamma 变量。代 $q=(x+y)/(4xy)$ 及 $ut/q=1/(x+y)$，对 $x+y,x/(x+y)$ 分开积分即得。取 $\gamma=\delta$ 给 $4^\delta/\Gamma(\nu)$。代 (2) 和上式即得 (1) 取等。本页仅相对于既有的同题候选输入作证明。

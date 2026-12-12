# 半空间质量逆波的定量近似

采用 c4-07 [质量逆波 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)、t13t [点应力](../../20261211-conformal-locality/local/point.md)、[质量谱 (6)](../../20261211-conformal-locality/choice/comparison/mass.md) 的候选输入。这里不增加壳逆估计，也不假设尺度律。$D=B_{1/4}(5e_1)$、$P_r$ 同[固定远球稿](glue.md)，$F$ 是任意读 $D$ 的二次可积函数。

## 界

对 $0<r<1$ 和 $F\ne0$，有切线一致的常数 $C>1$ 使
$$
   \boxed{\quad
    |Q_0(F)|\le
     C\|F\|_2\left(1+
       \frac{\log(\|F\|_2/\|P_r F\|_2)}{\log(C/r)}
                   \right)^{-1/4}.
    \quad}                                                        \tag{1}
$$
分母中的投影为零时取右端为零。等价的近似形式是每个整数 $N\ge2$ 有只读 $B_r$ 的二次读数 $U_{r,N}$，使
$$
       \|U_{r,N}\|_2\le(C/r)^{CN},\qquad
       \sup_{\|F\|_2\le1}|Q_0(F)-E[U_{r,N}F]|\le C N^{-1/4}.        \tag{2}
$$
上确界仍限于 $D$ 上的读数。这给出直接可量化的误差，与[插值稿 (2)](interpolation.md)要求的任意小幂成本仍有间隔。

## 一元多项式

设 $T_N(\cos t)=\cos Nt$，取充分大的固定 $L$。用 Fejér 核在端点构造
$$
 B_N(u)=\frac{1-T_N(1-2u/(LN))}{2Nu/L},\qquad
 R_N(u)=B_N(u)^3(1-3B'_N(0)u),\qquad
 A_N(u)=\frac{1-R_N(u)}{u^2}.
$$
$B_N$ 是多项式，$B_N(0)=1$，
$B_N'(0)=-(N^2-1)/(3LN)$，故 $R_N(0)=1,R_N'(0)=0$，$A_N$ 为次数小于 $3N$ 的多项式。对 $u\ge0$，
$$
        e^{-u/4}|R_N(u)|\le C(1+Nu)^{-2},\qquad
         |[u^j] A_N|\le C^N N^{-j}.                               \tag{3}
$$
在 $u\le LN$，$B_N$ 是 $[\sin(Nt/2)/(N\sin(t/2))]^2$，故至多 $\min(1,L/(Nu))$，得第一式。$u\ge LN$ 时用 $|T_N(1-2v)|\le(4v)^N$，$v=u/(LN)\ge1$。取 $L$ 使 $3\log(4v)\le Lv/8$，所余指数支付一切所需固定次多项式。对第二式，在 $|v|=1$ 用 Chebyshev 递推有 $|T_N(1-2v)|\le7^N$。多项式 $A_N(LNv)$ 在此圆的上界至多 $C^N$，取系数即可。

## 用全部一阶平移而非只用质量多项式

取时间方向 $e_1$、分界面 $x_1=2$。写 $E$ 为时间能量，$p$ 为二维切向动量，$m^2=E^2-|p|^2$。在单位球面 $S^2$ 上取均匀概率 $d\omega$，$\omega_\parallel$ 表其前两个坐标。对 $m>0$，
$$
        u=E-\omega_\parallel\cdot p\ge E-|p|>0,\qquad
        \int_{S^2}\frac{d\omega}{u^2}
             =\frac12\int_{-1}^1\frac{da}{(E-a|p|)^2}=m^{-2}.
$$
置 $J_N(E,p)=\int A_N(E-\omega_\parallel\cdot p)d\omega$，这是时空平移生成元的实多项式。由 (3) 和 $u\le2E$，
$$
       |m^{-2}-J_N(E,p)|
           \le C m^{-2} e^{E/2}
                     (1+N(E-|p|))^{-2}.                            \tag{4}
$$
注意 $E-|p|=m^2/(E+|p|)\ge m^2/(2E)$。

以 $v$ 表 $\Theta(0)$ 在分界面上的向量，其谱是
$e^{-4E}m^4d\rho_0(m)d^2p/[(2\pi)^2 2E]$。由 (4) 得
$$
 \begin{aligned}
      \|(M^{-2}-J_N)v\|_2^2
        &\le C\int d\rho_0(m)\int_m^\infty
                  e^{-3E}(1+Nm^2/(2E))^{-4} dE\\
        &\le C N^{-1/2}\int_0^\infty e^{-3E}\sqrt E\,dE.
 \end{aligned}                                                      \tag{5}
$$
最后换次序后对每个 $E$，用 $\rho_0([0,a])\le Ca$ 在 $m=\sqrt{E/N}$ 两侧作二幂求和。$F$ 给定分界面后范数不增，故 (5) 给出所需配对误差 $C N^{-1/4}\|F\|_2$。

## 内端代价

令 $V(z)=\langle\Theta(z)F\rangle$，$z$ 在原点附近。面表示的谱有正指数矩，因此它在固定小复立方内有上盖 $C\|F\|_2$。而在 $|z|<r/2$ 的实区域中，可以先将应力取成 $B_r$ 内范数 $O(r^{-3})$ 的小壳代表，故有上盖 $C r^{-3}\|P_r F\|_2$。在半宽为 $c r$ 的实立方用 Chebyshev 系数的两份界作几何平均，在更小、半宽仍为 $c'r$ 的复立方绝对求和，如[插值 (5)](interpolation.md)的证明。故该复立方上
$$
            |V|\le C r^{-3/2}\|F\|_2^{1/2}\|P_r F\|_2^{1/2}.
$$
$J_N$ 中的 $u^j$ 对应 $V(0)$ 的第 $j$ 个方向导数，时间方向系数为一，切向系数为 $\pm i\omega_\parallel$。这一步可直接从面表示微分验证。由一元 Cauchy，范数上盖多乘 $j!(C/r)^j$。因 $j\le3N$，$N^{-j}j!\le3^j$，(3) 遂给
$$
     |Q_0(F)|\le C N^{-1/4}\|F\|_2
                    +(C/r)^{CN}\|F\|_2^{1/2}\|P_r F\|_2^{1/2}.     \tag{6}
$$
后一项用 Young 分配，给 $N^{-1/4}\|F\|_2+(C/r)^{C'N}\|P_r F\|_2$，再用[插值稿的闭球分离](interpolation.md#hilbert-空间形式)得 (2)。取 $N$ 为 (1) 中对数比的充分小固定倍数向下取整，倍数不够时用半空间原界，得 (1)。

例如[插值稿 (3)](interpolation.md)的正则化二次式由此至多
$C_{m,r}\tau^{-1}(1+\log(1/\tau))^{-1/2}$，$0<\tau<1$。在 (2) 代 $F=X^{\otimes m}(u)$，按 $N$ 为 $\log(1/\tau)$ 的小固定倍数选择即可。该改进仍未达到所需的 $O_\eta(\tau^{-\eta})$。

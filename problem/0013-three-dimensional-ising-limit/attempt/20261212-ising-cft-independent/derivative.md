# 交叉端点的各阶吸收矩

采用[固定转移 (1)–(3)](martin.md)、[角首幂 (1)–(5)](length.md)、[联合减法 (1)](joint.md)及[统一低端尾 (1)](spin.md)。$S=4m^2$，$v$ 是实能量平方，$t$ 是动量转移。$n\ge2$ 为偶数。定义
$$
       C_n=\frac{4^n L_n^2}{16\sqrt S},\qquad
       F_n(t)=[z^n] A(c(t)+z,t,c(t)-z),\qquad c(t)=(S-t)/2 .
$$
这里 $L_n$ 是第 $n$ 个分波的首幂系数。令 $x\downarrow0$。有
$$
 \boxed{\quad
      \int_S^\infty v^{-n-1}\partial_t^k D(v,S-x)\,dv
       \ \begin{cases}
          \text{趋于有限值},&0\le k<n,\\
          \sim n! C_n\,\log(S/x)/2,& k=n,\\
          \sim n! (k-n-1)! C_n\,x^{n-k}/2,&k>n .
       \end{cases}
        \quad}
 \tag{1}
$$
$k<n$ 时可在积分中取到 $t=S$，用单调极限读。每个 $k$ 的结果首先是对固定 $n$ 的渐近。还有共同常数 $B$ 给
$$
 \begin{aligned}
       &\int_S^\infty v^{-n-1}
                  [w^k]D(v,S+w)\,dv \le B^{n+1},\qquad k<n,\\
       &\int_S^\infty v^{-n-1}
                  [w^{n+1}]D(v,S-x+w)\,dv \le B^{n+1}/x,
                                     \quad 0<x<x_0 .
 \end{aligned}
 \tag{2}
$$
第一行的系数解释同上，不预置 $D$ 在闭端以外全纯。

## 先沿低能切口求系数

在 $t$ 靠近 $S$、$z$ 靠近零时，[联合减法 (1)](joint.md)以 $t$ 为第一枚通道，只有 $P(t,c(t)+z)$ 需要保留。可在它的积分中把第二参数换为 $c(v)+z$，理由是两值之差除以 $v-t$ 为普通全纯差商，在该小域一致有界。故有
$$
     F_n(t)=B_n(t)+\frac1\pi\int_0^\eta
                        \frac{d_n(y)}{S+y-t}\,dy,\qquad
     d_n(y)=[z^n]D(S+y,-y/2+z),\qquad
     |B_n(t)|\le B^{n+1}
 \tag{3}
$$
最后上盖在固定的 $|t-S|<\eta_1$ 同时成立，$B_n$ 在该圆全纯。可先缩小 $\eta$，省去的低段上部仍为全纯余项。

由[吸收角展开](martin.md)及[低端平方 (5)](length.md)，$D(S+y,-y/2+z)$ 的第 $\ell$ 次项为 $I_\ell(S+y) T_{|\ell|}(2z/y)$。对每枚非零偶数 $\ell$，由[统一低端 (1)](spin.md)、[固定首幂 (1)](length.md)及实际酉性可取统一的
$$
                       I_\ell(S+y)\le B_0^{|\ell|+1} y^{2|\ell|}.
$$
对 $|\ell|\ge n$，Chebyshev 系数至多 $B_1^{|\ell|+1} y^{-n}$。取 $\eta$ 充分小，首两项 $\ell=\pm n$ 的总贡献是 $4^n y^{-n} I_n(S+y)$，其余合计至多 $B_2^{n+1} y^{n+4}$。于是
$$
            d_n(y)\sim C_n y^n,\qquad
            |d_n(y)|\le B_3^{n+1}y^n .
 \tag{4}
$$
首式按固定 $n$，$C_n$ 严格正。不要求高于首幂的各项系数为正。

对 (3) 求 $k$ 次导数，有积分核 $k!/(y+x)^{k+1}$。$k<n$ 直接可积，$k=n$ 给 $n! C_n\log(S/x)/\pi$ 的首项。$k>n$ 令 $y=xr$，用
$\int_0^\infty r^n(1+r)^{-k-1}\,dr=n!(k-n-1)!/k!$
得首项 $n!(k-n-1)! C_n x^{n-k}/\pi$。由 (3)–(4)，$[w^k]F_n(S-x+w)$ 的模在 $k<n$ 时至多 $B_4^{n+1}$，在 $k=n$ 时另付 $1+\log(S/x)$，在 $k=n+1$ 时另付 $1/x$，对 $0<x<x_0$ 一致。

## 再沿全实能量求同一份导数

由[实三角形 (2)](center.md)，
$$
                  F_n(t)=\frac2\pi\int_S^\infty
                           \frac{D(v,t)}{(v-c(t))^{n+1}}\,dv .
 \tag{5}
$$
对 $0<t<S$ 可逐阶微分，吸收项的全部导数非负。对每个固定 $n$ 从 $k=0$ 归纳。若导数有至少一枚落在权上，则相应项的模由较低阶导数积分乘固定常数控制，因为 $v-c(t)\ge v/2$。在 $k<n$ 各项有界，在 $k\ge n$ 该类项均为较低阶增长。最高项上的 $(v-c(S-x))^{-n-1}$ 与 $v^{-n-1}$ 之比为 $1+O_n(x)$ 一致于 $v$。比较上节的常数并用单调收敛得 (1)。

为了不让上述固定阶归纳损失 $n$ 的控制，取 $t_0=S-x,\ a=v-x/2,\ \lambda=1/S$。在取系数之前将 (5) 乘 $(1-\lambda w)^{-n-1}$，$t=t_0+w$。组合后的权恰为
$$
    a^{-n-1}
      \left(1-(\lambda-1/(2a))w
                            -\lambda w^2/(2a)\right)^{-n-1}.
$$
所有 Taylor 系数非负，常数项至少 $v^{-n-1}$。因此只保留该常数项即可控制 (2) 左端。右端乘子的前 $n+2$ 个系数至多 $B_5^{n+1}$，配合 (3)–(4) 后所列的三段上盖即得 (2)，第一行再令 $x\downarrow0$。这一乘子保证全程不需控制某个实部的符号。

## 每个有界实能量段都可越过闭端

取 $n$ 为严格大于 $k$ 的最小正偶数，故 $n\le k+2$。由 (2) 第一行，存在 $\delta>0$，
$$
       \boxed{\qquad
            \int_S^\infty v^{-3}D(v,S+\delta/v)\,dv<\infty .
                         \qquad}
 \tag{6}
$$
确实展开 $D$ 的非负系数，$v^{-3-k}\le C v^{-n-1}$，再对 $k$ 求几何和。按 Tonelli，所读的 $D(v,S+\delta/v)$ 等于原来的非负 Chebyshev 和，且在任意有界能量段对复转移 $|t|<S+\delta/v$ 有同一控制。式 (1) 的所有发散因此必来自任意固定有界能量段以外的部分。

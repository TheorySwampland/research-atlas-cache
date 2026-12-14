# 真长度矩的逐阶上界与实热临界和式

## 1　先取得一个方向

采用[实热稿第 3 节](coneflow.md)和[角能量稿第 1 节](coneupper.md)的正磁权与同一增广网。另用 02 [长度乘子 (1)][symbol]、03 [抛物线稿 (3)][par]。保留全部上游候选前提。本页先不设整锥损失有限。令
$$
 \begin{split}
 a_n&=\frac{\langle w_1,Q^n w_1\rangle}{N(\delta)_n},
 \qquad b_n=\frac{(\delta)_n}{n!},\qquad n=0,1,\ldots,\\
 h(y)&=\|\mathbf m(iy)\|^2,\qquad
 \mathcal A(y)=A[\mathbf m(iy)]\ge0,\qquad y>0.
 \end{split}
$$
$(\delta)_n$ 是上升阶乘，$Q$ 是真长度平方，$w_1$ 是实 Gaussian 磁波。这里测的是虚频率，和[上轮实轴角能量](coneupper.md)有区别。$a_0=1$，参考长度尾比较给 $0\le a_n\le1$。

**候选定理。** 存在 $\lambda\in[0,1]$，使
$$
 \boxed{\begin{aligned}
 a_{n+1}-a_n&=-\frac{\mathcal A(n)}{(n+1)^2}+O(n^{-2}),\\
 \lambda&=\lim_{n\to\infty}a_n=\lim_{y\to\infty}h(y)=A_\infty/N,\\
 a_n-\lambda&=\int_n^\infty\frac{\mathcal A(y)}{(1+y)^2}\,dy+O(n^{-1}).
 \end{aligned}}                                                     \tag{1}
$$
误差常数可取一致。特别，逐阶正变差的尾和至多 $C/n$，$a_n+C'/n$ 在 $n\ge1$ 非增。即使不先假设 $K_*<\infty$，也有
$\int_1^\infty (1+y)^{-2}\mathcal A(y)dy<\infty$。
在固定场，$a_n=1$，$\mathcal A(n)=\nu^2$，故第一行的误差不能直接丢掉。

**证明。** 在 02 [参考高斯变换 (3)][scalar]的对数长度坐标 $x=\log r$ 中输入是 $f_0(x)=\exp(\delta x-e^{2x}/2)$。置 $f_n(x)=e^{nx}f_0(x)$，$k(t,y)=\|\mathbf m(t+iy)\|^2$。当 $n\ge1$，长度零部分不贡献。由乘子表示，
$$
 a_n=\int k(t,n)d\beta_n(t),\qquad
 d\beta_n(t)=\frac{|\widehat f_n(t)|^2}{2\pi N(\delta)_n}\,dt.
$$
确实，对光滑紧支输入，把 Fourier 反变换的积分线抬到 $\Im z=n$，乘子解析收缩且输入的变换在闭带上快速降。底边可先在 $\Im z=\epsilon$ 取，再在分布中趋零。随后在普通与乘 $e^{nx}$ 两种平方范数同时逼近 $f_0$，用乘法算子闭性即得上式。

$\beta_n$ 为偶概率。记 $l=n+\delta$，$u=e^{2x}$ 在 $|f_n|^2$ 归一律下服从 $\operatorname{Gamma}(l,1)$。由
$f_n'=(l-u)f_n$、$f_n''=((l-u)^2-2u)f_n$ 与 Plancherel，
$$
     \int t^2d\beta_n=l,\qquad \int t^4d\beta_n=O(l^2).
$$
乘子的 Cauchy 界使 $k$ 的任意固定 $j$ 阶偏导为 $O_j(y^{-j})$，一致于实 $t$。于是
$$
       a_n=h(n)+\tfrac12(n+\delta)k_{tt}(0,n)+O(n^{-2}).             \tag{2}
$$
中间校正项的相邻差为 $O(n^{-2})$。

写 $r(y)=\mathbf m(iy)$。取 03 抛物线稿 (3) 在 $z=iy$ 与 $r(y)$ 配对的实部，一次联络项恰消去，得到
$$
 \mathcal A(y)=(y+1)^2 h(y)
       -((y+1)^2-\nu^2)\Re\langle r(y),r(y+2)\rangle .
$$
对 $y\ge1$ 有 $r(y+2)=r(y)+2r'(y)+O(y^{-2})$，故
$$
          h'(y)=-\frac{\mathcal A(y)}{(1+y)^2}+O(y^{-2}).           \tag{3}
$$
这给出 $h$ 的极限和积分尾公式。再用 $h''(y)=O(y^{-2})$ 及 (2) 得逐阶式。

最后，令 $x=(1+c)^{-1}$。实热稿的母函数为
$$
          F(1,c)=N\sum_{n\ge0} b_n a_n x^n,\qquad
                     \sum_{n\ge0}b_n x^n=(1-x)^{-\delta}.
$$
因 $a_n\to\lambda$，乘 $c^\delta$ 后趋 $N\lambda$。按伸缩，左边乘 $c^\delta$ 是 $F(1/c,1)$，其极限为 $A_\infty$。这证完 (1)。

## 2　实热临界能量的绝对求和

同样的前提下，实热稿的 $D_E$ 满足
$$
 \boxed{\begin{aligned}
     D_E&=\delta N\sum_{n\ge0}b_n(a_n-\lambda),\\
     D_E<\infty&\iff \int_1^\infty y^{\delta-2}\mathcal A(y)\,dy<\infty .
 \end{aligned}}                                                     \tag{4}
$$
第一式的负部恒可和，有限时绝对收敛。更定量地，设
$$
 B(y)=\frac{\Gamma(\lfloor y\rfloor+1+\delta)}
                {\Gamma(1+\delta)\Gamma(\lfloor y\rfloor+1)}-1.
$$
则有
$$
   \frac{D_E}{\delta N}
    =\int_1^\infty\frac{B(y)\mathcal A(y)}{(1+y)^2}dy
       +1-\lambda+\sum_{n\ge1} b_n
           \left(a_n-\lambda-\int_n^\infty
                          \frac{\mathcal A(y)}{(1+y)^2}dy\right).
$$
最后一级数截到 $m$ 的尾误差为 $O(m^{\delta-1})$。

**证明。** [实热稿 (6)](coneflow.md) 给
$F(1,c)-N\lambda c^{-\delta}\to D_E/\delta$，允许无穷大。将 $c^{-\delta}$ 换为 $(1-x)^{-\delta}$ 只差 $O(c^{1-\delta})$。由 (1) 和 $b_n=O(n^{\delta-1})$，级数负部可和，正部可取单调极限。对积分尾换序，利用 $\sum_{n=1}^{\lfloor y\rfloor} b_n=B(y)\asymp y^\delta$ 即得。

因此[条带稿 (1)](coneflowstrip.md)里临界伸缩谱的总量可从真长度的逐阶矩直接求得。其临界指数矩则由[实频和式 (1)](coneuppersecond.md)决定。实频和虚频上的两个有限性门槛没有在这里混同。

## 3　由角联络消去得到全核极限及尖锐逐阶式

本节仍**不设整锥损失有限**。可以把 (1) 的一阶误差算清，
$$
 \boxed{\begin{aligned}
    (n+1)^2(a_{n+1}-a_n)&=\nu^2\lambda-\mathcal A(n)+o(1),\\
    a_n-\lambda&=
         \int_n^\infty \frac{\mathcal A(y)-\nu^2\lambda}{(1+y)^2}\,dy
                            +o(n^{-1}).
 \end{aligned}}                                                     \tag{5}
$$
故 $\liminf n(a_n-\lambda)\ge-\nu^2\lambda$。若 $\liminf_{n\to\infty}\mathcal A(n)>\nu^2\lambda$，则真实矩最终严格逐阶下降。

先看全核。固定 $s,t>0$，记
$$
 U_Y(s,t)=\langle r(sY),r(tY)\rangle,\qquad
 I(Y)=\int_Y^\infty\mathcal A(u)u^{-2}du.
$$
则 $U_Y$ 在 $1\le Y<\infty$ 有有限总变差，且
$$
   \int_T^\infty|\partial_Y U_Y(s,t)|\,dY
        \le C_{s,t}\left(T^{-1}+\sqrt{I(sT)I(tT)}\right)           \tag{6}
$$
对 $T\ge\max(1,1/s,1/t)$ 成立。常数对 $s,t$ 内紧局部一致。

事实上，03 抛物线稿的向量递推给出型对偶中的等式
$$
 y r'(y)=-i C r(y)-\frac{A r(y)}{2(y+1)}+e(y),\qquad
                          \|e(y)\|\le C_0/y .
$$
右端前两项按型理解，但余项是普通向量。由
$$
   (A+2i(y+1)C)r(y)
     =\nu^2 r(y)-((y+1)^2-\nu^2)(r(y+2)-r(y))
$$
除以 $2(y+1)$，用 $r'=O(y^{-1})$、$r''=O(y^{-2})$ 即得。两槽同步伸缩时 $C$ 因 Hermitian 性严格消去，
$$
 Y\partial_Y U_Y(s,t)
   =-\left(\frac1{2(sY+1)}+\frac1{2(tY+1)}\right)
                    A(r(sY),r(tY))+O_{s,t}(Y^{-1}).
$$
对正型用 Cauchy，再对 $Y$ 积分用 Cauchy，得 (6)。不必把 $C$ 实现成能独立生成酉群的算子。

由此，开上半平面两变量上的
$$
       \langle \mathbf m(Yz),\mathbf m(Yw)\rangle
              \longrightarrow K(z,w)
$$
局部一致且收敛可取任意阶导数。理由是对第一槽反全纯、第二槽全纯，核有界，(6) 已在两条虚轴的乘积上唯一决定极限。$K$ 为正核，满足 $K(az,aw)=K(z,w)$，$a>0$。若另有 $K_*<\infty$，则 02 [缩窄窗 (1)][kernel] 早已给出极限的剩余谱表示。这里的新输入是两正虚轴的总变差估计以及去除 $K_*<\infty$，不对无穷损失时的实边作点态断言。

写
$$
   K(i e^u,i e^v)=G(v-\bar u),\qquad
        |\Im u|,|\Im v|<\pi/2.
$$
在实 $u,v$ 上由尺度不变性成立，取 $G(z)=K(i e^{-\bar z/2},i e^{z/2})$，再由全纯延拓即得。$G$ 在 $|\Im z|<\pi$ 全纯，实轴上实偶，$G(0)=\lambda$。由正性 $|G|\le\lambda$ 于实轴。记 $\gamma=-G''(0)\ge0$。若 $K_*<\infty$，它就是 02 剩余谱 $\rho$ 的 $\int p^2 e^{-\pi p}d\rho(p)$。对上面的核极限取导数，有
$$
 \begin{split}
  y^2\Re\langle r(y),r''(y)\rangle&\to-\gamma,\qquad
                 y^2 h''(y)\to0,\\
 y^2 k_{tt}(0,y)&\to4\gamma,\qquad
 y^3 k_{tty}(0,y)\to-8\gamma.
 \end{split}
$$
第二行用 $k(Yb,Ya)\to G(-2i\arctan(b/a))$，$a>0$。将 $r(y+2)$ 的 Taylor 展开保留到二阶，三阶余项为 $O(y^{-3})$，在 (3) 得
$$
    h'(y)=\frac{-\mathcal A(y)+\nu^2\lambda+2\gamma+o(1)}{(1+y)^2}.
$$
积分后用 (2) 加回 $2\gamma/n+o(n^{-1})$，证明 (5) 第二行。

为得到逐阶式，把 (2) 校正到四阶。按上述 Gamma 表示，
$\int t^4d\beta_n=3l^2+2l$ 且 $\int t^6d\beta_n=O(l^3)$，后一式用
$f_n'''=((l-u)^3-6u(l-u)-4u) f_n$ 和 Gamma 六阶中心矩 $O(l^3)$。故 (2) 的余项可改为
$$
     (3l^2+2l)k_{tttt}(0,n)/24+O(n^{-3}) .
$$
此项相邻差为 $O(n^{-3})$，而二阶项相邻差由上面两个极限为 $-2\gamma/n^2+o(n^{-2})$。$h(n+1)-h(n)=h'(n)+o(n^{-2})$，故 $2\gamma$ 恰消去，得到 (5) 第一行。

## 4　临界指数两侧的热渐近

例如仅在附加增长假设
$$
    \int_1^T\mathcal A(y)dy\sim c_* T^{1+\zeta},
                \qquad c_*>0,\quad 0<\zeta<1
$$
下，记 $b_*=c_*(1+\zeta)/(1-\zeta)$。由分部积分及 (1)，$a_n-\lambda\sim b_*n^{\zeta-1}$。取 $t\to\infty$，有
$$
 F(t,1)-A_\infty=
 \begin{cases}
 \displaystyle
  \frac{N b_*\Gamma(\zeta-\nu)}{\Gamma(\delta)}
                  t^{\zeta-1}(1+o(1)),&\zeta>\nu,\\[4pt]
 \displaystyle
       \frac{N b_*}{\Gamma(\delta)}t^{-\delta}\log t\,(1+o(1)),
                                &\zeta=\nu,\\[4pt]
 \displaystyle
        \frac{D_E}{\delta}t^{-\delta}
          +\frac{N b_*\Gamma(\zeta-\nu)}{\Gamma(\delta)}
                  t^{\zeta-1}+o(t^{\zeta-1}),&\zeta<\nu .
 \end{cases}
$$
证明取 $x=t/(t+1)$，用第 1 节母函数乘 $t^{-\delta}$。$\lambda$ 基准项与 $A_\infty$ 差 $O(t^{-1})$。余项系数 $b_n(a_n-\lambda)$ 渐近于 $b_*n^{\zeta-\nu-1}/\Gamma(\delta)$。令 $h=-\log x\sim1/t$。第一、三行分别用网格 $h$ 作 Riemann 和，极限积分为 $u^{\zeta-\nu-1}$ 乘 $e^{-u}$ 或 $e^{-u}-1$。第三行先扣 (4) 的总和，所得积分分部一次为负的 $\Gamma(\zeta-\nu)$。两种被积函数皆绝对可积，零端和无穷端用对应幂界即可。中间情形用 $\sum x^n/n=-\log(1-x)$。

这里的一侧可和控制发生在**同一正权直积分的长度矩阶数**上。它约束热流的真实次项，未控制单条实际临界轨道的伸缩总变差，亦未迫使 $\lambda=1$。

[symbol]: ../../20261211-ising-c4-02-entropy/loss/symbol.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[par]: ../../20261211-ising-c4-03-even-channel/support/parabola.md
[kernel]: ../../20261211-ising-c4-02-entropy/loss/kernel.md

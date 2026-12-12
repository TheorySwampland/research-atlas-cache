# 高能区的一份角动量分布由低端确定

仍取[交叉端点](derivative.md)及[角权 (1)–(5)](weight.md)的全链前提。严格升温零场，同一实际欧氏磁分支。记 $S=4m^2$，$v$ 为真实总能量平方，$\ell$ 为偶角动量，$R\to\infty$ 只表示能量平方的观察尺度。取
$$
      y=v/R,\qquad r=\frac{|\ell|}{\sqrt S\,v^{3/2}},\qquad
      W_\ell(v)=I_\ell(v)\cosh\!\left(\ell\,
                       \operatorname{arcosh}\!\left(1+\frac{2S}{v-S}\right)\right).
$$
**结论**。对任意连续紧支测试 $\psi$ 于 $0<y,r<\infty$，
$$
 \boxed{\quad
        \lim_{R\to\infty}\int_S^\infty
          \sum_{\ell\in2\mathbb Z} W_\ell(v)\,\psi(y,r)\frac{dv}{v}
                  =\int_0^\infty\!\int_0^\infty
                         \psi(y,r)\,H(r)\,dr\frac{dy}{y},
              \quad}
 \tag{1}
$$
$$
 \boxed{\quad
         H(r)=\frac{1}{2\pi^2\sqrt S}
                   \int_S^\infty\!\int_S^\infty
                         D(v,S)D(u,S)e^{-4vu r}\,dv\,du>0 .
       \quad}
 \tag{2}
$$
$D$ 是[全能量吸收的 Chebyshev 展开](martin.md)，其端点密度已由[全部低能角首幂 (4)](length.md)确定。$H$ 是实解析、严格完全单调函数，且
$$
                   H(r)\sim \frac{8\pi^2}{S^{3/2}}\,
                              \frac{e^{-4S^2 r}}{r^2\log^4 r}
                                  \qquad(r\to\infty).
 \tag{3}
$$
这里 $r$ 的对数可用任意固定单位无量纲化。测试空间避开 $r=0$，该处会有较低角动量另行贡献。本结果为局部能量平均，未假定点态的高能渐近、交换双切口、散射全谱完备性或高能酉等式。

## 先用便于取矩的变量

在[角权稿](weight.md)的 $\omega$ 下，$b=v r$。令 $\tau=b/R$。将
$$
                          \tau r^2\,d\omega
$$
推到 $(\tau,r)$ 的闭正象限，记为 $\mu_R$。先乘 $e^{-\tau}$ 成为有限测度。对 $a>0$ 及所有正偶数 $n$，由[角权 (1)](weight.md)，
$$
     \lim_{R\to\infty}\int e^{-a\tau} r^{n-2}\,d\mu_R
         =\frac{K_n}{a},\qquad
                      K_n=\frac{n!\,4^n L_n^2}{32\sqrt S}.
 \tag{4}
$$
用其中 $a/2$、$n+2$ 两个上盖控制任一测试的两种尾。特别地，$e^{-\tau}\mu_R$ 质量有界且紧，任一弱极限还原 $e^\tau$ 后为局部有限测度 $\mu$，且仍满足 (4) 的积分等式。对 $a<1$ 也可先作截断再用 $a/2$ 那一份一致可积性，故没有丢失 Laplace 参数。

由[角首幂 (1)](length.md)，
$$
   K_n=\frac{n!}{8\pi^2\sqrt S}\int_S^\infty\!\int_S^\infty
              \frac{D(v,S)D(u,S)}{(4vu)^n}\frac{dv}{v}\frac{du}{u}
                =\int_0^\infty r^{n-2} r^2 H(r)\,dr .
 \tag{5}
$$
第二个等式用 $\int_0^\infty r^n e^{-4vu r} dr=n!/(4vu)^{n+1}$。一切按非负积分。特别地 $r^2 H(r)$ 在原点可积。$K_n\le C^{n+1} n!$。因此对每个 $a>0$，$\int e^{-a\tau}\mu(d\tau,dr)$ 和 $a^{-1} r^2 H(r)\,dr$ 是同一有限测度。确实偶次矩相同，取 $\cosh(c r)$ 的级数得某个严格正指数矩，余弦变换在零点有相同的收敛 Taylor 展开，可沿实轴延拓，再对称化用 Fourier 唯一性。此论证同时排除 $r=0$ 的残留原子。

对 $r$ 的任意连续紧支测试再用 $\tau$ 的 Laplace 唯一性，得
$$
                      \mu(d\tau,dr)=d\tau\, r^2 H(r)\,dr .
 \tag{6}
$$
例如先乘 $e^{-\tau}$，再用 $e^{-\tau}$ 的所有整幂及多项式逼近即可。特别没有 $\tau=0$ 的残留原子。每一子列的弱极限均已确定。内域 $y=\tau/r$，$d\tau=r\,dy$，将 (6) 除回 $\tau r^2$ 得 (1)。

## 尾常数及未加权时的指数率

由[闭端可积 (3)](length.md)，在 $r>0$ 上 (2) 的微分和复小域延拓均可逐项进行。正密度在 $(S,S+\eta)$ 有质量，得严格完全单调。$v$ 或 $u$ 大于 $S+\eta$ 的部分对大 $r$ 另付严格指数。其余在 (2) 令
$$
                   v=S+\frac{x}{4S r},\qquad
                   u=S+\frac{z}{4S r}.
$$
指数变为 $-4S^2 r-x-z-xz/(4S^2r)$。由[首项 (5)](length.md)，每枚 $D$ 乘 $\log^2 r$ 在固定 $x,z>0$ 时趋于 $32\pi^2m$，在 $x,z\le\sqrt r$ 一致有界，余段由 $e^{-x-z}$ 支配。因 $m^2=S/4$，得到 (3)。

任取 $0<a_1<a_2$、$0<d_1<d_2$。所有这些矩形上的加权质量均由 (1) 趋于严格正的有限值，边界无质量。去掉权则有
$$
    \boxed{\quad
       \lim_{R\to\infty}\frac1R\log
           \int_{a_1R}^{a_2R}
                   \sum_{d_1<|\ell|/(\sqrt S\,v^{3/2})<d_2}
                                  I_\ell(v)\,\frac{dv}{v}
                            =-2S a_1 d_1 .
        \quad}
 \tag{7}
$$
因为 $\alpha(v,S)=2\operatorname{arctanh}\sqrt{S/v}$，在该矩形上
$$
       |\ell|\alpha(v,S)
               =2S R y r+\tfrac23 S^2 r+O(1/R)
$$
一致。全矩形给上盖，在最小角落内取任意小的固定子矩形再用 (1) 给反向下盖。这是对物理吸收部分的断言，其范围包括一切散射通道的损失。

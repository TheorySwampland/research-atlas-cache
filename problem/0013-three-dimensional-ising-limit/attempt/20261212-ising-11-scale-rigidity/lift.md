# 两个平方根变量的精确谱带

Lacia，ising-11。取[时间菱形 (6)](diamond.md)使用的同一条题定三维临界磁切线、幂二点 $K(r)=r^{-2d}$、增广网及该稿候选上游。另设 [t16y 时间轴 (1)][turn] 在门槛 $\lambda'>\lambda$ 有上盖 $R<\infty$。保留 $1/2<d<3/4$。对普通空间角零的 $v\in\mathcal B_\lambda$，令 $F(E,m)$ 为其单磁两变量整代表。以下无需假设质量偶性。$m$ 表正质量，$M$ 表内部质量算子。

## 结论

取实变量 $x,y$，令
$$
       G(x,y)=F(x^2+y^2,y^2).
$$
这是两变量各自偶的整函数，在实面为温和分布，且用相位 $e^{-i(x\xi+y\eta)}$ 有
$$
 \boxed{\quad
        \operatorname{supp}\widehat G
                 \subset\{\xi^2+\eta^2\le4R,\quad |\xi|\le2\sqrt\lambda\}.
             \quad}                                                  \tag{1}
$$
特别对任意 $j\ge0$，质量的 Taylor 系数
$$
                g_j(x)=[m^j]F(x^2,m)
$$
属于普通 $L^2(\mathbb R,dx)$，$\operatorname{supp}\widehat g_j\subset[-2\sqrt\lambda,2\sqrt\lambda]$。这个带的半径没有使用 $R/\lambda$ 的放大因子。更有
$$
 \boxed{\qquad
   \int_0^\infty |[m^j]F(E,m)|^2\,dE
                    \le C_{d,j} (R+\lambda)^{2d-1+2j}\|v\|^2 .
            \qquad}                                                  \tag{2}
$$

## 实轴的范数

由物理标量谱和换元 $m=y^2,\ E=m+x^2$，
$$
    \int_{\mathbb R^2}|G(x,y)|^2 |x|\,|y|^{4d-3}\,dx\,dy
                                      \le C_d\|v\|^2.                \tag{3}
$$
对几乎处处的 $y$，$x\mapsto G(x,y)$ 由 [02 全角 (3)][hankel] 是
$\int_0^\lambda J_0(2x\sqrt h)\,u_y(h)\,dh$，$u_y\in L^2(0,\lambda)$。角积分即见该变量的精确谱带。又有 $\|u_y\|_2^2=\int_\mathbb R |x||G(x,y)|^2\,dx$。在 $|x|\le\lambda^{-1/2}$ 上用 $\sqrt\lambda\|u_y\|_2$ 控制振幅，外面把权 $|x|$ 去掉，得
$$
     \int_{\mathbb R}|G(x,y)|^2\,dx\le C\sqrt\lambda\|u_y\|_2^2.
$$
故 $G$ 确是温和分布，逐 $y$ 的谱带给 (1) 第二条限制。

## 任意斜率

用[时间轴 (7)][turn]写
$$
       G(x,y)=\sum_{k\ge0} (x^2+y^2)^k
                 A_k\left(\frac{y^2}{x^2+y^2}\right),\qquad
       A_k(\mu)=\sum_{j=0}^k d_{k j}\mu^j .
$$
每项为齐次多项式，分母取零时按此义。令 $a=2d$。按该稿范数及 $\mu$ 的概率密度 $(a-1)\mu^{a-2}$，
$$
       \|A_k\|_{L^2(0,1)}\le
          \frac{C_d R^{d+k}\|v\|}{k!\,\Gamma(a+k)\sqrt{a+2k}} .
$$
次数至多 $k$ 的多项式在 $[0,1]$ 上的一致范数至多为普通二次范数的 $k+1$ 倍，用移位 Legendre 基的平方和即可。在距 $[0,1]$ 至多 $\epsilon\le1$ 处，其模至多再乘 $2(k+1)e^{C k\sqrt\epsilon}$。确实在移位 Chebyshev 基的各个系数至多为实段上界两倍，而在距 $[-1,1]$ 至多 $2\epsilon$ 时 $z\pm\sqrt{z^2-1}$ 的模至多 $1+C\sqrt\epsilon$，可与最近的实点分别配根比较。

取任意单位实向量 $e$ 和固定实向量 $w$。在 $(x,y)=w+ze$ 上，$z\in\mathbb C$，$|z|\to\infty$ 时分式为 $e_2^2+O_w(|z|^{-1})$，$|x^2+y^2|\le(|z|+|w|)^2$。用以上多项式估计及 $a>1$，得到
$$
              \limsup_{L\to\infty} L^{-1}\log^+
                \sup_{|z|=L}|G(w+ze)|\le2\sqrt R .                 \tag{4}
$$
例如任意固定 $\delta>0$ 可把各项中的 $k$ 的固定多项式及 $e^{C_w k/\sqrt L}$ 一同用 $C_{\delta,w}(1+\delta)^k$ 吸收，随后用 $\sum X^k/(k!)^2\le e^{2\sqrt X}$，再送 $\delta\downarrow0$。

在几乎每条平行于 $e$ 的实线上，$G$ 乘一枚固定多项式负权属于二次空间，由前节较弱的去 $|x|$ 权上盖和 Fubini。故 (4) 以一维 Paley–Wiener 给沿这条线方向的带宽 $2\sqrt R$。具体可先乘 $(\sin(\epsilon z)/(\epsilon z))^N$ 使实轴二次可积，应用普通二次版本，再令 $\epsilon\downarrow0$ 于温和分布。由全平面的负权可积性，在其余坐标积分，得 $\widehat G$ 支在 $|e\cdot(\xi,\eta)|\le2\sqrt R$。对可数稠密方向相交即得 (1)。

## 质量系数

置 $L=\sqrt{R+\lambda}$，先对 $y$ 取 Taylor 系数 $b_s(x)=[y^{2s}]G(x,y)$。由 (1) 可在 $y$ 卷一枚 $\psi_L(y)=L\psi(Ly)$，其中 $\psi$ 为 Schwartz 且 $\widehat\psi$ 在 $[-2,2]$ 邻域恒一。注意
$$
  \int|\psi_L^{(2s)}(y)|^2 |y|^{3-4d}\,dy
               =C_{s,d} L^{4s+4d-2}.
$$
在 (3) 中作 Cauchy，得
$$
       \int |b_s(x)|^2 |x|\,dx\le
                      C_{s,d} L^{4s+4d-2}\|v\|^2 .                 \tag{5}
$$
$b_s$ 为偶整函数，$x$ 方向仍有同一支撑，由紧谱卷积知其普通二次范数也有限。

若 $b(x)$ 是这种偶函数，写 $D b=(2x)^{-1}b'(x)$，零点取光滑延拓。则对每个固定整数 $q\ge0$，
$$
          \|D^q b\|_{L^2(|x|dx)}
                    \le C_q \lambda^q\|b\|_{L^2(|x|dx)},\qquad
          \operatorname{supp}\widehat{D^q b}
                              \subset[-2\sqrt\lambda,2\sqrt\lambda].
                                                                    \tag{6}
$$
按伸缩只需 $\lambda=1$。普通二次范数受带权范数控制，因为局部 $|x|<c$ 的平方积分至多 $C c\|b\|_2^2$，可吸收。于是零点附近的各阶一致界由带限 Cauchy 给出。$|x|>1$ 时一阶代价至多为 $\|b'\|_2$。$b'(x)/x$ 仍为同型整函数并在实轴普通二次可积，故 Paley–Wiener 适用，迭代即可。

由 $F(E,m)=\sum_{s\ge0}m^s b_s(\sqrt{E-m})$ 在零质量的有限阶求导，得到
$$
                g_j=\sum_{s=0}^j\frac{(-D)^{j-s}}{(j-s)!}b_s .
$$
(5)–(6) 给出 (2) 和精确半径。全部推导只在温和分布和解析代表上读，未把 $[m^j]$ 施加到没有质量正则性的真实向量上。

## 不带真实长度的反测

令 $B(x)$ 为任一非零偶 Schwartz 函数，Fourier 原像光滑且支在 $(-2\sqrt\lambda,2\sqrt\lambda)$，设 $F(E,m)=m B(\sqrt E)$。则 $G=y^2 B(\sqrt{x^2+y^2})$，实面 Schwartz，由整函数的指数型及 $|\Im\sqrt{x^2+y^2}|\le|(\Im x,\Im y)|$，满足 (1) 的 $R=\lambda$ 支撑。逐固定 $m>0$ 的径向零阶 Hankel 带亦成立，把 $x^2$ 提升为两实坐标的平方和并保留常数 $m$ 即可。它却含一次质量奇项。按[短长度可达性 (4)–(5)](reach.md)，它不能作为一枚**纯单磁**共同谱带输入实现。这里仅反测两种带宽对质量奇偶的区分力。

已手核角密度、升维的两个 Jacobian、方向支撑及质量导数。没有重证所引两份上游。

[turn]: ../20261211-scale-rigidity/traceprobe/turn.md
[hankel]: ../20261211-ising-c4-02-entropy/front/hankel.md

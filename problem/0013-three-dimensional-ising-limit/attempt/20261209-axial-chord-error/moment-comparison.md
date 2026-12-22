# 用原三距离和滑动红外界严格压低带号部分和

取 $T=\log N$、$\chi_N=\sum_{\lVert z\rVert_\infty\le N}G(z)$，记三个原轴点给出的矩及同尺度的轴向份额为

$$
x=\frac{q(2N)}{q(N)},\qquad y=\frac{q(3N)}{q(N)},\qquad
v=y-x^2,\qquad h_N=\frac{N^3 q(N)}{\chi_N}.
$$

下面证明对每个 $N\ge2$ 有

$$
\boxed{\quad E(N)\le C+K\log q(N)
        +(\log N)\big[\mathcal U(x,y)-c\,h_N v^2\big].\quad} \tag{1}
$$

这里 $c>0,C<\infty$ 为模型常数，$K=\frac12\log2\,\log(3/2)$。$\mathcal U$ 是只按 $x,y$ 计算的显式函数，也是所有正转移谱在这两个矩下对末端斜率的精确上确界。原格磁化率从这个上确界再扣去一项。在正比例的整段格距上，扣除额至少为 $c_1\log N$。这些结论只使用已发表的原格输入。

## 提取有号边界的斜率

在 $q(j)=\int z^j\,d\nu(z)$ 中按 $z^N/q(N)$ 倾斜，令 $X=z^N$，$M(s)=E[X^s]$。于是 $M(0)=1,M(1)=x,M(2)=y$。多项式两侧界排除了单一转移特征值以及 $z=1$ 的原子。$0<x<1$，$x^2<y<x$。令 $d=\log3$，$k$ 为前文面积等于 $K$ 的三角核。用 $p=0$ 的带号边界等式，在 $\int k f'$ 上分部积分，并令 $s=e^u-1$，得

$$
\begin{aligned}
E(N)&=C_0+K\log q(N)+\int_0^d k(u)\log M(e^u-1)\,du
               +T\,\mathcal L(M)+O((1+T)^2/N),\\
\mathcal L(M)&=(1-\theta)\int_0^1\frac{\log M(s)}{1+s}\,ds
                      -\theta\int_1^2\frac{\log M(s)}{1+s}\,ds . \tag{2}
\end{aligned}
$$

两段的常数项消去，因为 $(1-\theta)\log2=\theta\log(3/2)$。第一行未乘 $T$ 的积分介于 $K\log y$ 和零之间。[原整数部分和的边界等式 (2)](signed-endpoint.md)

## 在同一组矩上确定最大值

定义

$$
u=\frac{x-y}{1-x},\qquad w=\frac{x-u}{1-u},\qquad
M_*(s)=w+(1-w)u^s,\qquad \mathcal U(x,y)=\mathcal L(M_*).
$$

支撑在 $u,1$、在 $1$ 取权 $w$ 的概率测度与原 $X$ 有相同的一、二阶矩。对 $0<s<2$、$s\ne1$，以二次多项式 $P_s$ 插值 $z^s$，在 $u$ 处匹配值和一阶导数，在 $1$ 处匹配值。对于 $0<z\le1$，

$$
z^s-P_s(z)=\frac{s(s-1)(s-2)}6\,\xi^{s-3}(z-u)^2(z-1)
$$

其中 $\xi$ 介于三个节点的最小与最大值之间，$z=0$ 用连续极限。$E P_s(X)=M_*(s)$。故 $M(s)\le M_*(s)$ 于 $(0,1)$，$M(s)\ge M_*(s)$ 于 $(1,2)$，两个不等式恰与 (2) 中两项的符号一致。这证明 $\mathcal L(M)\le\mathcal U(x,y)$，上述两点测度取等。

在 $s\in[1/4,3/4]$ 上有 $\xi^{s-3}\ge1$。又对 $0<A\le B\le1$ 有 $\log B-\log A\ge B-A$。故存在纯数

$$
c_0=\frac{1-\theta}{6}\int_{1/4}^{3/4}\frac{s(1-s)(2-s)}{1+s}\,ds>0
$$

使原谱满足

$$
\mathcal L(M)\le \mathcal U(x,y)-c_0 D_N,\qquad
D_N=E[(1-X)(X-u)^2]
    = y-\frac{q(4N)}{q(N)}-\frac{(x-y)^2}{1-x}. \tag{3}
$$

因此若也读取 $4N$，有一笔系数明确的扣除。下面用最近邻原模型的空间输入将其从下控制回所需的三个距离。

同一极值律也达到**整个边界项**的双矩上确界。事实上把 (2) 中两个含 $M$ 的项合并，其权变为 $[k(u)+Tk'(u)]du$。在 $0<u<b=\log2$ 上这等于 $(1-\theta)(u+T)du$，在 $b<u<d$ 上等于 $\theta(d-u-T)du$。对 $N\ge2$，有 $T\ge b>d-b$，故两段符号仍与 Hermite 余项对齐。在第一段，权强度至少等于 $T k'(u)$。所以把合并项中的 $M$ 换成 $M_*$ 再减去 $c_0TD_N$，仍是实际边界项的上盖。这是对固定截止处两个矩作的极值，(2) 的历史常数 $C_0$ 随原模型而定。

## 原格在极低能处允许多少质量

由 MMS，$\chi_R\ge c R^3q(R)$，可在内接的 $\ell^1$ 球上求和。已发表的滑动红外界给 $\chi_{(j+1)N}\le C(j+1)^2\chi_N$。两式合起来，对所有整数 $j\ge1$ 同时得到

$$
 E X^j=\frac{q((j+1)N)}{q(N)}
             \le \frac{C}{(j+1)h_N}. \tag{4}
$$

这在实际的临界无限自由态成立。令 $0<\epsilon\le1/2$、$j=\lfloor 1/\epsilon\rfloor$。因为 $(1-\epsilon)^{-j}\le e^2$，(4) 给 $\Pr(X>1-\epsilon)\le C_1\epsilon/h_N$。另一方面 $E(X-u)^2\ge v$ 且 $|X-u|\le1$。在 $X\le1-\epsilon$ 的部分留下

$$
D_N\ge\epsilon\,[v-C_1\epsilon/h_N].
$$

已知 $h_N\le C_2$、$v\le1$，故增大 $C_1$ 后可取 $\epsilon=h_N v/(2C_1)$，得到 $D_N\ge h_N v^2/(4C_1)$。与 (2)–(3) 合即为 (1)。这说明极值测度在特征值 $1$ 堆积的质量在原格上确实需要付费。[Aizenman–Duminil-Copin，MMS 及滑动红外界，定理 5.6、式 (5.24)](https://arxiv.org/html/1912.07973v4#S5.SS3)

对照仅用 $q(N),q(2N)$ 的上盖，普通距离上的对数凸性给 $\log M(s)\le s\log x$ 于 $0<s<1$，$\log M(s)\ge s\log x$ 于 $1<s<2$。所以即使在极值测度中也有

$$
\mathcal U(x,y)\le(2\theta-1)\log(1/x).
$$

只给 $x$ 时，确定性的 $X=x$ 达到这条上盖。式 (1) 同时改进这条两点界与三点的极值界，保留了原 $E(N)$ 的符号。

## 改进发生在哪些原尺度

仅用已发表的输入，在[上一轮选出的正则环 (1)](regular-scale.md) 上，$q(N)q(3N)/q(2N)^2\ge1+\eta$。在该环的 $3\cdot2^j/4\le N\le2^j$ 上，P1 给 $x\ge c$，P4 与 MMS 给 $h_N\ge c$。因此 $v=x^2[q(N)q(3N)/q(2N)^2-1]\ge c'$。每个大 $J$ 都至少有 $\gamma J$ 个 $J\le j\le3J$，在这些完整的整数区间上

$$
 E(N)\le C+K\log q(N)+(\log N)[\mathcal U(x,y)-\epsilon_*],
                  \qquad \epsilon_*>0. \tag{5}
$$

接用仓内全尺度 $q(N)\asymp\chi_N/N^3$ 后，(5) 扩展到每个充分大的整数 $N$。确实，$h_N\ge c$，且取固定大 $j$ 后 (4) 使 $E X^j\le1/2$，Jensen 给 $x\le2^{-1/j}<1$。同一全尺度比较给 $q(2N)/q(N)\ge d_0>0$，而对数凸倾斜的方差估计给 $v\ge c_{d_0}(1-x)^2$。于是 $h_N v^2$ 有共同正下界。这里只需全尺度壳比较，未使用逐点 Yukawa 格差。[原格倍尺方差下界 (3)](three-radius.md) · [全尺度壳比较，仓内式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

在这项手稿输入下，一个可用三个实际轴点检验的充分条件是

$$
\limsup_{N\to\infty}\mathcal U\!\left(\frac{q(2N)}{q(N)},\frac{q(3N)}{q(N)}\right)
\le\tfrac32 K\quad\Longrightarrow\quad p_*<3/2. \tag{6}
$$

若取端点，全尾有 $\log q(N)/T\to-3/2$。由 (5)，前件强制 $E(N)\le-(\epsilon_*/2)\log N$ 于全尾，与端点时 $\int^\infty F(s)\,ds/s^2$ 的收敛性冲突。这里不需 12 月 3 日的对数幂振幅。原格三距离是否在全尾满足 (6) 仍待证明。与只用给定两矩的极值上界相比，式 (5) 在同一截止至少降低 $\epsilon_*\log N$，余下整个右端仍可为正的 $O(\log N)$。[带号边界式 (3)](signed-endpoint.md)

可用正转移 $Q(r)=(1+r)^{-3/2}$ 校准剩下的尺度。它有 $c_n=O(n^{-1})$，而 $M(s)\to(1+s)^{-3/2}$。该极限律可取 $X=e^{-Y}$、$Y$ 服从形状 $3/2$、率一的 Gamma 分布，故 $D_N$ 有严格正极限。直接积分得 $\mathcal L((1+s)^{-3/2})=3K/2$，(3) 给 $\mathcal U(2^{-3/2},3^{-3/2})>3K/2$。两者差约 $0.01246917$。这份对照说明只求两矩极值后仍可多出一笔正的 $O(\log N)$，即使带号弦差本身有界。该数只用于校验函数 $\mathcal U$。[确定性核验](check_signed.py)

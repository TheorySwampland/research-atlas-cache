# 单磁质量的线性调制与对数下界

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态，目标为 Comparator C。下文依赖 t16w [单磁质量与长度支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[对数条带 (4)–(7)](../../20261211-conformal-locality/light/strip.md)、[逐条选择](../../20261211-conformal-locality/light/selection.md)，本端[参考磁波 (2)–(5)](../scalar.md)、[截锥极限 (1)–(2)](../charge.md)、[时间轴图 (2)–(3)](../axis.md)及其上游。按候选输入使用，未得到下述对数平均所需的上界。

## 判据

取任一单位距二点为一的实际磁切线 $X$。沿用[单条公式](../../20261211-conformal-locality/light/single.md)的单磁质量 $m$、磁质量谱 $\rho=\rho_X$、内部等距嵌入 $J$ 和增广截锥的内部长度 $\Lambda$。记
$$
 \begin{gathered}
     d_X(f)=\int_0^\infty |f'(m)|^2\,d\rho(m)-\|\Lambda Jf\|^2,\\
     f_{v,G}(m)=e^{ivm}G(m)+e^{-ivm}G(-m),\qquad v>0,\\
     L_X(G)=\liminf_{N\to\infty}\frac1{\log N}
                     \int_1^N d_X(f_{v,G})\,\frac{dv}{v^2}.
 \end{gathered}
$$
第一类包络记为 $\mathcal A$，即
$$
             G(m)=\int_0^\infty g(t)e^{-itm}\,dt,\qquad
             g\in C_c^\infty(\mathbb R;\mathbb C),\quad
             \operatorname{supp}g\subset[0,\infty),\quad\int g=0 .
$$
第二类只用一枚 $G_0(m)=1/(1+m^2)$，限在二点恰为纯幂 $K_X(r)=r^{-2d}$ 的切线上使用，那里 $d_X\ge0$，下文验证其定义域。

在上述输入下，若 C 失败，必有以下至少一种现象。

* 某枚实际切线 $X$、某个 $G\in\mathcal A$ 有 $L_X(G)>0$。
* 某枚二点恰为纯幂的实际切线 $X$ 有
$$
 \boxed{\qquad
       \liminf_{N\to\infty}\frac1{\log N}
          \int_1^N d_X\!\left(\frac{2\cos(vm)}{1+m^2}\right)
                       \frac{dv}{v^2}>0 .
 \qquad}                                                       \tag{1}
$$
两处都允许正无穷。故对所有实际切线分别排除对应的严格正下极限，足以得到 C。没有取正部，不要求不同包络或不同切线共用一列 $N$，也不取轨道测度。与[磁 Mellin 条件](../mellin.md)相比，(1) 用普通质量的线性相位，适用于指定的纯幂二点切线，即使其场律没有伸缩对称。

## 由第一类取得条带不等式

令 $\rho_e$ 是 $\rho$ 与其负轴反射之和。对任意 $G\in\mathcal A$，
$$
        L_X(G)\ge 2\Im\int_{\mathbb R}\overline G G'\,d\rho_e .
                                                                  \tag{2}
$$
确实 $v$ 大于 $\operatorname{diam}(\{0\}\cup\operatorname{supp}g)$ 时，$f_{v,G}$ 的 Fourier 支撑在 $[-v,v]$。余弦支撑给 $\|\Lambda J f_{v,G}\|^2\le v^2\|f_{v,G}\|_{L^2(\rho)}^2$。将该上盖放入 $d_X$，两份对角项正好给 (2) 的右边乘 $v$，另加 $\int|G'|^2d\rho_e$。交叉项的最高阶为
$$
         -4v^2\Re\int_{m>0}e^{-2ivm}\overline{G(m)}G(-m)\,d\rho(m).
$$
除以 $v^2$ 再积 $v$，因 $G(0)=0$，上盖 $C\int |G(m)G(-m)|\,d\rho(m)/m$ 有限。一次交叉项除以 $v^2$ 后用
$$
       (\log N)^{-1}\int_1^N e^{-2ivm}\frac{dv}{v}\longrightarrow0
                                  \qquad (m>0)
$$
与支配收敛，零次项直接可积。这也处理有正质量原子的情形。有限的初始 $v$ 段由[质量稿](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)的 Schwartz 连续性支付。

若第一类现象不存在，则对每枚实际切线都有 $-\Im\int\overline G G'd\rho_e\ge0$。按[条带稿的平滑换元](../../20261211-conformal-locality/light/strip.md#用全部格距平滑磁质量)，将质量推到 $tm$ 再按 $t^{-1}e^{-1/t}dt$ 混合。这是对不同实际切线的同号不等式乘正系数，所用绝对积分由该稿的双边幂界及 $G,G'$ 迅降给出。所得权为固定正倍数的
$$
        W(m)=e^{-2x}K_X(e^{-x}),\qquad x=\log|m|.
$$
因此恰有条带稿 (4)。一般负频 Schwartz 包络且 $G(0)=0$ 由半轴截断再扣一枚固定内测试取得。后续只用该稿 (4) 起的推导，得到其 (2)、(3)、(7) 以及两端纯幂二点与等号刚性。这里没有断言点态的 Bernstein 不等式。

## 纯幂二点的正型

固定 $K_X(r)=r^{-2d}$，$1/2<d<3/4$。按[逐条选择的第一步](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)，
$$
              d\rho(m)=c_d^2 m^{2d-2}\,dm,\qquad
              0\le d_X(f)\le\int|f'|^2d\rho .                       \tag{3}
$$
该稿的上游只用纯幂二点和截锥支撑得到 (3) 的首个不等式，尚未令其取等。先在有限组 $e^{-zm^2}$，$\Re z>0$，的张成上用该稿 (3)；参数求导及偶 Hermite 展开的 Schwartz 稠密性扩到全部偶 Schwartz 函数。用光滑偶截断趋于一，$f_{v,G_0}$ 在函数与导数的加权二次范数中均可逼近，故由 $\Lambda$ 闭性得同一式。取正型 $d_X$ 的 Hilbert 实现 $d_X(f)=\|Uf\|^2$，即按零空间取商再完备。设
$$
        F(v)=U[2\cos(vm)/(1+m^2)],\qquad
        a_R^2=R^{-2}\int_R^{2R}\|F(v)\|^2dv\qquad(R=1,2,4,\ldots).
$$
有 $\|F(v)\|\le C(1+v)$，$F$ 连续，故 $a_R^2\le C R$。

## 非固定切线在截锥上的代价

若这枚 $X$ 的整场没有以 $d$ 伸缩，则存在 $r>0$ 和 $c>0$，使所有充分大 $S$ 满足
$$
    c\le S^{-2}\int_S^{2S}\!ds\int_0^\infty
                \sqrt b\,e^{-2rb}
                \|U[e^{-(r+is)m^2/(4b)}]\|^2\,db .                \tag{4}
$$
为说明量词，取旧光坐标 $u=t-x,v=t+x$，此段的 $v$ 为坐标，$4ab=k^2+m^2$。取虚时点波 $\psi(r)=X(ir e_0)\Omega$，$p_r=\langle\psi(r),P_u\psi(r)\rangle$。按[截锥极限](../charge.md)和[参考磁波 (4)](../scalar.md)，从 $U_u(-s)\psi(r)$ 的参考截锥期望 $p_r(r^2+s^2)$ 扣掉真实增广截锥期望，差为
$$
        \sqrt{2\pi/r}\int_0^\infty
            \sqrt b\,e^{-2rb}\|U[e^{-(r+is)m^2/(4b)}]\|^2db .
$$
确实质量二次型差为 $d_X$，动量 $k$ 的共同 Gaussian 平方积分为 $\sqrt{2\pi b/r}$，模差中的 $b$ 抵消 $db/b$。因此增广网的 $k_r(s)$ 为上述差除以 $s$ 再减 $p_r r^2/s$。由[逐条选择稿第一步](../../20261211-conformal-locality/light/selection.md)的图比较，磁场网的相应模期望不大于它，且各 $r$ 的磁场网极限非负。若这些极限对所有 $r$ 都为零，[时间轴图等号](../axis.md#单一标量及等号)在同一枚切线上对每个 $r$ 都成立，因而整场以 $d$ 伸缩，矛盾。故某个 $r$ 的极限严格正，允许无穷。单调性给 (4)。此处无需用伸缩群把一枚已知的点波搬运到其它 $r$。

## 从二次相位取出线性频率

固定 (4) 的 $r$，取 $S\ge\max(2,2r)$。令
$$
    z=(r+is)/(4b),\qquad
    A_z(v)=\sqrt{\pi/z}\left(1+\frac1{2z}
                       -\frac{v^2}{4z^2}\right)e^{-v^2/(4z)} .
$$
这是 $(1+m^2)e^{-zm^2}$ 的 Fourier 变换，故
$$
          U[e^{-zm^2}]=\frac1{2\pi}\int_0^\infty A_z(v)F(v)\,dv .
                                                                  \tag{5}
$$
固定 $s,b$ 时，Fourier 反演在函数及导数的加权二次范数均成立，由 (3) 即可换到 $U$ 后。

对 $R\ge1$ 二幂，主估计为
$$
  \left\|\int_R^{2R} A_z(v)F(v)\,dv\right\|_{L^2(S\le s\le2S)}
   \le C_r(1+b) e^{-c_r bR^2/S^2}
                 (S/R)^{1/2}\|F\|_{L^2(R,2R)} .                   \tag{6}
$$
写 $A_z(v)=e^{i\xi(s)v^2}a(s/S,v)$，$\xi(s)=bs/(r^2+s^2)$。在 $s/S$ 的稍大固定区间，$|\xi'(s)|\asymp b/S^2$。对 $a$ 乘 $s/S$ 的固定光滑截断，前两阶导数连同自身均由
$$
               C_r\sqrt{b/S}(1+b)e^{-c_r bR^2/S^2}
$$
控制。这是因为 $|v/z|^2\lesssim b(bR^2/S^2)$，对实衰减因子的导数多项式可吸收到指数中。按 $s/S$ 展 Fourier 级数，各系数在 $v$ 上的上确界可和，和由同一上盖控制。每个系数乘到 $F(v)$ 后作 $v^2$ 变量的 Fourier 变换。Plancherel 给 $L^2(d\xi)$ 范数至多 $C R^{-1/2}$ 乘该输入的 $L^2(dv)$ 范数。由 $ds/d\xi$ 再付 $C S/\sqrt b$，遂得 (6)。

再按 $\sqrt b\,e^{-2rb}db$ 取二次范数并除以 $S$。由 (6)，第 $R$ 段的代价至多
$$
      C_r a_R\sqrt{R/S}(1+R^2/S^2)^{-3/4}
         \le C_r a_R\min\{\sqrt{R/S},S/R\}.
$$
这里用 $\int_0^\infty\sqrt b(1+b)^2 e^{-2rb-2c_r bR^2/S^2}db
\le C_r(1+R^2/S^2)^{-3/2}$。$0<v<1$ 部分直接按振幅上盖积分，代价 $O_r(S^{-1})$。总和由 $a_R^2\le CR$ 收敛。合并 (4)–(6)，再用带权 Cauchy，得
$$
     c_r\le \sum_{R\ \mathrm{dyadic}\ge1}
         \min\{(R/S)^{1/2},(S/R)^{3/2}\}\,a_R^2                   \tag{7}
$$
对每个充分大 $S$ 成立。两侧所需剩余权在二幂格上均为公比严格小于一的几何级数。

对 $S$ 在充分大的固定起点至 $N^{1/4}$ 之间的二幂求和。$R>N/2$ 的尾部对每个 $S$ 至多 $C S^{3/2}N^{-1/2}=O(N^{-1/8})$，而固定 $R$ 时 (7) 的权对 $S$ 求和有一致上盖。于是
$$
        c'_r\log N\le\sum_{R\le N/2}a_R^2
             \le 4\int_1^N\|F(v)\|^2\,\frac{dv}{v^2}.
$$
这就证明 (1)。

## 回到 C

若两种现象均不存在，(2) 以及条带稿 (4)–(7) 给每条轨道的两端聚点均有纯幂二点。(1) 使每枚纯幂二点切线的整场都有对应的尺度律。于是[逐条选择稿第二步起](../../20261211-conformal-locality/light/selection.md#第二步非固定轨道的维数严格下降)原样适用。非固定轨道两端的维数严格下降，由[原格回归](../balance/return.md)排除。最后按 07 的[有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其上游排除固定点内漂移，得到全正实格距的全律、全部矩和任意非零归一化极限只差正常数。整条推导未给 $L_X(G)$ 的符号或有限性。

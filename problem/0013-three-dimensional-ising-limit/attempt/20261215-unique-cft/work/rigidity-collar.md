# 平移一整面给出原格薄层上盖

目标为[原薄层稿 (1)](../../20261211-tangent-uniqueness/box/collar.md)。在平移不变的最近邻临界格上，只需[任意共同钉值下的固定距离比值上盖](../../20261211-ising-c4-07-radial-comparison/channel/block.md)。不需反射正性、柱面传递谱或棱角小片求和。薄层应按**每次扩张一个完整矩形面**的顺序加入，包含该步形成的新棱。移动其余各面时使用已经扩张过的长方体。

## 有限记录不等式

在任意联合律中，给定 $C_0$ 和记录 $S_0,\ldots,S_{N-1}$，令 $C_k=(C_0,S_0,\ldots,S_{k-1})$。另有共同远端 $U$，每个 $D_k,B_k$ 都是 $U$ 的函数。设 $C\ge1$，且

$$
                 P(U=u\mid C_N)\le C P(U=u\mid C_0)                 \tag{1}
$$

在有正概率的条件下成立。则

$$
  \sum_{k<N} I(S_k;B_k\mid C_k,D_k)
       \le\sum_{k<N} I(S_k;U\mid C_k)
       =I((S_k)_{k<N};U\mid C_0)\le\log C .                         \tag{2}
$$

首步只用 $I(S;B\mid C,D)\le I(S;(B,D)\mid C)$ 和数据处理。末步按条件互信息定义逐项用 (1)。

也可完全不用对数，记[一次偏差](rigidity-letter.md)为

$$
         d(S,U\mid A)=
         \mathbb E\sum_u|P(U=u\mid A,S)-P(U=u\mid A)|.
$$

它等于给定 $A$ 的联合质量与两个条件边际乘积之差的绝对和的平均，特别对 $S,U$ 对称。则

$$
                \boxed{\quad
   \sum_{k<N}d(S_k,B_k\mid C_k,D_k)^2\le4(C-1) .\quad}               \tag{3}
$$

事实上按 $S_k$ 的条件分布计算，在两者之间加减 $P(S_k\mid C_k)$，再以凸性去掉对 $U$ 的加工，给

$$
 d(S_k,B_k\mid C_k,D_k)\le
 d(S_k,(D_k,B_k)\mid C_k)+d(S_k,D_k\mid C_k)
                         \le 2d(S_k,U\mid C_k).
$$

置 $p_u=P(U=u\mid C_0)$，$g_k(u)=P(U=u\mid C_k)/p_u$，只取 $p_u>0$ 的项。由 Cauchy，

$$
 d(S_k,U\mid C_k)^2
 \le \mathbb E\sum_u p_u(g_{k+1}(u)-g_k(u))^2
 = \mathbb E\sum_u p_u(g_{k+1}(u)^2-g_k(u)^2).
$$

等号用 $\mathbb E[g_{k+1}(u)\mid C_k]=g_k(u)$，即有限求和分组。求和后 $g_0=1$，且 (1) 给 $\sum p_u g_N(u)^2\le C\sum p_u g_N(u)=C$。这证明 (3)。

## 内部矩形

令原格长方体 $A=[-m+1,0]\times P$，$P$ 是两个另外轴向上的整格矩形。各边长都在固定正数倍的 $R$ 内。远端 $B$ 到 $A$ 至少 $d_0 R$，$d_0>0$。令 $S=[1,h]\times P$，$h\ge1$ 为整数。区间均含两端。取

$$
            N=\left\lfloor\frac{\min(m,d_0 R)}{4h}\right\rfloor,
                    \qquad h\le\min(m,d_0R)/8 .
$$

记 $A_k,B_k,S_k$ 为 $A,B,S$ 一同沿第一轴平移 $kh$。对 $k<N$ 取

$$
 \begin{aligned}
       C_0&=[-m+1+(N-1)h,0]\times P ,\\
       C_k&=C_0\cup([1,kh]\times P),\\
       D_k&=A_k\setminus C_k,\qquad
              U=\bigcup_{k<N}(D_k\cup B_k).
 \end{aligned}
$$

集合名称也表示其上的全部自旋。于是 $C_{k+1}=C_k\cup S_k$，$C_k\subset A_k$，且每个 $D_k$ 只占最远一面附近，第一坐标至多 $-m+(N-1)h$。$S_{\rm all}=\bigcup_{k<N} S_k$ 到 $U$ 的距离至少 $\min(m,d_0R)/2$。对 $B_k$ 这是因为所有位移至多 $Nh$，而首片厚度不超过 $h$。故给定 $C_0$ 的任意值时，$S_{\rm all},U$ 仍适用固定正距的密度上盖。若 $S_{\rm all}$ 总直径偏大，用固定个数的小块分割，逐项比较并把先前块钉为共同值，仍得 (1) 的固定 $C$。

平移不变性给每个 $I(S_k;B_k\mid C_k,D_k)=I(S;B\mid A)$，一次偏差也相同。因此 (2)–(3) 给

$$
      I(S;B\mid A)\le C' h/R,\qquad
                      d(S,B\mid A)\le C'\sqrt{h/R}.                 \tag{4}
$$

若 $B$ 无穷，可先取任意有限子记录。常数与该记录无关。对于只比较完整格外侧的最近邻情形，也可先以一张分隔格面作远端，再用数据处理。

## 外部长方体

现在 $A$ 是 $D=[1,m]\times P$ 的整个外部，$B$ 在 $D$ 内且距 $A$ 至少 $d_0R$。仍取 $S=[1,h]\times P$，使用相同 $N$ 和平移。$P$ 外紧邻 $P$ 的二维外点集记为 $\partial^+ P$。取有限集合

$$
 \begin{aligned}
  C_0&=(\{0\}\times P)\cup
                ([1,m+Nh]\times\partial^+ P),\\
  C_k&=C_0\cup([1,kh]\times P),\qquad
                  D_k=\{m+kh+1\}\times P,\\
  U&=\bigcup_{k<N}(D_k\cup B_k).
 \end{aligned}
$$

这里 $C_k\cup D_k\subset A_k$，且包含平移后的整张最近邻外边界。按最近邻条件方程，给定它与给定全部 $A_k$ 时，内部的条件律相同。这也给条件互信息与条件一次偏差相同。$D_k$ 在远端，$B_k$ 与 $S_{\rm all}$ 隔开固定正距，故 (1) 仍成立。套 (2)–(3) 再用平移即得外部版本的 (4)。这样无需对无限过去做谱分解，也不用对柱面求极限。

## 合成薄层

在一个长方体上相继外移六个面，每次只改变一个端点并覆盖其余两轴的**当前全部范围**。每一步适用 (4)，各边和远端间隔仍有共同固定比例下界。六片恰好不重叠地组成外附层。条件互信息用链式法则，条件一次偏差按远端条件分布逐次相减再用三角不等式，得对完整外附层 $D_h$，

$$
          I(D_h;B\mid A)\le C h/R,\qquad
                     d(D_h,B\mid A)\le C\sqrt{h/R}.                 \tag{5}
$$

对整个外域已知、向内部缩小时同理，逐次移动剩余内盒的端点。上述估计对任意固定正间隔成立。没有分割成离棱的中部片与剩余条带，故本页不使用分离率指数严格大于 $1/2$ 的附加条件。

## 外围宿主的传递

若在有限盒中有与宿主边界相隔固定正比例的完整缓冲，可先在其中取一张离 $A\cup D_h$ 有固定间隔、且仍在 $B$ 之前的分隔面 $\Gamma$。内域情形有数据处理上盖 $I_{\rm box}(D_h;B\mid A)\le I_{\rm box}(D_h;\Gamma\mid A)$。给定 $A,\Gamma$ 后附层的律与无限原格相同，$(A,\Gamma)$ 这份联合记录的边际密度由共同正距比较上盖。以无限原格的 $P_\infty(D_h\mid A)$ 作参考，条件相对熵在真边际处最小，故

$$
          I_{\rm box}(D_h;\Gamma\mid A)\le
                           C_* I_\infty(D_h;\Gamma\mid A).
$$

若只用一次偏差，把真边际改成此参考至多损因子二，由三角不等式和条件平均即得。外域情形先只保留围住内盒的一层已知最近邻边界。若内盒全部是完整原格，给定该边界的内部条件律相同，边界概率比有固定上盖，直接对给定边界的偏差或信息取平均。如果更里面可能有改动，可在附层与 $B$ 之间的完整缓冲中再取一张内分隔面，按同样的参考边际法处理。此段要求所用局部区域确有这些完整缓冲。无限平移不变原格的 (5) 不用此段。

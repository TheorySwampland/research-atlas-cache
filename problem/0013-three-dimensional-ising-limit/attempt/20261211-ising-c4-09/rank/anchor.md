# 法向与各球原质量的混合

本端 ising-09，Lacia。候选推导。接[低剂量判据 (1)](fee.md#判据)、[高荷链 (4)、(8)](ladder.md)和[原质量计数 (2)](density.md#原质量下的层数)。与 01 端[公共质量 (1)–(4)][overlap]所读的整窗局部弱极限不同，本页可给各个点分配不同尺度的参考原质量。无需质量单位下紧性或整窗相对磁荷上盖。场对、同窗三次严格差及法向两类均按[逐层稿](ladder.md#量词)。

## 对偶选球

设 $\delta\to0,\ F_W(f)\le1$，记 $\alpha$ 为所用近端法向，$g=g_W$。给定固定 $0<\kappa<1$，令 $b_0=1-c_0\kappa$，$c_0$ 按[低剂量稿](fee.md)固定。取任意 $0<t\le c_0\kappa$，允许随试验变化。记
$$
  \omega(t)=\sup_{0<v,\ F_W(v)\le1} t J_Z((1-t)v)/|v|
$$
如[原质量稿](density.md#一次正扰动)。存在只依赖共同数据的 $c_1,c_2>0$，使对充分小的 $\delta$，可以选有限多枚最大范数盒 $B_i=Q_{r_i}(x_i)$ 及概率权 $p_i$，满足
$$
 \boxed{\begin{gathered}
      F_Z(f|_{B_i})>1-\kappa,\qquad
              g(r_i) J_Z(b_0 f|_{B_i})>c_1,\qquad
              g(r_i) f(B_i)> c_1 t/\omega(t),\\
      \nu_i=f|_{B_i}/f(B_i),\qquad \pi=\sum_i p_i\nu_i,\qquad
                 \int\min(d\alpha,d\pi)\ge c_2\kappa .
 \end{gathered}}                                                    \tag{1}
$$
可直接固定 $t=c_0\kappa$，最后一个密度门槛于是为一枚与试验无关的正数。盒无需不交。两份测度的最小值按共同支配测度取密度最小值。

事实上只选满足首行前两项的全部盒作为候选。第三项由 $b_0\le1-t$ 立即得到。对任何 $0\le w\le1$，若 $F_Z(w f)>1/(1+c_0\kappa)$，则按[低剂量判据 (1)](fee.md#判据)的逆否有非空 $u\le wf$，使 $F_Z(u)>1-\kappa$ 且 $g(s(u))J_Z(b_0u)>c_1$。取任意支撑点为心、半宽 $s(u)$ 的盒 $B$，它是候选，且
$$
                \frac{\int_B w\,df}{f(B)}
                   \ge \frac{|u|}{f(B)}
                   \ge c_3 \kappa .
$$
最后一步用 $g(s(u))|u|\ge c_1 c_0\kappa/\omega(c_0\kappa)$、$\omega\le1$ 和[球质量上盖](../limit.md)。当 $w=1$ 时，$\delta$ 足够小保证 $F_Z(f)>1/(1+c_0\kappa)$，故候选非空。

无论甲乙，[逐层稿 (7)](ladder.md#从增量到全变差)取整窗直径作半径，都有 $\alpha(w)\le F_Z(w f)+o(1)$，误差对 $0\le w\le1$ 一致。因此两种情形合起来给
$$
       \sup_{0\le w\le1}
                \left(\alpha(w)-\sup_{B\ {\rm 候选}}\nu_B(w)\right)
                                      \le1-c_4\kappa .
$$
在 $L^1(f)$ 中将 $\alpha$ 与全部 $\nu_B$ 的有限凸包分离。具体地，对符号方向 $|v|\le1$ 取 $w=(1+v)/2$，得
$$
       \alpha(v)-\sup_{B\ {\rm 候选}}\nu_B(v)
                     \le2(1-c_4\kappa)+1-\alpha(1).
$$
由闭凸集的距离公式，可取有限凸组合使全变差范数至多为此式右端再加任意小量。由两份总质量和减去全变差范数等于重叠量的两倍，缩小常数即得 (1)。

## 选中的点与尺度

固定上述 $\kappa$ 及 $t=c_0\kappa$。令 $b\uparrow1$ 为任意从下趋一剂量列，与 $b_0$ 区分。可取共同 $d>0$，只依赖模型和共同数据。给定任意固定 $A>1$ 和任意整数 $N$，对充分晚的试验，在点与入选盒的乘积上有一枚质量至少为 $c_2\kappa/2$ 的正测度 $\xi$，满足
$$
        \xi(\cdot,i)\le p_i\nu_i,\qquad
                  \sum_i \xi(\cdot,i)\le\alpha .
$$
取任意 $R_*$ 满足 $g(R_*)|f|=1$，按滑动幂与连续性可取。对 $\xi$ 几乎每个 $(x,i)$ 同时有
$$
 \boxed{\begin{aligned}
      &x\in B_i,\qquad
       \#\{r\in 2^{\mathbb Z}: r\le r_i,\
                 g(r)J_Z(b f|_{Q_r(x)})\ge d\}\le C_\kappa ,\\
      &\#\{r\in 2^{\mathbb Z}: A r_i<r<R_*/A,\
                 g(r)J_Z(b f|_{Q_r(x)})\ge d,\
                    F_Z(f|_{Q_r(x)})>1-\kappa\}\ge N .
 \end{aligned}}                                                     \tag{2}
$$
这里 $C_\kappa$ 也可依赖共同常数，但不随 $A,N$ 改变。第一行的计数可加强为用任意较大的剂量 $b'<1$，也可用 $W$ 侧磁荷。因而在所选原质量尺度内，近端法向不能全部落在还有无穷多层本地高荷的点上。另一方面，在该尺度与整窗质量尺度之间，任意预定的有限层数都可实现。

取 $d$ 不超过[高荷链 (8)](ladder.md#沿着同一点继续)的门槛。以 $\zeta=\min(\alpha,\pi)$，在每个标签先取 $p_i(d\zeta/d\pi)\nu_i$。由[原质量计数 (2)](density.md#原质量下的层数)第一行，
$$
  \nu_i\{N_{r_i}\ge K\}
       \le C_d\frac{\tau}{g(r_i) f(B_i)}
          +\frac{C f(Q_{3r_i}(x_i))}{K\tau^2 f(B_i)}
       \le C_{\kappa,d}\left(\tau+\frac{1}{K\tau^2}\right).
$$
用 (1) 第三项及 $g(r_i) f(Q_{3r_i}(x_i))\lesssim1$。取 $\tau=K^{-1/3}$，再取 $K$ 足够大，可令第一行不合格的总损失小于 $c_2\kappa/4$。该估计在 $W$ 侧同样成立，由磁荷序及单调性可一次排除所有较低剂量的 $Z$ 侧异常点。

再从 $R_*/(8A)$ 起步使用[高荷链 (8)](ladder.md#沿着同一点继续)，局部余量取 $\kappa/2$，要求层数为 $N+K+\lceil\log_2 A\rceil+3$。按所选 $\xi$ 的点边际受 $\alpha$ 上盖，失去的总质量为 $o(1)$。去掉第一行至多 $K$ 个半径，再去掉 $r_i$ 与 $A r_i$ 间的半径，即得第二行。

若只求必要条件，可以对 $A,N$ 同时取趋于无穷的慢序列。(2) 没有给出这些中间尺度之间的荷增量。一个较小核心的巨大磁荷仍可能使许多更大球自动合格。

[overlap]: ../../20261211-c4-01-dilation-order/walk/overlap.md

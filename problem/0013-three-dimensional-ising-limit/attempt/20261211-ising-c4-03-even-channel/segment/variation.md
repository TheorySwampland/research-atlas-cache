# 每个自旋符号上的伸缩总变差障碍

本端 ising-03，Lacia。沿用[质量分辨的伸缩增量](../transport.md)和[全轨道复参数界](../strip.md)的条件与记号，另用 02 [角尾 (2)](../../20261211-ising-c4-02-entropy/review/joint.md)。轨道测度容许总量无穷。这里不要求位置概率有原子，不需要接入双磁点测试。主结论用到的输入只有两侧角尾的正下界、质量表示中的换元及两阶图导数。上游仍为候选。

## 结论

取 $U_p=\mathscr R(p)N_p$，$U=U_1$，
$$
 b=\partial_p U_p|_{p=1}-U,\qquad
 v=L-N_1=\mathscr R(1)b,\qquad
 K=-\frac{2MS}{1+M^2},\qquad
 \|w\|_{\mathcal V}=\|(1+M^2)^{1/2}w\| .
$$
$\Delta_h=\mathcal U_{\exp h}-I$ 是质量的对数伸缩增量。在以下各式任取一个自旋符号 $\epsilon=\pm1$，记 $P=\mathbf1_{\epsilon S>0}$。定义
$$
                D_n=\big\|\mathbf1_{2^n\le|K|<2^{n+1}}
                              |K|^{1/2}P b\big\|_{\mathcal V}
                               \qquad(n\ge0).
$$
若 $B>0$，则
$$
 \boxed{\qquad \sum_{n\ge0}D_n=\infty .\qquad}                       \tag{1}
$$
$\mathscr R(1)$ 反转自旋，故对 $b$ 换为 $v$ 也有 (1)。对任意 $t_0>0$，必有
$$
 \boxed{\quad
   \sum_{n\ge0}2^{n/2}\|P\Delta_{t_0 2^{-n}}v\|_{\mathcal V}
      =\infty,\qquad
   \int_0^1 h^{-3/2}\|P\Delta_h v\|_{\mathcal V}\,dh=\infty .
     \quad}                                                         \tag{2}
$$
特别若 C 失败的平衡测度给出的 $v$，在一个符号上满足 (2) 中任一个有限性，即得矛盾。式 (1) 也排除了对某个 $\gamma>1$ 有
$$
         \|\mathbf1_{|K|\ge2}|K|^{1/2}
                  (\log |K|)^{\gamma/2} P b\|_{\mathcal V}<\infty ,
$$
因为此时 $\sum n^\gamma D_n^2<\infty$。允许在 $|K|=2$ 附近改变权重。下文还给出可检验的有限区间版本。

## 去掉径向系数

按 $m=e^z$ 写质量表示中的图坐标
$$
    u(z)=e^{z/2}\sqrt{1+e^{2z}}\,U(e^z),\qquad
    h_j(z)=u_j(z)/\sqrt{\cosh z}
$$
其中 $u_j$ 是自旋 $j$ 行，重数空间保留不写。$\mathcal U_{\exp h}$ 在原 $dm$ 中作用为 $w(m)\mapsto e^{h/2}w(e^h m)$，坐标改变后图范数为 $L^2(dz)$。由 $U_p(m)=U(m/p)$，$b$ 的同一图坐标为
$$
         -u_j'(z)+\tfrac12\tanh(z)\,u_j(z)
                          =-\sqrt{\cosh z}\,h_j'(z).
$$
各阶只需在 $L^2$ 意义成立，由图伸缩导数即得。$K=-j/\cosh z$。于是对任一 Borel 集 $E\subset(0,\infty)$ 有
$$
 \begin{aligned}
 \|\mathbf1_{|K|\in E}|K|^{1/2}P U\|_{\mathcal V}^2
       &=\sum_{\epsilon j>0}|j|
                 \int_{|j|/\cosh z\in E}\|h_j(z)\|^2dz,\\
 \|\mathbf1_{|K|\in E}|K|^{1/2}P b\|_{\mathcal V}^2
       &=\sum_{\epsilon j>0}|j|
                 \int_{|j|/\cosh z\in E}\|h_j'(z)\|^2dz .
 \end{aligned}                                                       \tag{3}
$$
另对任意纯自旋投影 $P'$，不限制质量，有
$$
     \|P'b\|_{\mathcal V}^2
       =\sum_{j\in P'}\int
          \big(\|u_j'\|^2+\tfrac14(1+\operatorname{sech}^2 z)
                                            \|u_j\|^2\big)dz
       \ \ge\ \tfrac14\|P'U\|_{\mathcal V}^2 .                        \tag{4}
$$
先对紧支光滑向量分部积分，再由 $H^1$ 稠密性给出。式 (4) 不能直接在含 $K$ 窗时使用，窗端点会出现额外项。

## 一侧的移动区间

以下取 $R_n=2^n$，在 $\ell^2_j L^2([-1,1],dt)$ 中取两份分量
$$
    F_n^\pm(j,t)=\mathbf1_{\epsilon j\ge R_n}\sqrt{|j|}
                  h_j\!\left(\pm(\log(|j|/R_n)+t)\right).
$$
只在非零行计算，$F_n$ 是两份直和。对 $\epsilon j\ge R_n$ 和 $|t|\le1$，所读的 $|K|$ 在 $[e^{-1}R_n,2eR_n]$ 内。反之，若 $R_n\le |K|\le 2R_n$，则
$$
      \big||z|-\log(|j|/R_n)\big|\le\log2
$$
由 $e^{|z|}/2\le\cosh z\le e^{|z|}$。所以 (3) 及角尾下界给
$$
     c\sqrt B\le\|F_n\|\le C\sqrt B
                                     \qquad(n\text{ 充分大}).         \tag{5}
$$
同一行上两份覆盖的重数至多二。在每个符号，02 角尾给 $R_n$ 倍的图平方在 $[R_n,2R_n]$ 上趋于 $B/(2\pi)$，因此下盖不受质量逃向任意一端的影响。

令 $P_n$ 为行截断 $\mathbf1_{\epsilon j\ge R_n}$，亦作用在上述直和里。对保留下来的每一行，$F_{n+1}$ 与 $F_n$ 的参数相差 $\log 2$。沿这段取一次导数，用一维微积分和 Cauchy，再由 (3) 得
$$
          \|F_{n+1}-P_{n+1}F_n\|
                     \le C \sum_{l=n-2}^{n+3} D_l\qquad(n\ge2).
$$
确实中间的门槛在 $R_n$ 到 $2R_n$ 之间，对应 $|K|$ 在 $[e^{-1}R_n,4eR_n]$ 内，积分关于 $t$ 的 Jacobian 为一。截断是嵌套的，故对 $N>n$ 有
$$
 \boxed{\quad
       c\sqrt B\ \le\ \|P_N F_n\|
                    +C\sum_{l=n-2}^{N+2}D_l
                         \qquad(N>n\text{ 充分大}).
        \quad}                                                       \tag{6}
$$
这是先把每个差投至 $P_N$ 再求和。固定 $n$ 送 $N\to\infty$，首项趋零。若 (1) 不成立，再送 $n\to\infty$ 即与 (6) 矛盾。不能把 $F_n$ 延至所有行后直接求导，因为小角带与大角带在 $z$ 轴的两端分支会混在一起。

## 伸缩增量

取 $R_n=2^n$。若 $a/R_n\le h\le 2a/R_n$，其中 $0<a<1/8$ 固定，则在 $R_n\le|K|<2R_n$ 上有
$$
  \left|\exp\!\left(i\int_0^h K(e^t m)dt\right)-1\right|\ge c_a>0 .
$$
这是因为 $K$ 在一行上保持符号，且其模至多改变 $e^{\pm h}$ 倍。由换轴相位精确式，这一指数是 $\mathscr R(1)(e^h m)\mathscr R(1)(m)$。将 $\Delta_h v$ 分成相位差乘 $b$ 和 $\mathscr R(1)(e^h m)\Delta_h b$，后项图范数为 $O(h)$，只用二阶伸缩图导数。记 $\bar P$ 为相反符号，则
$$
   D_n\le C_a 2^{n/2}\|\bar P\Delta_h v\|_{\mathcal V}
                                 +C'_a 2^{-n/2}.
$$
对任意固定 $t_0>0$，将 $a=t_0 2^{-l}$ 取到 $(0,1/8)$，在左端点应用该式并求和，给出 (2) 第一项。每段改作 $dh/h$ 积分后求和，给出第二项。交换两符号即证。

## 额外的质量矩

若另有某个 $\eta>0$ 使
$$
                (M^\eta+M^{-\eta})P U\in\mathcal V ,
$$
则 (6) 中可取 $N=\lceil C_\eta n\rceil$，$C_\eta>1+1/(2\eta)$。确实 $P_NF_n$ 只看 $|z|\ge(N-n)\log2-1$，由 (3)，
$$
       \|P_N F_n\|^2\le C_\eta' 2^{n-2\eta(N-n)}
                       \|(M^\eta+M^{-\eta})P U\|_{\mathcal V}^2 .
$$
故此额外条件下每个充分大的 $n$ 都有
$$
                \sum_{l=n-2}^{\lceil C_\eta n\rceil+2} l D_l^2
                                  \gtrsim_\eta B .
$$
由 Cauchy 直接得到。因此 (1) 后的对数权可改取 $\gamma=1$。这一步实际上只需大质量的 $\eta$ 阶矩。小质量一侧可由 02 [联合角尾 (2)](../../20261211-ising-c4-02-entropy/review/joint.md)及 $\beta(\{1\})=0$ 先把固定小质量窗的上极限做得任意小，因 $N-n\to\infty$ 再取更小窗只减少左端。此处的 $\beta$ 表原子质量的标记概率。

**范围与版本**　02 联合角尾取本机 2a1c32ac，本端伸缩增量稿取 2026-12-12 06:32 UTC 本机版，复参数稿取 d27eff0c。本文从正角尾推出一个不可和条件，在全无原子的情形也适用。尚无 (1) 左边的可和上盖，也未从所列基本输入得到额外的大质量矩。

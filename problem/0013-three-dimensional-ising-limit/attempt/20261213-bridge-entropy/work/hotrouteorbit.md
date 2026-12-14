# 一般轨道的加权热响应与整条状态方程

## 1　问题与结论

[尺度变换稿](scatterchange.md)指出周期端在热维 $3/2$ 的共振会留下对数，但不能据此排除回归。这里直接取不必闭合的双向实际轨道，构造一份同时适用于热压、比热和非线性磁状态方程的正权。结论是这份权下出现**精确的幂律与严格正的共振系数**，而且归一化状态方程的整个分布与温度无关。权一般不等于原时间平均。以下为纸面候选，使用[双侧温度盘](hotroutedisk.md)、[升温响应](hotrouteband.md)、[尺度变换稿 (1)–(4)](scatterchange.md)及共同切线紧性和连续换元。所有压力都来自同一临界格，在实轴上含真实近临界温变。

以 $T_sX=X_{\exp s}$ 表伸缩。假设在某条双向轨道 $X_*$ 上有
$$
      \lim_{s\to\pm\infty}\frac{\log\tau_{X_*}(e^s)}s=y,\qquad
       \theta=3/y .
$$
每个伸缩遍历概率都有这样的典型点，由加性遍历定理及有界时间内的一致比较。热滑动幂给 $1<y<2$。所有积分均支撑在该轨道闭包。只要求这一个指数存在，磁乘子无需有指数。

作一次连续正的热单位调整。记 $l_X(s)=\log\tau_X(e^s)$，固定足够大的 $L$ 使 $\inf_X l_X(L)>0$，置
$$
 c_X=\exp\left(-L^{-1}\int_0^L l_X(u)\,du\right),\qquad
 a_X(s)=e^{l_X(s)}c_X/c_{T_sX},\qquad
 Y_X=l_X(L)/L .
$$
乘法余循环给 $\log a_X(s)=L^{-1}\int_0^L(l_X(s+u)-l_X(u))\,du$，所以在零点对 $s$ 一致可微，导数为 $Y_X$，夹在两个正常数之间。记
$$
 P_X(b,h)=\Psi_X(c_X b,h),\qquad
 J_X(s)=c_X^2 H_X(e^s),\qquad j_X=J_X'(0)>0 .
$$
最后一项由[尺度变换稿 (1)](scatterchange.md)中的权函数沿射线微分。差商在有界支撑上受 $C|x|K_X(x)$ 控制，二幂和指数 $4-2d_+>0$，权在分段界面以外逐点可微，在内立方几乎处处导数为正。由同一界与分离连续性，微分一致，$j_X$ 连续且有一致正下盖。

存在概率 $\pi$ 和 $d>0$，仅由以上轨道及单位选择确定（允许选择子列），使对所有 $t>0$
$$
 \boxed{\quad
 \int P_X(-t,0)\,d\pi(X)=
 \begin{cases}
 B t^\theta+\dfrac{d}{2(\theta-2)}t^2,&\theta\ne2,\\[4pt]
 B t^2+\dfrac d2 t^2\log(1/t),&\theta=2 .
 \end{cases} \quad}                                                \tag{1}
$$
当 $\theta<2$ 时必有 $B>0$。对 $\theta>2$ 暂不判定 $B$。共振时特别有
$$
       \int t^{m-2}\partial_b^m P_X(-t,0)\,d\pi
                      =(m-3)!\,d\qquad (m\ge3) .                  \tag{2}
$$
当 $\theta<2$ 时，同样每一阶 $m\ge3$ 的积分严格正，热单位换元只有正因子。这里的三阶起为无需二次扣除的真实热响应。未假设热三点有逐点符号。

## 2　构造同一份正权

令 $A_X(s)=e^{-3s} a_X(s)^\theta$。沿所选轨道 $\log A_{X_*}(s)=o(|s|)$ 于两端。将
$$
     \int_{\mathbb R} e^{-\epsilon |s|} A_{X_*}(s)
                                  \delta_{T_s X_*}\,ds
$$
正规化成概率，取 $\epsilon\downarrow0$ 任一弱极限 $\nu$。对每个固定 $u$ 有
$$
                   \int A_X(u) q(T_u X)\,d\nu=\int q\,d\nu           \tag{3}
$$
对所有连续 $q$ 成立。因为余循环换元后指数截断只差 $e^{\pm\epsilon|u|}$ 之间的倍数。此法也允许 $A_{X_*}$ 沿整轨可积。取 $\pi=Y\nu/\int Y\,d\nu$，$d=\int j\,d\nu/\int Y\,d\nu$。

设 $F_X(t)=P_X(-t,0)$。按[尺度变换稿 (1)](scatterchange.md)，
$$
 a_X(s)^\theta F_X(t/a_X(s))=
       A_X(s) F_{T_s X}(t)+\tfrac12 t^2 a_X(s)^{\theta-2} J_X(s).
$$
对 $\nu$ 积分，右边首项按 (3) 不变，余下在零点求导，得到
$$
         (\theta-t\partial_t)\int F_X(t)\,d\pi=\tfrac d2 t^2 .
$$
[升温响应第 2 节](hotrouteband.md)保证微分和所有后续求导可交换。解常微分方程得 (1)。若 $\theta<2$ 且 $B\le0$，右侧在小 $t$ 上至多为固定负倍的 $t^2$。这与[尺度变换稿第 2 节](scatterchange.md)的单盒下界 $F_X(t)\ge-Ct^3$ 矛盾，此处只用一只单位盒的统一三阶余项。高阶结论由 (1) 求导。完全相同的 (1) 对 $P_X(t,0)$ 也成立，常数 $B$ 可换，$d,\pi$ 不变。该侧将 $t=e^v$，先对 $v$ 用光滑紧支测试取分布导数，在积分中平移测试函数，故无需降温零场解析性。

## 3　磁场单位也可以内生地消去

在升温侧定义
$$
 \begin{split}
 G_X(t,h)&=P_X(-t,h)-P_X(-t,0),\\
 \chi_X(t)&=\partial_h^2G_X(t,0),\qquad q_X(t)=-\partial_h^4G_X(t,0),\\
 U_X(t)&=\sqrt{\chi_X(t)/q_X(t)},\qquad
 D_X(t)=\chi_X(t) U_X(t)^2,\qquad
 g_{X,t}(v)=G_X(t,U_X(t)v)/D_X(t).
 \end{split}
$$
这里 $D_X(t)$ 与原格块内 $D_R$ 无关。$\chi,q$ 都严格正。确实有限图均匀磁场的偶配分比由 Lee–Yang 与阶至多一的整函数分解为 $\prod_n(1+x_n h^2)$，$x_n>0$、$\sum x_n<\infty$，按相反零点配对。由 $0\le u-\log(1+u)\le u^2/2$ 可得
$$
          0\le \chi_X(t) h^2/2-G_X(t,h)\le q_X(t)h^4/24 .           \tag{4}
$$
先在固定格距的升温实点用通常零场导数热力学极限，或用[升温复盘](hotcomplex.md)的周期耗尽，再用[升温响应](hotrouteband.md)。且 $0\le G_X(t,h)\le G_X(0,h)$，由 GKS 对均匀温度求导，因加正磁场会增大键均值。

对 $h\to+\infty$，
$$
           G_X(t,h)=o(h^2),\qquad G_X(t,h)>0\text{ 于充分大的 }h .
$$
取 $s<0$ 令 $\rho_X(e^s)h=1$。于是 $G_X(t,h)=e^{-3s}G_{T_sX}(a_X(s)t,1)$。磁上指数 $\beta_0<3/4$ 给 $e^{-3s}\lesssim h^{3/(3-\beta_0)}$，$a_X(s)t\to0$。临界 $G_Z(0,1)$ 有统一正下盖。将均匀正磁场按单位块用 GKS 分拆，取一块的对数指数矩下界，再用翻号、$\cosh x\ge1+x^2/2$ 及该块临界磁方差的正下盖即可。上盖和趋向零剂量的连续性由[体压力稿](scatterbulk.md)。故 (4) 排除 $\chi=0$ 或 $q=0$。特别 $U,D,g$ 在每个 $t>0$ 紧区中连续并对 $t$ 局部实解析，$g$ 的实自变量可任意大，磁二、四阶导数分别为 $1,-1$。

**状态方程分布。** 同 (1) 的概率，无需随 $v$、阶数或温变调整，对任一有界连续泛函 $\Phi$（实轴局部一致拓扑）
$$
 \boxed{\qquad
 t^{-\theta}\int D_X(t)\,\Phi(g_{X,t})\,d\pi(X)
                   =\int D_X(1)\,\Phi(g_{X,1})\,d\pi(X).
       \qquad}                                                     \tag{5}
$$
特别 $\int \chi_X(t)^2/q_X(t)\,d\pi$ 是严格正的纯幂，且将 $D_X(t)d\pi$ 归一化后，整条归一化状态方程的分布相同。

证明。在 $t/a_X(s)$ 处，$G_X$ 恰为 $G_{T_sX}(t,\rho_X(e^s)h)$ 乘 $e^{-3s}$。因此 $U$ 换元乘 $\rho^{-1}$，$D$ 乘 $e^{-3s}$，$g$ 完全不变。取 $B_X(t)=D_X(t)\Phi(g_{X,t})$，先令 $\Phi$ 为有限多个实点评价的多项式。则
$$
        a_X(s)^\theta B_X(t/a_X(s))= A_X(s) B_{T_sX}(t).
$$
按第 2 节积分微分得 $(\theta-t\partial_t)\int B_X(t)d\pi=0$。对任一对 $1,t$，轨道闭包的两份函数像之并紧，由实点评价分点及 Stone–Weierstrass 得全部连续泛函。(5) 成立。

## 4　对 C 的含义

这给一处在真实温变下**可计算的正值**，还同时检验任意阶热导数和归一化非线性磁响应。它也暴露了从平均压力幂律反推唯一性的障碍。即使能够证出这些精确平均式，包括归一化状态方程整个分布不变，证明仍然允许该分布在一条闭轨上平移。尤其不能将 (3) 的 $\nu$ 当作任意指定的伸缩不变测度，或将 $\pi$ 当作集中于单个切线的测度。还缺少的是能比较同一 $X$ 在不同 $t$ 的相关量、并使 (5) 的等分布升级为逐样本相等的有号估计。本稿没有由 (1) 或 (5) 推出 C。

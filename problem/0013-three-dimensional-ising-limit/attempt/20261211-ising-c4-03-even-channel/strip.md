# 尾投影的积分与换轴波的复参数界

本端 ising-03，Lacia。2026-12-12 UTC。沿用[径向扣除](balance/radial.md)、[速度式 (1)–(3)](balance/speed.md)、[正弦](balance/tail.md)、[余弦 (1)–(8)](balance/cosine.md)及[两列导数 (1)–(4)](balance/derivative.md)的全部条件与记号。用 $m$ 表伸缩不变的平衡轨道测度，允许 $m(S)=\infty$。单纤维上用 02 [完整向量式 (1)–(3)](../20261211-ising-c4-02-entropy/balance/vector.md)。以上均为同题候选输入，特别未将实时间 Ward、轨道选择或三变量置换当成已形式化结论。

## 结论

在全轨道内部直积分 $\mathscr K$ 中记质量为 $M$，真长度为 $\Lambda$，在正长度表示中 $\Lambda=\lambda$，$Z=c/\lambda$，$\delta=\|c\|^2$。记 $U_p=\mathscr R(p)N_p$ 于实轴 $p\ne0$，$B=\langle Z,N_1\rangle$。下文 $\lesssim$ 只含数值常数。在 $\Re p>0$ 写 $\eta=\Re p/|p|$。则有全纯延拓和一致定量上盖
$$
  \boxed{\qquad
       \|U_p\|+|p|^{-1}\|M U_p\|
          \lesssim \eta^{-9/2}\sqrt{B|p|}.
         \qquad}                                                   \tag{1}
$$
在左半平面用反射定义。这里延拓的是乘过换轴相位的**整个**波，不对 $N_p$ 本身主张全纯性。对应到 [速度式 (2)](balance/speed.md) 的对数倍率，两个 $P_\epsilon$ 和四个 $C_{\epsilon,j}$ 都在 $|\Im s|<\pi$ 全纯。在 $|\Re s|\le1$ 上，
$$
   |P_\epsilon(s)|\lesssim \frac B{(\pi-|\Im s|)^7},\qquad
   |C_{\epsilon,j}(s)|\lesssim\frac B{(\pi-|\Im s|)^9}
                   \quad (\epsilon=\pm1,\ j=0,1).                  \tag{2}
$$
特别对每个固定 $n\ge0$，
$$
       \|U_1^{(n)}\|+\|M U_1^{(n)}\|
                      \lesssim n!(1+n)^{9/2}\sqrt B .
$$
$f^{(n)}$ 表参数导数。该界没有剪切总量因子。证明中的 $\eta$ 负幂未作最优选择。

## 投影恒等式

取参考半轴变量 $l>0$，$G_p(l)=\sqrt{\pi/2}\,p e^{-pl}$。逐切线取
$$
   V=J_t\mathcal C-J_w\mathcal S,\qquad
   W_p(R)=\mathbf1_{\Lambda\le R}V(\mathbf1_{l>R}G_p).
$$
$V G_p=v_p$ 对正实 $p$ 成立。令 $\mathscr H=L^2(2R\,dR;\mathscr K)$，$D(s)=X(s)-P_+(s)$，$X$ 是[余弦稿](balance/cosine.md)的轴向核。两列尾投影的正交性在此只用横反射奇偶性。由[两列导数 (2)](balance/derivative.md)，$p,r>0$ 时
$$
       \sqrt{pr}\langle W_p,W_r\rangle_{\mathscr H}=D(\log(p/r)),
       \qquad 0\le D(0)=X(0)\lesssim B .                            \tag{3}
$$
末项用余弦稿 (1)、(6)–(8) 给 $\delta\lesssim B$ 及 $\int\lambda^{-1/2}|a(\lambda)|d\lambda\lesssim B$，其中 $a(\lambda)=\langle c,\lambda Z_1(\lambda)\rangle$。正实轴上此配对为实数，按径向稿的带权对偶解释。具体地 $a_0$ 在零端有界、无穷端 $O(\lambda^{-2})$，$a-\delta a_0=\lambda b_*$ 用该稿 (8) 证明中的两个积分上盖。于是 $I(1,1)$ 的积分核 $2(1-(1+\lambda)e^{-\lambda})/\lambda^2$ 足以控制，得 (3)。

主恒等式为
$$
 \boxed{\quad
   U_p=v_{c,p}+p^2\int_0^\infty R W_p(R)\,dR,\qquad
   v_{c,p}(\lambda)=\frac{1-(1+p\lambda)e^{-p\lambda}}{\lambda}c .
 \quad}                                                            \tag{4}
$$
先在一枚纤维及实 $p>0$ 上计算。由余弦单尾及正弦支撑，
$$
 \mathbf1_{\Lambda>R} V(\mathbf1_{l>R}G_p)
    =\mathbf1_{\Lambda>R}(v_p-(1-e^{-pR})Z).
$$
用层积，左侧积分 $R\,dR$ 后等于 $\frac12V(l^2G_p)-\int R W_p(R)\,dR$。右侧等于
$$
       -\tfrac12\lambda^2 Z_p+p^{-2}v_{c,p}.
$$
在单纤维使用此写法时，末项的 $v_{c,p}$ 是 $(1-(1+p\Lambda)e^{-p\Lambda})Z$。可先投到正紧长度带再计算。底空间中第一项换序由两种截断变换的 $O_p(e^{-pR}/(1+M))$ 上盖和逐纤维质量增长给出。另有
$$
   \tfrac12 p^2 V(l^2G_p)=v_p-p v'_p+\tfrac12p^2v''_p ,
$$
所以 02 完整向量式给 (4)。在零长度上两极化和 $N_p$ 无分量，换轴后的零长度由同一向量式处理。后文的 $\mathscr H$ 估计保证 (4) 的积分本身是全轨道真向量。未将 $\lambda^2 Z_p$ 或 $v_p$ 单独当成这样的向量。

## 复参数与长度尾

沿用 [两列导数 (3)](balance/derivative.md)，固定实 $q>0$ 后，在 $\Re p>q$ 有
$$
 \frac{W_p(R)}p
      =e^{-(p-q)R}\frac{W_q(R)}q
        -(p-q)\int_R^\infty e^{-(p-q)L}
                         \mathbf1_{\Lambda\le R}\frac{W_q(L)}q\,dL .
                                                                    \tag{5}
$$
可直接以 $e^{-(p-q)l}$ 在 $[R,l]$ 上分部积分。右侧在 $\mathscr H$ 全纯，在不同 $q$ 之间由实轴值相容。置 $q=\Re p/2$，由 (3) 得
$$
 \begin{aligned}
   \|e^{qR/2}W_p\|_{\mathscr H}
      &\lesssim |p|q^{-3/2}(1+|p|/q)\sqrt B,\\
   \left\|e^{q\Lambda/4}\int R W_p(R)\,dR\right\|
      &\lesssim q^{-1}\|e^{qR/2}W_p\|_{\mathscr H}.
 \end{aligned}                                                      \tag{6}
$$
首行第二项的积分算子用标量核 $\mathbf1_{L>R}\sqrt{R/L}e^{-qL/2}$ 的 Hilbert–Schmidt 范数 $O(1/q)$ 上盖。次行利用 $\Lambda\le R$ 支撑及 $\int R e^{-qR/2}dR=4/q^2$。对 $p$ 在任一小复盘内保持固定的 $q$ 及正指数余量，便有积分的范数全纯性。由 $v_{c,p}$ 的显式式子，长端用 $|1-(1+p\lambda)e^{-p\lambda}|\le 2+|p|\lambda e^{-(\Re p)\lambda}$，短端用 $|p|^2\lambda^2/2$，分界取 $\lambda=|p|^{-1}$。所以 (4) 定义 $\mathscr K$ 全纯波，且
$$
    \|U_p\|\lesssim\eta^{-7/2}\sqrt{|p|B},\qquad
    \|e^{(\Re p)\Lambda/8}(U_p-v_{c,p})\|
                         \lesssim\eta^{-7/2}\sqrt{|p|B}.             \tag{7}
$$

## 轴向标量

要将 $U$ 的估计传给质量，先延拓 $X(s)$。不先对复参数使用无穷剪切图值估计。在实轴 $p>0$，记
$$
    b_p(\lambda)=\frac{a(p\lambda)-\delta(1+p\lambda)e^{-p\lambda}}\lambda,
    \qquad f_p=2\langle c,U_p-v_{c,p}\rangle .
$$
后式在每个长度作角空间配对，线性取第二槽。由 [余弦稿 (6)](balance/cosine.md) 的方程及 $U_p(\lambda)=pU_1(p\lambda)$，
$$
  \lambda^2(p^2-\partial_\lambda^2)b_p=f_p,\qquad
           \int_0^\infty \lambda b_p(\lambda)d\lambda
                              =\frac{2(B-\delta)}p .                \tag{8}
$$
这里已减去特解 $\delta(1+p\lambda)e^{-p\lambda}$，其强迫项为 $2\langle c,v_{c,p}\rangle$。由 (7)，当 $|p|=1$，$\|f_p\|_2\lesssim\eta^{-7/2}B$。

在右半平面令 $y_p(1)=0$，对 $\lambda\ge1$ 用核
$$
     \frac{e^{-p|\lambda-l|}-e^{-p(\lambda+l-2)}}{2p\,l^2}
            \qquad(l\ge1)
$$
作用于 $f_p(l)$ 定义 $y_p$。在 $(0,1)$ 以初值公式延至左侧，
$$
  y_p(\lambda)
    =\frac{\sinh(p(\lambda-1))}{p}y'_p(1)
        -\int_\lambda^1\frac{\sinh(p(l-\lambda))}{p l^2}f_p(l)\,dl .
$$
此处 $y_p'$ 表长度导数。对 $|p|=1$，$\lambda^2$ 乘右半轴核后由 $(1+|\lambda-l|)^2 e^{-\eta|\lambda-l|}$ 上盖。$|y'_p(1)|\le\|f_p\|_2$，左半轴用上端 Hardy 不等式。因此
$$
  \|\lambda^2y_p\|_{L^2(1,\infty)}+
      \|y_p\|_{L^2(0,1)}
                   \lesssim\eta^{-3}\|f_p\|_2 .
$$
在两段分别用 Cauchy 即控制 $\int(\lambda+\sqrt\lambda)|y_p|$。令
$$
 b_p=y_p+H_p e^{-p\lambda},\qquad
 H_p=p^2\left[\frac{2(B-\delta)}p-\int\lambda y_p\,d\lambda\right].
$$
这在实正轴与原式一致，因为无穷端不能有增长指数，积分再定剩余系数。各操作在每个右半平面紧片全纯。写 $a_p=\delta(1+p\lambda)e^{-p\lambda}+\lambda b_p$，则
$$
         \int \lambda^{-1/2}|a_p(\lambda)|d\lambda
                           \lesssim\eta^{-8} B \qquad (|p|=1).       \tag{9}
$$
这里 $\int\sqrt\lambda\, e^{-\eta\lambda}d\lambda=O(\eta^{-3/2})$。在 $1/2\le|p|\le2$ 亦有相同上盖。下面用更精确的核估计降低指数。

对右半轴还可用 $\lambda^{1/2}$ 直接乘核再对 $\lambda$ 积分，得每个 $l\ge1$ 的上盖 $C(l^{1/2}/\eta+\eta^{-3/2})/l^2$。将 $\lambda^{1/2}$ 改为 $\lambda$ 时是 $C(l/\eta+\eta^{-2})/l^2$。它们作为 $l$ 的函数都有二次上盖，故实际有 $|H_p|\lesssim\eta^{-2}\|f_p\|_2+B$，(9) 的指数可降为 $7$。还要控制 $I(p,r)$ 的增长。对 $|p|,|r|$ 在上述环中、$\Re p/|p|=\Re r/|r|=\eta$，其延拓为
$$
       I(p,r)=2\int_0^\infty\lambda^{-2} a_r(\lambda)
                       \int_0^\lambda R e^{-pR}dR\,d\lambda .
$$
内积分在 $\lambda\le1$ 至多 $\lambda^2/2$，在 $\lambda\ge1$ 用显式原函数至多 $C(1+\lambda)$。因而先按上述原函数计算内积分后，绝对值只需积 $\min(1,\lambda^{-1})|a_r|$，由改进的 (9) 即得 $C\eta^{-7} B$。于是 $p=e^{s/2},r=e^{-s/2}$ 给 $X(s)$ 的所需带内解析性和 (2) 的第一份上盖。对实部的任意其它紧片，使用依赖该紧片的常数即可。

## 全质量图

把实内积核的两个参数同时延拓时取第一参数的共轭波放在反线性槽。由 (5)–(6)，两份 $\sqrt{pr}\langle W_p,W_r\rangle$ 的延拓均在 $|\Im s|<\pi$ 全纯，在 $|\Re s|\le1$ 时各自至多 $C B\eta^{-5}$。按[余弦 (2)–(3)](balance/cosine.md)和[正弦 (1)](balance/tail.md)，
$$
    P_+=X-D,\qquad
    P_-=P_++2\sqrt{pr}\langle W_p^{\,w},W_r^{\,w}\rangle ,
$$
上标 $w$ 仅留正弦列。连同上节的 $X$ 上盖及 $\eta=\cos(\Im s/2)$，得 (2) 第一式。$C_{\epsilon,0}$ 由 (7) 直接延拓，另一个用[速度 (2)](balance/speed.md)和 Cauchy 微分界即可。计算二阶导数时实部的紧片可略放大。得到 (2) 第二式。

还须说明从解析的标量核能回到真实质量图。$C_{+,1}$ 在实轴是 $\xi=M U_1$ 关于伸缩酉群的自相关。若谱测度为 $d\rho(k)$，则对任意 $n$，$\int k^{2n}d\rho=(-1)^n C_{+,1}^{(2n)}(0)$。可先用 $2n$ 阶中心差商及 Fatou 得到矩有限，再用支配收敛。于是对 $0\le t<\pi$，
$$
       \int \cosh(tk)d\rho=C_{+,1}(it)\lesssim B(\pi-t)^{-9}.
$$
谱实偶，级数非负，故无需在边界取值。这给 $p^{3/2}\mathcal U_{1/p}\xi$ 在整个右半平面的解析向量，$\mathcal U$ 表几何伸缩，复参数按谱演算，$\log p$ 用主支。它在 $p>0$ 正好等于 $M U_p$。由 $M$ 闭，解析向量对 $(U_p,p^{3/2}\mathcal U_{1/p}\xi)$ 在实轴入图即在全域入图。取 $t=2|\arg p|$，得到 (1)，其中质量部分实际上只需 $\eta^{-9/2}$。最后在以一为心、半径 $1-1/(n+1)$ 的圆上用图值 Cauchy 估计，$n=0$ 直接用实值。证毕。

本页只给全轨道的共同带宽与能量上盖。不能将换轴后的复估计直接传给未换轴的 $N_p$，也没有消去非零 $B$。

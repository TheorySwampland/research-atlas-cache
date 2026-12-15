# 一份格点构形在全部实格距上的绝对磁化比

用[带权集中 (6)](curvature-small.md#带权-lipschitz-读数的集中)得到[绝对磁化判据](absolute.md)的单份构形版本。每个半径只在原点附近一只指定格盒内取少量平移。位置和样本数预先固定，对所有窗共同使用，不随机挑格距。以下概率均针对题定无限格自由态。

## 取样

对 $2^j\le R<2^{j+1}$，令 $K=K_j\in\mathbb N$，$m=\lceil K^{1/3}\rceil$。在 $\{1,\ldots,m\}^3$ 中按字典序取前 $K$ 个点 $y_i$，中心定为
$$
 x_i=2^j\lceil K^{2/3}\rceil y_i .
$$
对任意固定 $f\in\mathcal P$，取 $U_R^{(i)}=R^{-3}\sum_z f((z-x_i)/R)\sigma_z$，定义
$$
 \widehat A_R(f)=\frac1K\sum_i |U_R^{(i)}|,\qquad A_R(f)=E|U_R^{(1)}|.
$$
本篇用 $R$ 记长度，即 $A_R$ 是[入口式 (1)](absolute.md#判据) 中的 $A_{1/R}$。每张固定表只需读取半宽 $O_f(RK)$ 的格盒。设 $K_j/\log(j+2)\to\infty$，则几乎必然
$$
 \sup_{2^j\le R<2^{j+1}}
 \left|\frac{\widehat A_R(f)}{A_R(f)}-1\right|
 =O_f\left(\sqrt{\frac{\log(j+2)+\log(K_j+1)}{K_j}}\right)=o(1). \tag{1}
$$
可例如取 $K_j=\lceil\log(j+2)\log\log(j+4)\rceil$。任意给定可数窗族的 (1) 在同一个概率一事件上成立。

## 证明

令 $q_j=q(2^j)$，见[滑动红外比较 (5)](curvature-stable.md#稳定半群与可用输入)。有 $A_R(f)\asymp_f q_j$。对半径固定的读数，$Z_R=K^{-1}\sum U_R^{(i)}$ 满足 $Z_R\pm\widehat A_R(f)$ 都随格点自旋递增。对两个不同中心的窗，位移至少为 $c R K^{2/3}|y_i-y_l|$。当 $K$ 足够大，按[远点上盖 (4)](curvature-mirror.md#镜面比较)及滑动红外界，
$$
 E U_R^{(i)} U_R^{(l)}\le C_f q_j^2 K^{-2/3}|y_i-y_l|^{-1}.
$$
对每个 $i$，$\sum_{l\ne i}|y_i-y_l|^{-1}\le C m^2$。对角项本身为 $O_f(q_j^2)$，故 $E Z_R^2\le C_f q_j^2/K$。由 (6) 的集中及指数 Markov 不等式，
$$
 \Pr\big(|\widehat A_R(f)-A_R(f)|>u q_j\big)\le 2e^{-c_f K u^2}.   \tag{2}
$$

为覆盖连续格距，记 $R=2^je^t$，$0\le t\le\log2$，端点暂用左档中心。令
$$
 D_j=K^{-1}\sum_i\sup_t |\partial_t U_R^{(i)}|.
$$
$E D_j\le C_f q_j$，因为每个上确界至多是左端绝对导数加区间内绝对二阶导数的积分，窗导数仍是有一致上盖和紧支撑的测试。每个格点的翻转代价由各中心导数窗的逐格绝对上确界之和乘 $2/K$ 控制。可取一枚固定的紧支非负窗在尺度 $2^j$ 支配这些权重。因此用同一中心的方差估计和 (6)，
$$
 \Pr(D_j>C'_f q_j)\le 2e^{-c_f K}.
$$
区间上按步长 $u\le1$ 取网，网点用 (2)，网间用 $D_j$ 及其期望。右端得到 $C_f u^{-1}e^{-c_f K u^2}$。取 $u=C_f''\sqrt{(\log(j+2)+\log(K+1))/K}$，常数充分大使概率可和，即得 (1)。

## 过线与固定宽区间

取任意一张可数稠密的正窗表 $\mathcal P_0\subset\mathcal P$，用逐紧支撑光滑拓扑。则
$$
 \boxed{\quad \mathrm C\quad\Longleftrightarrow\quad
 \text{几乎必然对所有 }f,g\in\mathcal P_0,\quad
     \widehat A_R(f)/\widehat A_R(g)\text{ 有极限}.\quad}           \tag{3}
$$
等价地，可只记录 $\widehat A_R(f)>c\widehat A_R(g)$ 是否成立，每对窗要求除至多一个正有理 $c$ 外最终不变。因为分母充分晚严格为正，(1) 与[绝对磁化判据](absolute.md#判据)可直接传递。

若 C 失败，则某一对窗、某个非退化紧正区间 $I$ 以及固定 $b>1$，存在两列预定的充分分离的区间 $[R_l,bR_l]$ 和 $[S_l,bS_l]$，使几乎必然对全部充分大的 $l$，所有 $c\in I$ 在前一段上都严格过线，在后一段上都严格不过线。确实，取 $I$ 严格包含在确定比值的上下极限之间，留出固定余量。确定比值在 $\log R$ 上一致 Lipschitz，来自正窗下盖和窗导数二范数上盖。故可保留一个固定长度的对数区间，再用 (1) 即得。

若只取 $K_j=\lceil m\log(j+2)\rceil$、固定大整数 $m$，相同证明给 (1) 左边的上极限 $\le C_f/\sqrt m$，常数与 $m$ 无关。于是也可在 (3) 中对每对窗只要求经验比值的振幅随 $m\to\infty$ 的下极限为零。该次序先送 $R$ 再送 $m$。

这些结果将配置间的随机波动与原格均值随尺度的变化分离。它们没有证明原格均值的跨尺度极限。

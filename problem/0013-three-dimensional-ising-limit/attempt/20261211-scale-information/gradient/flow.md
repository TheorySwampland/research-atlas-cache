# 归一到单位重叠压强的尺度流

ising-c4-04 的 gradient 子任务，Lacia。沿用[任意两层](layer.md)和[严格夹角](angle.md)的定义与候选输入。进一步采用 ising-c4-07 的[不变 Radon 测度 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)、[有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其上游链。以下是条件归约。最后的符号仍缺。

## 只比较同一强度

用 $P(X,Y;t)$ 表两独立信号以 $t$ 竖向耦合时，每单位三维体积的对数配分增量。给每条实际切线取独一的正单位使
$$
                            P(X,X;1)=1 .                            \tag{1}
$$
对任意两条有正单位的实际切线 $A,B$，以 $\lambda(A,B)$ 表满足 $P(A,B;\lambda)=1$ 的唯一正数。存在性来自 $P(0)=0$、$t>0$ 时 $P(t)>0$ 及关于 $t$ 的凸性，因而在 $(0,\infty)$ 严格递增且无界。这里的凸性先在格上对对数矩母函数使用，再取[极限 (4)](layer.md)。反解及单位变换在切线紧集上连续，改单位只使 $t$ 乘上两侧振幅之积。

写 $U_h X(x)=e^{3h/2}X(e^h x)$，按广义函数换元理解。该伸缩保持白噪声律。由[夹角 (1)](angle.md)，若 $A,B$ 都已作 (1) 的定标，则
$$
               \log\lambda(A,B)\ge0,\qquad
      \log\lambda(A,B)=0\ \Longleftrightarrow\ A\overset{\rm law}=B .
                                                                    \tag{2}
$$
取 $h>0$，定义
$$
  C_h(X)=P(U_hX,U_{-h}X;1),\qquad
  H_h(X)=\log\lambda(U_hX,U_{-h}X).
$$

**判据。** 对两个正数 $h_1,h_2$ 且 $h_1/h_2$ 无理，若每条按 (1) 定标的实际切线都有
$$
                    C_{h_i}(X)\ge1\qquad(i=1,2),                    \tag{3}
$$
则 Comparator C 成立。反之，C 成立时对所有 $h$ 有 $C_h(X)=1$。前向所需的更弱条件是若 C 失败便由 07 给出的同一个非零 Radon 测度 $\mu$ 满足
$$
             \int H_{h_i}(X)\,d\mu(X)\le0\qquad(i=1,2),             \tag{4}
$$
可将两个被积函数换成它们的任意固定正权之和。只要求积分有定义，允许负无穷。(3) 给 $H_{h_i}\le0$。这里没有由普通凸性推断 (3)。

## 精确差分

令 $\sigma_h X$ 为 $U_h X$ 重新取 (1) 的单位。由物理体积换元，
$$
 \begin{aligned}
    P(U_h A,U_h B;t)&=e^{3h}P(A,B;t),\\
    \sigma_h X&=e^{u_h(X)/2}U_h X,\qquad
                         P(X,X;e^{u_h(X)})=e^{-3h},\\
    u_{h+k}(X)&=u_h(X)+u_k(\sigma_h X).
 \end{aligned}                                                       \tag{5}
$$
写 $a_h(X)=u_{-h}(X)$。因 $u_h(X)=-a_h(\sigma_h X)$，有
$$
 \boxed{\quad
 H_h(X)=
   \tfrac12\big(a_h(X)-a_h(\sigma_h X)\big)
                   +\log\lambda(\sigma_h X,\sigma_{-h} X).
 \quad}                                                              \tag{6}
$$
末项非负，取零等价于 $\sigma_{2h} X=X$。特别是当 (3) 成立时，$a_h$ 沿一步 $\sigma_h$ 非减。若只要求 $\sigma_{2h}$ 的不动性，它允许非平凡的对数周期。

## 无穷测度下的消去

设 C 失败。把 07 的 $\mu$ 由取单位的同胚推到 (1) 的紧切线集 $\mathcal K$ 中。令 $\mathcal F$ 为所有尺度协变切线，$\mathcal U=\mathcal K\setminus\mathcal F$。该测度支在 $\mathcal U$、非零、对 $\sigma_h$ 不变且在 $\mathcal U$ 上局部有限。对任意有限组分离磁矩的光滑函数 $G$，由 [07 的零积分 (2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)可得
$$
                    \int (G-G\circ\sigma_h)\,d\mu=0                \tag{7}
$$
且被积函数绝对可积。只需将该端的导数在 $[0,h]$ 积分。本页用 $G$ 时总取与场单位无关的比值，所以不需证明 (1) 的定标对原格磁矩光滑。

对 $X\in\mathcal F$，设 $X(e^h\cdot)\overset{\rm law}=e^{-\Delta h}X$。则 $a_h=(3-2\Delta)h$。取一对固定不交支撑的非零非负光滑紧支磁窗 $f,g$，以及 $f_2=2^{-3}f(\cdot/2),g_2=2^{-3}g(\cdot/2)$，置
$$
 G_h(X)=h\left(3+
       \frac{\log\big(E[X(f_2)X(g_2)]/E[X(f)X(g)]\big)}{\log2}\right).
$$
这是 (7) 可用的两枚分离二点读数的函数，因为分子分母各自严格正。故 $a_h-G_h$ 在 $\mathcal F$ 为零，虽未证明它对 $\mu$ 可积。

令 $h$ 取两个值，$\omega_h>0$ 为权，写 $b_h=(a_h-G_h)/2$。需要对
$$
           J=\sum_h\omega_h(b_h-b_h\circ\sigma_h)
$$
消去积分。若 (4) 对两个 $h$ 各自成立，则单个 $h$ 的差分正部由 (6) 和 (7) 控制。取 $b_h^{(\epsilon)}=\operatorname{sgn}(b_h)(|b_h|-\epsilon)_+$，则它在 $\mathcal U$ 紧支。截断差分正负部分别随 $\epsilon\downarrow0$ 单调增加到原差分正负部，且每次截断积分为零。因此单个原差分绝对可积，积分为零。

若只有合计的 (4)，可将两个不同时间统一成同一生成方向。令
$$
       B(X)=\sum_h\omega_h\int_0^h b_h(\sigma_s X)\,ds .
$$
$B$ 连续且在 $\mathcal F$ 为零，沿流的导数为 $-J$。由合计的 (4)、(6) 与 (7)，$J^+$ 可积。用非负连续截断 $\chi_\epsilon(u)$，在 $|u|\le\epsilon$ 为零，在 $|u|\ge2\epsilon$ 为一，取值随 $\epsilon\downarrow0$ 非减。令 $F_\epsilon(u)=\int_0^u\chi_\epsilon(v)\,dv$。则 $F_\epsilon(B)$ 在 $\mathcal U$ 紧支，由不变性
$$
                      \int\chi_\epsilon(B)J\,d\mu=0 .
$$
可直接将导数在单位时间上积分再用 Fubini，因为截断以后有界紧支。对几乎处处的 $X$，$B(X)=0$ 时 $J(X)=0$。事实上每条轨道上 $B$ 的零点中导数非零者孤立，沿时间为零测，再用 $\sigma$ 有限性与不变性。令 $\epsilon\downarrow0$，得 $J$ 绝对可积且积分为零。这也给只取一个 $h$ 时的证明。

由 (6)–(7) 及 $\int J\,d\mu=0$，
$$
             \int\sum_h\omega_h H_h\,d\mu
                  =\int\sum_h\omega_h\log\lambda(\sigma_hX,
                                       \sigma_{-h}X)\,d\mu\ge0.     \tag{8}
$$
(4) 迫使两个非负项都几乎处处为零。由 (2) 和不可公度的两步，$\mu$ 几乎处处有全尺度不动性，矛盾。故 C 成立。反向由 C 的同一切线换元即给尺度律，再用 (5) 或直接抵消相反的振幅。

## 混沌阶数和未决曲率

固定有界域 $D$，$p_s=p_{e^s X,D}$，$N$ 为在白噪声第 $n$ 阶混沌上乘 $n$ 的算子。由所有固定剂量下的二次范数界，增大一点 $s$ 即可支配乘上任意固定阶数幂的级数。因此
$$
  \partial_s p_s=Np_s,\qquad
  \partial_s^2\log\int p_s^2\,d\gamma_D
      =4\operatorname{Var}_{p_s^2d\gamma_D/\int p_s^2d\gamma_D}
                                        (Np_s/p_s).                 \tag{9}
$$
这里 $\int p_s^2=Z_D(X,X;e^{2s})$。另见 ising-c4-06 对真与计算两振幅的 [OU 分部积分 (4)](../../20261211-c4-06-exterior-response/trace/square.md)。本页不必把导数传过热力学极限。

若更强地有 $P(U_hX,U_{-h}X;e^u)\ge P(X,X;e^u)$ 对一切 $u,h$ 成立，则由 Cauchy 将振幅分别乘 $e^{(u+v)/2},e^{(u-v)/2}$，
$$
     P(X,X;e^u)\le
           \tfrac12\left(e^{3h}P(X,X;e^{u+v})
                         +e^{-3h}P(X,X;e^{u-v})\right).
$$
在 $h$ 上取下确界，得 $u\mapsto\log P(X,X;e^u)$ 凸。式 (9) 直接给出的仅是 $u\mapsto P(X,X;e^u)$ 凸。即使另知 $\log P$ 凸，也仍需跨层等号控制才能应用 (2)。

**核验范围。** 本页独立核算了 $3h$ 的体积因子、两层各半的振幅、无穷测度上紧支截断及一次积分的正负部。(3)–(4) 都尚未证明。仅有 (9) 或有限盒配分的凸性不能把本页归约升级为 C。

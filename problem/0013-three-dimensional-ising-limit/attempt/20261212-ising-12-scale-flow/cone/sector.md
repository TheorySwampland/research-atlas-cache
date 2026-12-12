# 从单楔线性和到有限个角扇区的乘积

ising-12，Lacia。固定题定三维单位键最近邻临界零场无限自由态，$\gamma(X)$、$K_X(1)=1$、$v_\epsilon$ 和盘的实图按[质量稿](mass.md)。使用 t16x 的[零层半面和楔对偶 (1)](../../20261211-ising-kac-fold/modular/wedge.md)、07 的[平面可加性与去缝](../../20261211-ising-c4-07-radial-comparison/cone/slice.md)、02 的[盘外删除 (4)](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)和[盘心配对](../../20261211-ising-c4-02-entropy/front/center.md)。以下是对这些上游的条件归约。实空间相交与代数相交分开使用。

## 结论

令 $H_n=\{x\in\mathbb R^2:n\cdot x>1\}$，$n$ 为平面单位方向。用 $\mathcal M(H_n)$ 的**全部**有界元作外部探针，允许非线性、非乘法及非自伴元。下文的中心分数是一个外部探针空间所给的最优值，用 (3) 定义，分数不随探针归一化改变。

* 取所有方向的单楔算子之有限线性和，记分数为 $a(X)$。则对一个共同 $c>0$，

$$
     \boxed{\quad
       c_*K_X(2)\le a(X)\le (4/\pi)K_X(4/\pi)\le1-c,
                                      \qquad c_*>3/2 .\quad}        \tag{1}
$$

* 等分 $m\ge3$ 个方向，每个方向至多用一个算子，按角度固定次序相乘，再取这些乘积的有限线性和，记分数为 $b_m(X)$。也可只用相应开角扇区中的算子，此时各因子两两对易。两种版本各自满足，对于每个 $s>\sec(\pi/m)$，

$$
 \boxed{\begin{aligned}
    K_X(s)\gamma(\sigma_{\log s}X)&\le b_m(X)\le\gamma(X),\\
     0\le \inf_X\gamma(X)-\inf_X b_m(X)&\le C m^{-2}.
 \end{aligned}}                                                     \tag{2}
$$

这里上、下确界总取题定模型的全部实际磁切线。特别由[两侧极限 (1)](radius.md#极限区间)，完整 C 等价于 $\limsup_{m\to\infty}\inf_X b_m(X)\ge1$。不必把所有 $m$ 放到同一份矩阵调节上。若只取单楔的任意线性和，即使方向数不受限，(1) 也给出严格障碍。这里 $m$ 控制不同方位的因子数，没有限制每个因子内部的复杂度。

## 外部图上的分数

取任一复线性探针空间 $\mathcal B\subset\mathcal M(D)'$，其中 $D$ 是半径一的开盘。$c>0$ 时在两槽空间用范数 $\|(\xi,\bar\eta)\|_c^2=\|\xi\|^2+c\|\eta\|^2$。记

$$
 \mathcal E_c(\mathcal B)=
   \overline{\{(B\Omega,-c^{-1}\overline{B^*\Omega}):B\in\mathcal B\}},
             \qquad P_{\mathcal B,c}=\operatorname{proj}_{\mathcal E_c(\mathcal B)}.
$$

无需 $\mathcal B$ 为代数。定义分数

$$
 \boxed{\quad
 q(\mathcal B)=\lim_{\epsilon\downarrow0}
     \int_0^\infty\sup_{B\in\mathcal B}
       \frac{|\langle v_\epsilon,B\Omega\rangle|^2}
            {\|B\Omega\|^2+c^{-1}\|B^*\Omega\|^2}
                         \frac{dc}{\pi c^{3/2}} .
           \quad}                                                   \tag{3}
$$

零分母取零。$B$ 可依赖权 $c$。被积上确界恰为 $\|P_{\mathcal B,c}(v_\epsilon,0)\|_c^2$。闭包独立于同拓扑的范数选择，投影可测性也可由逐个有理有限线性组合在可分的两槽中取稠密逼近得到。

若 $\mathcal B=\mathcal A'$ 且真空对 $\mathcal A$ 循环分离，则 $\mathcal E_c(\mathcal B)$ 是 $\mathcal G(\mathcal A)$ 的正交补。事实上对 $(A\Omega,\overline{A^*\Omega})$ 的配对相消，反向为 Tomita 反线性伴随的图。故取 $\mathcal B=\mathcal M(D)'$ 时 (3) 为 $\gamma(X)$。一般 $\mathcal B$ 的投影向量在加权直积分中也随 $\epsilon\downarrow0$ 强收敛，因为两窗之差受整份外部图的投影模平方积分控制，后者按 02 的去窗收敛。以 $u_{\mathcal B}$ 表极限。$\mathcal B_1\subset\mathcal B_2$ 时，

$$
       q(\mathcal B_2)-q(\mathcal B_1)
                    =\|u_{\mathcal B_2}-u_{\mathcal B_1}\|^2 .
                                                                    \tag{4}
$$

## 单个方向的线性和

置 $\mathcal B_{\rm lin}=\operatorname{span}_{\mathbb C}\bigcup_n\mathcal M(H_n)$。取 $W_n=\{(t,x):n\cdot x+|t|<1\}$。由楔对偶，$\mathcal E_c(\mathcal B_{\rm lin})^\perp$ 为所有 $\mathcal G(\mathcal W(W_n))$ 的交。对标准实空间 $V$，图 $\mathcal G_V$ 中的两槽 $(\xi,\bar\eta)$ 等价于

$$
                (\xi+\eta)/2\in V,\qquad
                        (\xi-\eta)/(2i)\in V .
$$

故这些图的交正是水平切楔实空间交 $\mathsf H_{\rm hor}$ 的 Tomita 图。$\mathsf H_{\rm hor}$ 含真实盘实空间且在每个所用楔实空间内，因而标准。注意这里取了线性和的闭包，未取并生代数的图。

每个水平切楔实空间都被实质量谱投影保持。故[逐质量证明](mass.md#质量窗上的半圆估计) 对 $\mathsf H_{\rm hor}$ 逐字适用，[整轨道角平均](orbit.md#实际磁点的极限) 也只需每个水平方向。对后者，若只取距离恰为一的楔，则不必送 $s\downarrow1$，原式 (3) 可直接在 $s=1$ 使用。因此 $a(X)=q(\mathcal B_{\rm lin})=q_{\mathsf H_{\rm hor}}$ 满足 (1)。此处没有假定 $\mathsf H_{\rm hor}$ 与全部时空方向的楔实交相同。

## 角扇区的乘积

令 $n_j=(\cos(2\pi j/m),\sin(2\pi j/m))$，$0\le j<m$，令 $V_j$ 是在 $H_{n_j}$ 内且与 $n_j$ 夹角严格小于 $\pi/m$ 的开扇区。置

$$
     \mathcal B_m^0
        =\operatorname{span}_{\mathbb C}
             \{B_0\cdots B_{m-1}:B_j\in\mathcal M(V_j)\},
$$

$\mathcal B_m$ 同式但改取 $\mathcal M(H_{n_j})$。有
$\mathcal B_m^0\subset\mathcal B_m\subset\mathcal M(D)'$。前者由两两对易的代数生成，故是含单位的 $*$ 代数，后者的因子可能不对易，不要求有相同性质。取 $q(\mathcal B_m^0)$ 或 $q(\mathcal B_m)$ 即为上述 $b_m$ 的两个版本。

若 $|x|>\sec(\pi/m)$ 且 $x$ 不在有限条分界射线上，则 $x$ 落在某一 $V_j$，因为最近方向与其夹角至多 $\pi/m$。由 07 的平面可加性与去缝，$\bigvee_j\mathcal M(V_j)$ 包含半径 $\sec(\pi/m)$ 的整份外部开片代数 $\mathcal N$。可先对外部每个紧含的小圆盘去掉其中经过的有限条缝，再对小圆盘穷尽。按 02 的盘外删除，任取 $s>\sec(\pi/m)$，有

$$
      \mathcal M(D_s)'\subset\mathcal N
                 \subset\bigvee_j\mathcal M(V_j).
$$

$\mathcal B_m^0$ 对后者强星稠密，故 (3) 下盖为 $q(\mathcal M(D_s)')=K_X(s)\gamma(\sigma_{\log s}X)$，上盖由包含给出。这也解释了为何对 $s$ 用严格不等号，无需假设半径恰为 $\sec(\pi/m)$ 时的对偶性。

在 (2) 取 $s=1+C_0/m^2$，可选绝对常数 $C_0$ 使全部 $m\ge3$ 满足要求。$K_X(1)=1$，由质量表示 $|K_X'(r)|$ 在 $r\ge1$ 一致有界，故 $K_X(s)\ge 1-C_1/m^2$。再取全体下确界即得 (2)，使用 $\gamma(X)$ 一致有界。不能从中直接推出每一条切线上的 $O(m^{-2})$ 误差，因为读的是 $\sigma_{\log s}X$ 上的中心值。

## 跨方向的增益

可以把 $\mathcal B_m$ 放大为 $\mathcal B_{\rm lin}+\mathcal B_m$，两侧夹逼不变。取此版本后，(4) 给出了消去所有单楔投影的余量。若 $\gamma(X)\ge1$ 对所有 $X$ 成立，则 (1)–(2) 迫使该增益对所有充分大的 $m$、所有实际切线均有统一严格正下盖。仅由图包含已知其非负，尚未得到补足 $1-a(X)$ 所需的定量下盖。

对一枚给定 $X$，在除至多可数个半径之外，$q_X(s+)=q_X(s)$，故换单位到这些半径时 $b_m$ 的两种版本均趋于 $\gamma$。在这些半径上，(4) 还精确给 $\gamma-a$ 为使用跨方向乘积后的最优增益。极值结论 (2) 无须略去半径。

## 对数尺度窗上的面积误差

(2) 还蕴涵，对所有实际切线、所有实数 $u$、任意 $T>0$，

$$
      0\le\int_u^{u+T}
             \big(\gamma-b_m\big)(\sigma_t X)\,dt
                          \le C(1+T)m^{-2}.                          \tag{5}
$$

取 $\eta=\log(1+C_0/m^2)$。以 $h(t)=\gamma(\sigma_t X)$ 记沿轨道的值。它有一致上界，且 $K_X(e^t)h(t)$ 非增。沿同一轨道的扇区版分数也有可测性。换回原场后，整份探针由阈值 $e^t$ 的外半面或外扇区得到，随 $t$ 增大而缩小。因此 $K_X(e^t)b_m(\sigma_t X)$ 也非增。由 (2)，

$$
      0\le h(t)-b_m(\sigma_t X)\le h(t)-h(t+\eta)+C\eta .
$$

积分后前两项只留下两个长度 $\eta$ 的端窗，得 (5)。此外 02 的 $B(X)=\exp\int_0^\pi \log K_X(2\sin\theta)\,d\theta/\pi$ 沿轨道有一致有界一阶导数，由质量表示和滑动幂即可。于是

$$
    0\le\sup_X\big(B(X)-b_m(X)\big)-
                 \sup_X\big(B(X)-\gamma(X)\big)
                     \le C m^{-2}.
$$

这里把第二个上确界中的取样点换成 $\sigma_\eta X$ 即可。若完整 C 失败，上述极限严格正，用 02 [中心等号判据](../../20261211-ising-c4-02-entropy/front/middle.md#结论)。这给两种误差上盖，均未识别实际值。

## 两份损失不能同时趋零

令 $L(r)=rK_X(r)$，$r_0=4/\pi$。质量表示给 $\log L$ 凸，且严格凸。若不严格，则正质量测度集中于一点，和 $L(r)$ 的大尺度多项式双边界矛盾。因此

$$
      \log B(X)=\int_0^\pi \log L(2\sin\theta)\,\frac{d\theta}\pi
                            >\log L(r_0).
$$

严格差在实际切线上一致。确实两端连续，端点奇性由共同的 $C(1+|\log\sin\theta|)$ 支配，切线集紧。于是存在绝对 $\delta>0$ 使

$$
       \big(B(X)-\gamma(X)\big)+
                \big(\gamma(X)-a(X)\big)\ge\delta .                \tag{6}
$$

前一项是同一实际盘的半圆上界余量，后一项是从单楔线性和到实际盘的图增益。两者均非负。在 $B-\gamma$ 小于 $\delta/2$ 的每个半径上，后一项至少 $\delta/2$。这一结论要求保留两项的区别。不能从它单独推断 $B=\gamma$。

## 若只允许两楔乘积

以下另列一条图核充分条件，尚未在实际模型证明。以 $N_i=\mathcal M(H_{n_i})$ 记所有方向的外半面代数。令 $\mathcal B_{(2)}$ 为任意两者乘积的复线性张成，包含所有单楔算子。设 $\xi,\eta$ 对所有这些探针满足

$$
                 \langle\eta,B\Omega\rangle
                      =\langle B^*\Omega,\xi\rangle
                             \quad (B\in\mathcal B_{(2)}).          \tag{7}
$$

每个 $N_i\Omega$ 上定义 $T_i^0 A\Omega=A\xi$，$T_i=\overline{T_i^0}$。取
$\zeta_i=(1+T_i^*T_i)^{1/2}\Omega$。若对每对满足 (7) 的向量，方向集可由有限步连通，其中允许连接 $i,j$ 的条件为

$$
       \overline{(N_i\cap N_j)\zeta_i}
           =\overline{(N_i\cap N_j)\zeta_j}=\mathcal H,             \tag{8}
$$

则 $\mathcal E_c(\mathcal B_{(2)})$ 就是全体外半面并生代数的外图。因此两楔乘积在取切线下确界时已经无误差。

证明。$\Omega$ 对每个 $N_i$ 循环分离。由 (7) 对 $A^*B$ 使用，有

$$
         \langle A\eta,B\Omega\rangle=
                       \langle A\Omega,B\xi\rangle
                   \quad(A\in N_i,\ B\in N_j).
$$

故 $B\Omega\mapsto B\xi$ 在全部 $N_j\Omega$ 的线性张成上定义无歧义且可闭，伴随在各 $N_i\Omega$ 上执行 $A\Omega\mapsto A\eta$。每个 $T_i$ 与 $N_i$ 的酉逐个对易，包括域不变性，由定义域上的左右乘法直接检查并取图闭包。因此经 $v\mapsto (1+T_i^*T_i)^{1/2}v$ 等距识别 $T_i$ 的图空间与 $\mathcal H$ 后，$A\Omega$ 对应 $A\zeta_i$。所以 (8) 保证 $(N_i\cap N_j)\Omega$ 同时是两张图的核，$T_i=T_j$。连通性使所有 $T_i$ 相同，记为 $T$。其图对全部 $N_i$ 的对角作用约化，故对 $\bigvee_i N_i$ 亦然。$T\Omega=\xi,\ T^*\Omega=\eta$ 给 (7) 对整个并生代数成立。比较正交补即得外图相同。最后用 (2) 夹逼下确界。

(8) 中的循环向量已经改变。仅凭真空对开交集循环不能替代它。一个单独的图核反测如下。在 $\ell^2(\mathbb N)$ 取 $D e_n=n e_n$，选单位向量 $h$ 正比于 $(1/n)_{n\ge1}$。$D^{-1}(h^\perp)$ 在普通范数中稠密，因为其正交补中的 $v$ 满足 $D^{-1}v\in\mathbb C h$，而 $h\notin\operatorname{Dom}D$。在该稠密线性空间内选正交归一基 $f_n$，再选 $s_n>0$，$\sum s_n^2=1$ 且 $\sum s_n^2\|D f_n\|^2<\infty$。则 $\Omega=\sum s_n e_n\otimes f_n$ 对 $B(\ell^2)\otimes1$ 循环分离，$1\otimes D$ 与该代数强对易、下界为一，但 $(1\otimes D)\Omega$ 在第二槽落入 $h^\perp$，失去循环性。此例只反测一般的换向量推理，并不否定满足 (7) 的实际楔族的 (8)。

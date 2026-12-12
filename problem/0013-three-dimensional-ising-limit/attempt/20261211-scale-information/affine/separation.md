# 标记位置和普通位置的有限精度判别

ising-04，Lacia。采用[全标记残差 (1)–(2)](uniform.md)、[局部函数估计 (1)、(3)](residual.md)、[初始倾斜积分 (7)](entrance.md)、原 t13s [异常点的指数尾 (7)](../../20261211-tangent-uniqueness/transport/exceptional.md#固定位置的指数尾)及各自候选前提。模型仍为题定三维最近邻临界零场无限自由态的实际切线，立方 $D$ 内使用域内创新驱动。$\gamma$ 是原驱动律，$\mathfrak M$ 为初始常源的标记，$M_t,\mathcal X^\sharp$ 是[共用版本](jacobian.md)中的后验均值与极限。$B$ 作驱动，$\mathcal F_t$ 是其原始过滤。以下给出同时依赖 $B,x$ 的检验，不把联合奇异性混同为仅在 $B$ 上奇异。

## 结论

取 $h_j=2^{-j}$，$A_j=A_{h_j}$，$B_j=B_{h_j}$，$c_j=c_{h_j}$，按[残差稿](residual.md)取 $F(v)=\sin(\tau v)$，$c_j-B_j\ge d_*>0$。对任意给定 $E\Subset D$，$j_0$ 足够大。定义
$$
     L_j(U,x)=\int\phi_{h_j}(y-x)
                      F'\big(U_{h_j}(y)/A_j\big)\,dy,\qquad
        U_h=\phi_h*U .
$$
则有
$$
  \boxed{\quad
       \int\mathbf1_{\{x\in E\}}
           \left|\frac1n\sum_{j=j_0}^n
                \big(L_j(\mathcal X^\sharp,x)-c_j\big)\right|^2
                       d\mathfrak M\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
相比之下，$\gamma$ 下固定位置的读数围绕 $B_j$ 集中。更准确地，对任意足够大的固定整数 $J$，$T_n=2^{Jn}$，令
$$
     \mathcal A_n=\left\{(B,x): x\in E,\quad
         \frac1n\sum_{j=j_0}^n (L_j(M_{T_n},x)-B_j)>d_*/2\right\}.
$$
它属于 $\mathcal F_{T_n}\otimes\mathcal B(D)$，有某个 $\delta>0$ 使
$$
 \boxed{\quad
          (\gamma\otimes dx)(\mathcal A_n)\le C_E T_n^{-\delta},
          \qquad
          \mathfrak M(\{x\in E\}\setminus\mathcal A_n)\to0 .
        \quad}                                                      \tag{2}
$$
$\delta$ 可对内紧穷尽统一，起始 $j_0$ 和常数容许变化。检验依赖切线的确定单位和 $B_j$。没有估计第二个极限的速率。

## 两层乘积

写 $Z_j(U,x)=L_j(U,x)-c_j$，记 $W_j(U)=A_j F(U_{h_j}/A_j)-c_j U$ 为[残差](residual.md)。取 $f\ge0$ 光滑紧内、在 $E$ 上等于一，$\operatorname{supp} f$ 和所需的稍大缓冲均在 $D$ 中。扩大 $j_0$ 仅损失有限多项。下面证明对于任一固定 $\vartheta>0$，若 $j_0\le i<j,\ j-i\ge\vartheta j$，则
$$
 \left|\int f(x) Z_i(\mathcal X^\sharp,x)
                     Z_j(\mathcal X^\sharp,x)\,d\mathfrak M\right|
             \le C_{f,\vartheta}\,(h_j/h_i)^{\eta/2}.               \tag{3}
$$
这里 $\eta$ 可取[残差估计](residual.md)的小于一的指数。

置 $w=h_i,\ h=h_j$。构造实磁场泛函
$$
             \Phi(U)=W_j(U)(f Z_i(U,\cdot)).
$$
测试依赖 $U$，但在每个 $U$ 上均为光滑紧内函数。按[初始倾斜积分 (7)](entrance.md)，
$$
              E X(\mathbf1_D)\Phi(X)
                     =\int\partial_x\Phi(\mathcal X^\sharp)
                                                   \,d\mathfrak M . \tag{4}
$$
此处 $X$ 在左侧取真实原场。先证左侧小。将 $Z_i$ 的卷积移给 $fW_j$，常数项也可按 $\phi_w$ 积分一处理。得
$$
       \Phi(U)=\int [F'(U_w(a)/A_i)-c_i]\,
                              ((f W_j(U))*\phi_w)(a)\,da .
$$
对每个 $a$，被积项只读 $Q_{2w}(a)$ 中原场。按[局部估计 (1)、(3)](residual.md)，其在原场下二阶范数至多 $C_f A_i(h/w)^\eta$，配 $X(\mathbf1_D)$ 的期望再付 $C A_i^{-1}$。积分给 (4) 左侧绝对值至多 $C_f (h/w)^\eta$。必须保留此处的局部读数增益，否则在 $i$ 大时会损失 $A_i$。

计算右侧。定义 $\partial_x$ 为加一点质量的一阶导数，先用于磁柱，以下核形式由逼近得到。对 $W_j$ 求导的部分为
$$
     \int f(y) Z_i(U,y)\, F'(U_h(y)/A_j)\phi_h(y-x)\,dy
                          - c_j f(x) Z_i(U,x).
$$
因 $\|\nabla Z_i(U,\cdot)\|_\infty\le C/w$，它与 $f(x) Z_i(U,x)Z_j(U,x)$ 的差至多 $C_f h/w$。对 $Z_i$ 求导留下
$$
       \frac1{A_i}\int \phi_w(a-x) F''(U_w(a)/A_i)
                                  ((fW_j(U))*\phi_w)(a)\,da .
$$
在 $U=\mathcal X^\sharp$ 下，该项绝对值对 $\mathfrak M$ 的积分由[全标记残差 (1)](uniform.md)上盖于 $C_{f,\vartheta}(h/w)^{\eta/2}$。代回 (4) 即得 (3)。

说明 (4) 的适用。可用后一种 $\Phi$ 积分表示，对 $a$ 积分和非线性残差内的空间积分取固定宽度下的 Riemann 和。线性项 $U(f\phi_w(a-\cdot))$ 保留为一枚光滑磁窗。每个有限和乘其所读有限坐标的光滑截断，先用磁柱公式，再把截断送大。由于 $F,F',F''$ 有界，泛函及一点导数只需付固定 $i,j$ 下 $C_{i,j,f}(1+\|\zeta U\|_{H^{-2}})$，$\zeta$ 在所需紧集等于一。截断导数用相同增长型上盖，允许常数先依赖有限和。原场用 Wick，[直线粗矩 (8)、(3)](uniform.md)给标记侧可积性。取 Riemann 和极限时各核关于位置的光滑性及同一有界增长型上盖足够。由此验证 (4)，没有使用在 $x$ 处逐点定义的原始磁场值。

对 (1) 展平方后先用 $f$ 上盖指标。满足 (3) 的项和除以 $n^2$ 趋零，其余至多 $C(\vartheta+1/n)$，因 $Z_j$ 一致有界。送 $\vartheta\downarrow0$ 即得 (1)。

## 普通位置的代价

在原高斯律下 $\mathcal X^\sharp$ 服从真原场律。原 t13s [环带读数的尾 (7)](../../20261211-tangent-uniqueness/transport/exceptional.md#固定位置的指数尾)对
$$
           L_j(\mathcal X^\sharp,x)-B_j
$$
同样成立。该段只需 $F'$ 有界、Lipschitz 且用真实单位。具体在每个卷积盒中去掉围绕 $x$ 的相对小内核，用原稿的 $U_{j,k}$ 控制累计去核费用。随后按固定模数分离环带，给定中心后每项均有界，联合律对独立乘积的密度至多 $(1+\epsilon)^m$，其中 $m$ 为环带数而 $\epsilon$ 可预先取小。故任一固定正偏差有 $Ce^{-cn}$ 的概率上盖，$c$ 与 $x$ 无关。这里只改变了原稿的非线性函数。

用[全标记误差 (2)](uniform.md)和 $A_j\ge c>0$，在 (1) 中把 $\mathcal X^\sharp$ 换为 $M_{T_n}$，平均的差在 $\mathfrak M$ 下一次范数趋零。由 $c_j-B_j\ge d_*$ 得 (2) 的第二项。对原高斯律下的同一替换直接用[单窗误差 (5)](uniform.md#有限时间的网格)，按位置先取一次期望，至多 $C T_n^{-1/2}2^{3n/2}$。取 $J$ 充分大，结合环带尾，给 (2) 第一项。

**限制。** (2) 选择的是一对驱动和位置。对每一份驱动投影到全部备选位置并不会自动保留这个幂代价，因而没有得到路径边际奇异。

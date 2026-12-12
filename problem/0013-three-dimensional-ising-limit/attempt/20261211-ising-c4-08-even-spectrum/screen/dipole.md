# 真实菱形实空间的磁偶极首项

本端 ising-c2-08，Lacia。采用[递推分解 (1)](compact.md)、t16x [有界算子的欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)、t16v [镜奇秩一 (1)–(2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)、[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[片迹逼近](../../20261211-tangent-uniqueness/fk/subplane.md)和 t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)及各自候选上游。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。[弱极限的应用](record.md)另列。此处只取实际磁切线的磁场网。

## 投影估计

用[递推稿](compact.md)的 $Q_r,D_r,V_r,D,E_R$，$E_R=e^{-RD}$。规范
$$
    g(r)=\sqrt{K_X(r)},\qquad
    K_X(r)=\langle X(0)X(r e_1)\rangle,\qquad K_X(1)=1 .
$$
对 $r\le R$ 有 $g(r)/g(R)\le C(R/r)^\beta$，$\beta<3/4$。令 $\vartheta$ 为第一空间坐标 $x$ 的反射，$\iota$ 为整体磁翻号。$\Xi_x$ 表示 $\partial_x\phi(0)\Omega$，按插入点坐标求导，只在正虚时或有界能带上使用。

取每枚实际切线、任意 $r>0$ 和
$$
             z\in V_r,\qquad \vartheta z=-z,\qquad\iota z=-z .
$$
存在与 $R$ 无关的实线性系数 $c_X(z)$，以及全体切线共用的 $\gamma>0,C<\infty$，使
$$
 \boxed{\begin{aligned}
    |c_X(z)|&\le C\,\frac r{g(r)}\|z\|,\\
    \|E_R z-c_X(z)E_R\Xi_x\|
           &\le C\left(\frac rR\right)^{1+\gamma}
                                \frac{g(R)}{g(r)}\|z\| \qquad(R\ge r).
 \end{aligned}}                                                      \tag{1}
$$
$\gamma$ 可取镜奇秩一磁行的余幂或任意更小正数。特别地，
$$
 \boxed{\quad
     \|E_R z\|+\|\mathbf1_{\{D\le 1/R\}}z\|
               \le C\frac rR\frac{g(R)}{g(r)}\|z\| .
       \quad}                                                        \tag{2}
$$
(1) 的误差式也适用于 $\mathbf1_{\{D\le1/R\}}$，只改常数。一个空间镜的奇性和整体翻号的奇性在 (1) 中**同时要求**，没有从镜奇推出翻号奇。未对仅属于全部外楔实空间之交的向量断言 (1)。

## 先在欧氏小球中消去原格标记

取实光滑非负径向单位积分窗 $\eta$，支在三维欧氏单位球内，$\eta_l(t,\mathbf x)=l^{-3}\eta(t/l,\mathbf x/l)$。用欧氏磁场定义
$$
              P_l=-X(\partial_x\eta_l),\qquad 0<l\le r .
$$
由二点上盖有 $\|P_l\|_2\le C g(l)/l$，它是翻号奇、镜奇。以下在 $R\ge C_0 r$、任意高度 $R$ 的平面测试 $G$ 上比较 $\mathbb E[F G]$ 和 $\mathbb E[P_l G]$。$F$ 是欧氏半径 $r$ 内实或复的两个奇性均满足的有界读数。

先约定原格的换算。取通向 $X$ 的实现列，格距 $a\downarrow0$，按轴距一的二点标定磁场。对固定几何的切线，原格 $g_{\lfloor s/a\rfloor}$ 除以 $g_{\lfloor1/a\rfloor}$ 给 $g(s)$，用固定尺度比较到共同常数已足。镜奇秩一 (2) 中的首项写成 $L_a(F_a) \mathbb E[D_1 Z\, G_a]$，$D_1 Z=\sigma_{e_1}-\sigma_{-e_1}$ 是**原格未归一**差分。令
$$
          c_a(F_a)=a\,g_{\lfloor1/a\rfloor}\, L_a(F_a).
$$
以有界连续柱测试及其格逼近开始，先投影两种符号，格的盒半径与欧氏半径只差固定倍。格上有
$$
 \begin{aligned}
   |c_a(F_a)|&\le C\,r\,\mathbb E|F_a|/g(r),\\
   \left|\mathbb E[F_a G_a]-L_a(F_a)\mathbb E[D_1 Z\,G_a]\right|
     &\le C(r/R)^{1+\gamma}\frac{g(R)}{g(r)}
                                     \mathbb E|F_a|\mathbb E|G_a| .
 \end{aligned}                                                       \tag{3}
$$
对 $P_{l,a}$ 用半径 $l$，第一式上盖为常数，第二式上盖为 $C(l/R)^\gamma g(R)\mathbb E|G_a|/R$，在每个固定 $l$ 的列尾成立。以上允许把测试放在任意有固定余量的外域。可以直接对有界格盒内的线性磁窗使用原格公式，再以二点给一致可积性。平面柱测试采用片迹强逼近，所需 $\mathbb E|G_a|$ 可用二次范数上盖。

需要的是 $|c_a(P_{l,a})|\ge c>0$ 在每个固定 $l$ 的充分晚列尾成立，常数与 $l$ 无关。为此取一个辅助外测试 $H$，为以 $R_0 e_1$ 为心、半径 $\epsilon_0 R_0$ 的非负光滑单位积分磁平均，$R_0=C_1 l$，$\epsilon_0$ 小而固定。由
$$
       K_X(s)=\frac{2\pi}{s}\int e^{-s m}\,d\rho_X(m),
                  \qquad -K'_X(s)\ge K_X(s)/s ,
$$
两窗配对在切线上至少为 $c g(R_0)^2/R_0$，固定倍比较使常数独立于 $C_1$ 足够大时的取法。确实对内点的 $x$ 微分给 $-K'_X$ 乘一个一致正的方向余弦。$\mathbb E|H|\le Cg(R_0)$。取 $C_1$ 充分大，(3) 的余项吸收不到该配对的一半。而 $D_1Z$ 与 $H_a$ 的配对可由同一原格上盖 (2) 的第一行直接估计，$D_1 Z$ 的半宽为一，得
$$
        |\mathbb E[D_1 Z\,H_a]|
             \le C a\,g_{\lfloor1/a\rfloor} g(R_0)^2/R_0 .
$$
故有上述所需下盖。这里未要求格点一阶差商事先收敛为连续导数。

用 (3) 相减，令 $d_{a,l}=c_a(F_a)/c_a(P_{l,a})$，得到
$$
 \begin{aligned}
     |d_{a,l}|&\le C r\mathbb E|F_a|/g(r),\\
   |\mathbb E[(F_a-d_{a,l}P_{l,a}) G_a]|
       &\le C(r/R)^{1+\gamma}\frac{g(R)}{g(r)}
                            \mathbb E|F_a|\,\mathbb E|G_a| .
 \end{aligned}                                                       \tag{4}
$$
第二式用 $l\le r$。固定 $l$ 抽系数子列，切线配对收敛。因系数不依赖测试 $G$ 或半径 $R$，相同极限式可逐个代入全部远端有界柱，再以二次稠密性延到任一平面 $G$，末因子用 $\|G\|_2$。对一般有界 $F$ 用球内柱在 $L^2$ 逼近、同样抽取有界系数子列即可。若需可先将小球扩大固定倍。允许复值 $F$。

最后送 $l\downarrow0$，再抽一份系数子列。$P_l$ 与高度 $R$ 平面配对的向量在 $L^2$ 中趋于 $E_R\Xi_x$，因 $\phi$ 的单磁平移谱由 $e^{-(R-l)D}$ 阻尼，插入点一阶导数仅付 $D$。该极限在每个 $R>0$ 不再依赖子列。这里以及以下内积取第二槽线性，向量在第一槽时标量按共轭换算。$\Xi_x$ 在面实结构下为实。

## 有界局域算子

在半径 $r$ 的零时圆盘中，取 $J=J^*$ 且有上述两种奇性。用 t16x 的[欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)，将 $J\Omega$ 与 $E_R G$ 的配对写成半径 $C r$ 欧氏球内一枚 $F$ 与高度 $R$ 的 $G$ 的配对，$\|F\|_\infty\le C\|J\|$。按两个对称投影 $F$，配对不变。由 (4) 得
$$
 \begin{aligned}
  |c(J)|&\le C\|J\|\,r/g(r),\\
  \|E_R J\Omega-c(J)E_R\Xi_x\|
           &\le C\|J\| (r/R)^{1+\gamma} g(R)/g(r)
                                     \qquad (R\ge C_0 r).
 \end{aligned}                                                       \tag{5}
$$
若替身取复值，$c(J)$ 暂为复数。可先将 $J$ 按时间反演分解，以下给出其虚部为何消失。单磁谱给
$$
          \|E_R\Xi_x\|^2=-K_X'(2R)/(2R)
                                    \asymp g(R)^2/R^2 ,             \tag{6}
$$
上盖用 $m e^{-2Rm}\le C R^{-1}e^{-Rm}$，下盖由前述导数下界。这给 (5) 系数的唯一性，只须两份估计相减后令 $R\to\infty$。

取横向距原点 $\asymp R$ 的真面实磁平均 $G_R$，中心 $R e_1$，半径 $\epsilon_0 R$，单位积分。它属于 $\mathcal H$，$\|G_R\|\le C g(R)$。为用类空性处理虚部，需将正虚时估计转回实时间。

取实偶 $C_c^\infty(-1/4,1/4)$ 概率密度 $\omega$，令 $U_R=\int\omega(t)e^{itRD}dt$。则 $U_R G_R$ 属于与小圆盘类空的自伴真空实空间，故 $\langle J\Omega,U_R G_R\rangle$ 仍为实。按 (5) 得
$$
    |\langle J\Omega-c(J)\Xi_x, U_R G_R\rangle|
         \le C\|J\| (r/R)^{1+\gamma}
                                  \frac{g(R)}{g(r)}\|G_R\| .        \tag{7}
$$
确实按 $RD\le1$ 和二幂带 $RD\asymp 2^j$ 分开。对 $2^j\le R/(2C_0r)$，用 (5) 在 $R/2^{j+1}$（调整固定倍使覆盖）取回能带，按滑动幂只多 $C 2^{j(1+\gamma+\beta)}$，被 $\widehat\omega$ 的迅降吸收。其余用 $\|J\|$ 和 (6) 逐带求和，同样有任意高次 $(r/R)$ 的余量。

$U_R$ 在面实结构下保实。并且 $\langle\Xi_x,U_R G_R\rangle$ 至少为 $c g(R)^2/R$。例如将 $\omega$ 支撑先缩到充分小的固定邻域。每一实时间位移与原点严格类空，单磁二点在该区等于 $K_X$ 取类空距离，空间微分乘正方向因子，故结论如 (3) 的外测试。由 (7) 的虚部，$\Im c(J)=0$。由 (6) 及普通范数界，(5) 也延至 $r\le R\le C_0r$，以更大常数使用。

## 递推

取整数 $n>1+\gamma+\beta$，再取 $\epsilon>0$ 使 $\epsilon 3^{1+\gamma+\beta}<1/2$。从 $z_0=z,\ r_j=3^j r$ 开始，连续作[递推分解 (1)](compact.md)至 $r_N\le R<3r_N$。每步得到 $J_j\Omega,z_{j+1},h_j$，$\|z_j\|\le\epsilon^j\|z\|$，$\|J_j\|\le C_{n,\epsilon}\epsilon^j\|z\|$。可将这列选取延至全部 $j$，定义
$$
                          c_X(z)=\sum_{j\ge0} c(J_j).
$$
由 $g(r)/g(r_j)\le C3^{j\beta}$，绝对收敛且有 (1) 的系数上盖。对 $j<N$，(5) 的误差之和由
$$
      C\|z\| (r/R)^{1+\gamma}\frac{g(R)}{g(r)}
                   \sum_{j<N}(\epsilon 3^{1+\gamma+\beta})^j
$$
上盖。$h_j$ 项的 $E_R$ 范数至多 $C_n \epsilon^j(r_j/R)^n\|z\|$，把 $n$ 换成 $1+\gamma+\beta$ 再求和，仍是同一量级。余下的 $E_R z_N$ 由 $\epsilon^N\|z\|$ 控制。从系数尾 $j\ge N$ 多出的贡献由 (6) 及 $g(R)/g(r_j)\le C(r_j/R)^\beta$ 控制在 $C\epsilon^N\|z\|$，都被 (1) 的右侧吸收。证 (1)。系数与分解、内半径的取法无关，且实线性，由 (6) 在 $R\to\infty$ 的唯一性可见。谱投影版由在 $D\le1/R$ 上乘回 $e^{RD}$ 得到，(2) 随之成立。

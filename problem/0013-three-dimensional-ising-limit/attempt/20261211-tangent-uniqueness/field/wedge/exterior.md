# 整个外部代数中的一个固定测试足以检测强紧性

本页采用 07 [两面核 (1)–(4)](../../../20261211-ising-c4-07-radial-comparison/massless/kernel.md)、[传递 (3)–(5)](../../../20261211-ising-c4-07-radial-comparison/massless/transfer.md)、t16x [增广菱形网 (5)](../../../20261211-ising-kac-fold/modular/wedge.md)及[分离相对表](../../fk/mixing.md)的候选输入。先在固定实际切线上证明。$A$ 为正能量，$\Omega=1$，内积第二槽线性。不要求被测波属于标准实空间，也不要求它在零面坐标中为实。

## 量词

取 $R>0$。写 $\mathcal N_R$ 为所有闭包紧含于 $|x|>|t|+R$ 的有界菱形的增广代数所生成的 **von Neumann 代数**。固定一枚中心化有界实局部零面柱 $F$，$\|F\Omega\|=1$。令 $F_n$ 为其在零面上的任一列平移，平移向量模趋无穷。给定 $\sup\|z_n\|<\infty$ 及
$$
             \lim_{H\to\infty}\limsup_n
                     \|\mathbf1_{A>H}z_n\|=0 .
$$
若对每个固定 $G\in\mathcal N_R$ 有
$$
       \boxed{\quad
       \langle z_n,G F_n\Omega\rangle-
            \langle F_n^*G^*\Omega,z_n\rangle\longrightarrow0 ,
       \quad}                                                       \tag{1}
$$
则 $z_n$ 强预紧。反过来，强预紧足以给出 (1)。测试不要求对 $G$ 一致，甚至 $F_n$ 可在给定被测波以前先选定。关键是允许 $G$ 取**无界区域中的有界算子**。若每个 $G$ 必须支在各自某个固定有界菱形内，[远移反例](translate.md)使结论失效。

这里用 $F_n$ 的统一算子范数支付第二项，未要求整个外部算子与 $F_n$ 对易。若只知所有这样的固定 $G$ 在固定有限范围内涂抹的估计，须另查涂抹是否允许恢复 (1)。不能仅据局部元对 $\mathcal N_R$ 单位球强星稠密直接传递，因为第一项作用于随列移动的 $F_n\Omega$。

## 外侧矩阵

沿用 07 的 $u,m,v$，分别为零面内方片、缓冲方环和其余外部记录。两枚方片同心，内片已严格包住半径 $R$ 的闭圆盘。令
$$
      dB=d\pi(m)\,d\nu_m(u)\,d\rho_m(v),\qquad
      \theta=\sqrt{d\pi(u,m,v)/dB}.
$$
$\nu_m,\rho_m$ 为各自给定 $m$ 后的条件律，$\theta$ 及倒数有固定上盖。乘 $\theta$ 后真空为 $\theta$。在这个表示中，$\mathcal N_R$ 含有
$$
         1\otimes G_m,\qquad G_m\in B(L^2(\rho_m))
                              \text{ 可测且本质一致有界}.           \tag{2}
$$
这是引文增广菱形网 (5) 反向证明中的同一论证。确实，$\mathcal N_R'$ 中的算子先与 $(m,v)$ 的所有乘法对易，故作用为 $B_{m,v}$，只在 $u$ 纤维上操作。$v$ 中每枚小正方形连同有余量的参考片，可包在严格位于外区的小菱形内。与其重抽对易，便使 $B_{m,v}$ 的矩阵元忽略该方片内部。乘 $\theta$ 后，外侧重抽只在 $v$ 上作到严格正向量的秩一投影，见[乘积表示 (3)](../../../20261211-ising-kac-fold/modular/split.md#扩大两个代数)。固定大框中取小方格，逐格略缩再同时删除。按[片迹稿 (3)](../../fk/subplane.md)先去网格缝，再去外方片边界窄带，最后增大框。直角边界的宽 $\delta$ 邻域也只需 $O(\delta^{-1})$ 枚直径 $O(\delta)$ 的格。故各矩阵元只读 $m$。于是 $\mathcal N_R'$ 在所述表示中只按 $m$ 作用于 $u$，双交换子给 (2)。此处不需要宣称任意开集的 Haag 对偶。

## 两类在纤维上趋弱的列

对 $b_n$ 弱趋零且范数有界，记 $w_n=\theta e^{-tA} b_n$，$t>0$ 固定。按 07 传递 (3)–(5)，$w_n$ 可以在 $L^2(B)$ 中用有限和任意精度逼近，典型项为
$$
       (T a)(m,u)\,p_n(m,v),\qquad
       (Ta)(m,u)=\int\theta(u,m,v)a(m,v)d\rho_m(v) .                \tag{3}
$$
这里 $a$ 为固定有界局部柱，$\sup_m^{\rm ess}\|p_n(m,\cdot)\|_{\rho_m}\le C$。对任意固定 $\beta\in L^2(d\pi(m)d\rho_m)$，
$$
        \left\|\int\overline{\beta(m,v)}p_n(m,v)d\rho_m(v)
                                                \right\|_{L^2(m)}\to0 .
                                                                    \tag{4}
$$
确实在原稿 (5) 先取 $\beta$ 为有界局部柱，所得积分是
$E[\bar\beta\,\chi\,b_n(\xi_t) h(\xi_t)\mid m]$。先条件到共同的有界零面支撑，按两面核 (4) 得二次趋零，再条件到 $m$。纤维上盖允许二次逼近任意 $\beta$。若有额外固定 $u$ 参数，则 (4) 也可在 $L^2(m,u)$ 中对任意 $\beta\in L^2(B)$ 使用，先分离有限张量再作逼近。

远乘法 $F_n$ 及 $F_n^2-1$ 同样满足 (4)。对 $\beta$ 为有界局部柱，只需用任一单位二次 $m$ 测试和 $\beta$ 的乘积，按相对表与平移到远处的中心化乘子分开，费用随距离趋零。随后同样作二次逼近。特别地，$d_n(m,v)=\bar a(m,v) F_n(v)$ 满足 (4) 及一致纤维上盖。还有
$$
      \int\overline{d_n} F_n\theta\,d\rho_m
                           \to Ta\qquad\text{于 } L^2(m,u).         \tag{5}
$$

## 将一列外侧矩阵元拼成一个算子

固定 (3) 的一项及任意 $\eta>0$。取子列 $n_j$，分别在各 $m$ 的 $v$ 纤维中，对 $d_{n_j}$ 和 $p_{n_j}$ 各自减去它们到此前本列诸项张成空间的投影，记为 $d'_j,p'_j$。两组分别正交，范数保留原共同上盖，不将余量归一。可以做到
$$
 \begin{aligned}
  \|d'_j-d_{n_j}\|_2+\|p'_j-p_{n_j}\|_2
       +\left\|\int \overline{p_{n_j}}\,\theta\,d\rho_m\right\|_2
       &\le\eta 2^{-j},\\
 \left\|\int\overline{d'_i} F_{n_j}\theta\,d\rho_m\right\|_2+
 \left\|\int\overline{d_{n_j}} F_{n_i}\theta\,d\rho_m\right\|_2
       &\le 2^{-j}\qquad(i<j).
 \end{aligned}                                                       \tag{6}
$$
第一行前两项按 (4) 用已选的有限组逐纤维单位向量，零余量处取零。其余均为 (4) 的有限组要求。选择过程可测，因为每步只用有限个纤维积分与归一。

令
$$
                 G_m h=\sum_{j\ge1} p'_j\langle d'_j,h\rangle_{\rho_m}.
$$
由两组正交性，范数上盖为两份原纤维上盖之积。因此得到 (2) 的一个**固定**算子 $G$。由 (6) 第一行与正交性，$\|G^*\Omega\|\le C\eta$。另一方面，
$$
         \big\|\theta\,G F_{n_j}\Omega-(Ta)\,p_{n_j}\big\|_{L^2(B)}
                      \longrightarrow0 .                           \tag{7}
$$
左侧首项中的 $G$ 按原空间理解。共轭到 $dB$ 后它作用于 $F_{n_j}\theta$。对角项用 (5) 及 (6)，$T a$ 一致有界。第 $j$ 项之前的系数平方和按 (6) 至多为 $j4^{-j}$，之后至多为 $C(1+\eta)^2\sum_{l>j}4^{-l}$，这里以 $d'_l$ 换 $d_{n_l}$ 时用 $F_{n_j},\theta$ 的一致上盖。正交和一致纤维界即得 (7)。

## 结论

若 $\langle\theta z_n,(Ta)p_n\rangle$ 沿某子列绝对值有正下盖，就在这条子列上构造 (7)。由 (1) 右侧第二项的绝对值至多 $\|F\|_\infty\|G^*\Omega\|\sup_n\|z_n\|$，取 $\eta$ 充分小便矛盾。因此 (3) 的每一项与 $\theta z_n$ 配对均趋零，得
$$
               \langle z_n,e^{-tA}b_n\rangle\to0
                                \quad\text{对每一有界弱零 }b_n .
$$
先取 $z_n\rightharpoonup z$ 的子列，以 $b_n=z_n-z$ 使用，再用高能紧尾令 $t\downarrow0$，即得强收敛。反向，$F_n\Omega$ 弱零，且对固定 $G$，$F_n^*G^*\Omega$ 也弱零，后者用有界局部柱逼近固定二次向量的两个因子。这证明 (1) 的必要性。

## 切线随列变化时的另一种前提

若 $X_n\to X$，在 07 的真实面强收敛约定下，允许在 (1) 取**任意有共同范数上盖、在强收敛向量上强星趋零的外区列** $G_n$，则同样推出跨切线的强预紧。只需逐 $n$ 在对应纤维取
$$
                 G_{n,m}h=p_n\langle d_n,h\rangle_{\rho_{n,m}} .
$$
完全不需要正交化。由 (4) 和固定有界柱的二次稠密性，$G_n,G_n^*$ 在强收敛向量上均强趋零。这里 (4) 的带 $u$ 版本先用于固定有限张量，$\theta_n$ 由两面核强收敛处理。不同 $n$ 的 $F_n$ 仍可用同一有界实连续柱平移后减均值并按方差归一，所用平移趋无穷，取极限切线方差非零的一枚。式 (5) 及 (7) 仍成立，第二项直接由 $\|G_n^*\Omega_n\|\to0$ 消去。最后沿用 07 [传递 (7)–(8)](../../../20261211-ising-c4-07-radial-comparison/massless/transfer.md#紧性)。

这一跨切线版本是另一项充分条件。它没有将只在固定有界菱形上可作的强星提升扩大到整个外区。

# 用两只互离盒控制二体变形，允许任意局部补偿

## 1　两个不同的费用

用[真空精度 (4)](directtail.md)、[任意实场固定缓冲赔率](fielddisk.md)第 2 节及[盒内重采样](cellcost.md)的候选前提。只在临界无限原格自由态 $\mu$ 工作。令
$$
 G(z)=E_\mu\sigma_0\sigma_z,\quad g_r=\sqrt{G(re_1)},\quad
 V(r)=r^3 g_r^2,\quad Q=G^{-1},
$$
非整数距离取整，$G$ 作算子指卷积，逆取 Fourier 意义。对 $S\ge r\ge1$，
$c(S/r)^\alpha\le g_r/g_S\le C(S/r)^\beta$，$1/2<\alpha\le\beta<3/4$。格点和不除体积，以下为纸面候选。

给实对称有限支撑矩阵 $K$ 和二体读数 $F=\sum_{a,b}K(a,b)\sigma_a\sigma_b$。设 $s$ 为充分大二幂。取一批有序盒对 $U_i,W_i$，两盒边长 $\asymp s$，彼此距离至少 $c s$。不同对组成的并若未互离至少两格，允许用有界个颜色使同色满足。给每盒支在内部、距盒外至少 $c s$ 的实截断 $\chi_U$，模至多一，一步差至多 $C/s$。设
$$
 \phi_{U,p}(a)=\chi_U(a)e^{ip\cdot a/s},\qquad
 b_i=g_s^2\sup_{p,q\in\mathbb R^3}
      \frac{|\phi_{U_i,p}^\top K\phi_{W_i,q}|}{(1+|p|)(1+|q|)} .
$$
若 $K'$ 为另一有限支撑实对称矩阵，其在每个 $U_i\times W_i$ 上为零，$Z$ 为任意有限和的自旋读数，每项都不同时读到某对的两盒，则
$$
 \boxed{\qquad
   \max_i b_i\le C\|G^{1/2}(K+K')G^{1/2}\|,\qquad
   \sum_i b_i^2\le C\,\operatorname{Var}_\mu(F+Z).
            \qquad}                                                \tag{1}
$$
算子范数等价于按 $\langle f,Q f\rangle$ 计的相对二次型范数。$Z$ 不必是二体项，也无幅度限制。第二式的右边是沿指数倾斜 $F+Z$ 的 Fisher 信息，或真实压力的二阶导数。这里说的是未倾斜处。

## 2　单盒的完整格距对偶界

对开格盒 $U$ 写 $D_U=E_\mu\operatorname{Cov}(\sigma_U\mid U^c)$。对实格源 $f$ 有
$$
       |\phi_{U,p}^\top f|\le C g_s^{-1}(1+|p|)(f^\top D_U f)^{1/2} .
                                                                    \tag{2}
$$
这是[盒内重采样 (5)–(7)](cellcost.md)的原格版本。下面补足最小格距，不用先取连续极限。只需考虑支撑在 $U$ 的 $f$。

取同一平移的二幂嵌套网格，盒 $I$ 是打开边界的整数立方，边长 $l=2,4,\ldots,l_0$，其中 $l_0\asymp s$ 足够小，使 $\chi_U$ 支撑距 $U^c$ 大于 $20 l_0$。中心为 $x_I$。设 $Y_I$ 为 $I$ 中心小立方的自旋平均除 $g_l$ 再减去给定 $I^c$ 的预测，中心小立方半宽 $l/8$，$l=2$ 时只取单站。二点行和给 $\|Y_I\|_2\le C$。互不相交的同层或异层内盒残差正交，因为图上两内区隔有壁，给定其余站后独立。若 $I$ 在较大盒 $J$ 内，$J$ 边长 $k$，则
$$
           |E Y_I Y_J|\le C(l/k)^3 g_l/g_k .
$$
大盒预测及原大窗在 $I$ 外的部分均被消掉，大窗落在 $I$ 内的二次范数给此界。由每个小盒只有一个父级祖先，大盒有 $(k/l)^3$ 个后代，两层 Gram 块范数至多 $C(l/k)^{3/2-\beta}$，故所有层整体 Gram 一致有界。只留 $I\subset U$，每个 $Y_I$ 正交于 $U^c$ 资料，因此
$$
       \sum_{I\subset U}|E[(f\cdot\sigma)Y_I]|^2
                                      \le C f^\top D_U f .
$$

读数 $a\mapsto E[\sigma_aY_I]$ 非负且支在 $I$，由条件 FKG。其总质量 $\asymp l^3g_l$。上界来自二点行和及给定外界的均值之间协方差非负。下界只需将 $a$ 也限制在中心小立方，按固定缓冲赔率，给定外部后中心小立方的方差至少是真空方差的固定倍，由对常数最小二次误差。真空平均自旋的方差 $\asymp g_l^2$，$l=2$ 也有有限能下盖。按总质量归一并按中心平移、反射，得到支在半径 $l$ 内的概率核 $\mu_l$，使配对等于总质量乘 $(\mu_l*f)(x_I)$。$\mu_2=\delta_0$。将共同原点平移在一个最大网胞内均匀平均，得到
$$
       \sum_l V(l)\!\!\!\sum_{\operatorname{dist}_\infty(x,U^c)>2l}
                        |(\mu_l*f)(x)|^2\le C f^\top D_U f .         \tag{3}
$$

由格上精度谱比较，$\widehat Q(k)\asymp1/V(\ell_k)$，其中 $\ell_k=\max(1,1/|k|)$，$k$ 取主 Brillouin 区。对任意支在上述内区的 $w$，用
$$
 f=\mu_{l_0}*\mu_{l_0}*f+
      \sum_{2l\le l_0}(\mu_l-\mu_{2l})*(\mu_l+\mu_{2l})*f
$$
与 $w$ 配对。首项移一份核给 $w$，各差分项将第一因子移给 $w$，支撑仍满足 (3)。由概率性，
$$
      \sum_{2l\le l_0} V(l)^{-1}
                 |\widehat\mu_l(k)-\widehat\mu_{2l}(k)|^2
         \le C\sum_l V(l)^{-1}\min(1,l^2|k|^2)
         \le C\widehat Q(k) .
$$
末步用 $V$ 的两个严格滑动端点 $0<3-2\beta\le3-2\alpha<2$。Cauchy 与 (3) 得
$$
       |\langle w,f\rangle|^2\le C f^\top D_U f
          \big(\langle w,Qw\rangle+ V(s)^{-1}\|w\|_2^2\big) .        \tag{4}
$$
对 $w=\phi_{U,p}$，由
$\widehat Q(k)\lesssim V(s)^{-1}(1+s^2 |k|^2)$、截断的一阶差分上盖和格 Plancherel，括号至多 $C(1+|p|)^2/g_s^2$。即得 (2)，复化用实虚部。特别对 $Q$ 的同一上盖直接给 (1) 第一式，因为 $K'$ 在两盒间没有贡献。

## 3　利用真自旋的两重条件中心化

固定同色，给定这些盒全部以外的站。各盒条件独立。将 $F+Z$ 在条件乘积律中投影到每对两盒各自去常数后的张量积。不同对的投影正交。对第 $i$ 对，$Z$ 的投影是零，$F$ 的投影恰为
$$
             2(\sigma_{U_i}-m_{U_i})^\top K_{U_i,W_i}
                           (\sigma_{W_i}-m_{W_i}),
$$
$m$ 为各盒条件均值。写 $C_U$ 为给定外部后的随机协方差阵。故总方差至少为
$$
          4\sum_i E\,\operatorname{Tr}
                    (C_{U_i} K_{U_i,W_i} C_{W_i} K_{U_i,W_i}^\top)
                                                                    \tag{5}
$$
（只对同色求和）。每项对固定两壁是非负函数，且两个随机阵只依赖各自的一层壁。按固定缓冲赔率，两壁的真空联合律相对两边际乘积有共同正下盖。故可在 (5) 中将两个随机阵分别换成 $D_{U_i},D_{W_i}$，损失固定倍。由 (2) 以及算子范数不超过二次核范数，换后每项至少为 $c b_i^2$。对固定种数的颜色相加，即得 (1)。这个论证没有要求给定一份壁后的任意有号窗方差都逐壁可比真空。


# 两个外片的整份代数

Lacia，ising-06。固定最近邻、单位耦合、临界、零场、无限自由态的一枚实际磁切线。采用 t16w [四分之一圈 (1)、(3)–(6)][quarter]（Git blob $1a71e484$）、t16x [半壳 (3)–(9)][split]（$e070ef7a$）与[楔的 Tomita 公式][wedge]（$b5f69893$）的候选输入。下文把四分之一圈稿的联合乘法换为一侧有限、另一侧任意的整份联合代数。另在末节说明只取两枚 I 型因子时，秩一测试可直接处理两边的任意纠缠。全页不用伸缩律。

## 结论

用 $t$ 表物理时间，$(x,y)$ 表零时面。取四分之一圈稿的 $R,F,Z_R,\gamma,m$，$0<d\le1$，$\operatorname{supp} F$ 在 $|x|+|t|<d/4$。两外片取
$$
       P\subset\{x>d\},\qquad L=\{x<-d\}.
$$
$P$ 为有界开片。设 $P$ 可用 $N$ 枚中心在 $(x_i,y_i)$、边长 $c_0 x_i$ 的开方片覆盖，$c_0>0$ 固定充分小。用 $\mathcal A=\mathcal M(P)$、$\mathcal B=\mathcal M(L)$ 表零时面代数。允许把 $P$ 稍扩大到一组类似小方片的有限并，仍需在 $x>d$ 内。则乘法给出忠实正规张量积表示，存在 $\mathcal A$ 上的一枚正规态 $\sigma$，满足下述结论。记 $\tau=\sigma\otimes\omega_{\mathcal B}$，$\omega$ 为真空态。对 $D\in\mathcal A\bar\otimes\mathcal B$ 有
$$
 \boxed{\begin{aligned}
  |\langle Z_R,D\Omega\rangle-\langle D^*\Omega,Z_R\rangle|
   &\le C_F R^{-\gamma}d^{-2m}e^{CN}
                         \tau(D^*D)^{1/4}\tau(DD^*)^{1/4}\\
   &\le C_F R^{-\gamma}d^{-2m}e^{CN}\|D\|.
 \end{aligned}}                                                       \tag{1}
$$
$\sigma$ 可用半壳稿 (10) 的内侧迹类态。对片迹乘法，它相对于真实边际的密度在 $[e^{-CN},e^{CN}]$ 内。因此，对 $P,L$ 的任意联合二次读数 $G$，包括不能分成有限个乘积的无界读数，有
$$
        |\langle Z_R,G\rangle-\langle\bar G,Z_R\rangle|
             \le C_F R^{-\gamma}d^{-2m} e^{CN}\|G\|_{L^2(\pi)} .
                                                                      \tag{2}
$$
$C$ 可统一放大，$\pi$ 是真实面律。可换正负两侧。除四分之一圈稿的 $Z_R$ 外，若一枚别的波对任意 $U\in\mathcal A,V\in\mathcal B$ 也有下文 (3) 的表示，可直接沿用证明。真空腿的范数误差可另付该误差乘 $\|D\Omega\|+\|D^*\Omega\|$。

例如 $T\ge d$，$P$ 落在 $d<x<C_0 T,\ |y|<C_0\sqrt{Tx}$ 内时可取 $N\le C(C_0)\sqrt{T/d}$。确实 $x\asymp h$ 的二幂带只需 $O(1+\sqrt{T/h})$ 枚。故当 $T=c(\log R)^2$ 时，固定 $d$ 可先取 $c$ 充分小保留幂次。这里没有把 $P$ 改成整个正半面。

## 四分之一圈的核

把 $P$ 和 $L$ 向 $x=0$ 各平移 $d/2$，在算子上记为 $U',V'$。写 $B$ 为推进生成元，$J$ 为楔的模共轭。令
$$
             \Gamma(U)=e^{-\pi B/2}{U'}^*\Omega,\qquad
             \Lambda(V)=e^{\pi B/2}V'\Omega.
$$
第一映射反线性，第二映射线性，内积第二槽线性。由[四分之一圈 (4)–(6)][quarter]，有同一个有界算子 $T_0$，使
$$
 \begin{aligned}
      \langle Z_R,UV\Omega\rangle-\langle V^*U^*\Omega,Z_R\rangle
                        &=\langle\Gamma(U),T_0\Lambda(V)\rangle,\\
          \|T_0\|&\le C_F R^{-\gamma}d^{-2m},\\
          \|\Lambda(V)\|^2&\le\|V\Omega\|\|V^*\Omega\|.
 \end{aligned}                                                        \tag{3}
$$
具体说，在该稿 (5) 的两个指数之间插入图上有界的两侧差，再对 $t,x$ 积分并乘固定相位即给 $T_0$。若先在两值域上定义，连续延到其闭包，在正交补取零即可。

在平移后的 $P'$ 与镜像 $\check P'$ 之间作两份镜面对称的半壳。下节给几何及计数。由[半壳 (7)–(9)][split]及 $e^{-\pi B}{U_2'}^*\Omega=JU_2'\Omega$，有
$$
 \langle\Gamma(U_1),\Gamma(U_2)\rangle
     =\omega(U_1' J U_2' J)
     =\iint \Phi_\xi(U_1)\overline{\Phi_\zeta(U_2)}
                    K(\xi,\zeta)\,d\nu(\xi)d\nu(\zeta).              \tag{4}
$$
$\xi=(e,s,s')$ 是右边平面缓冲记录 $e$ 及上下两半壳的记录，$\zeta$ 由对面作空间镜射识别。$\nu$ 是一侧的真实边际，$K$ 是两侧对边际乘积的联合密度。$J$ 在零时面是空间镜射乘复共轭，故上、下两份半壳在识别中无需互换。可按同一实正核取
$$
   \Phi_\xi(U)=
     \frac{\langle A_e(\cdot;s'),U'_e A_e(\cdot;s)\rangle}
          {\langle A_e(\cdot;s'),A_e(\cdot;s)\rangle},
      \qquad e^{-CN}\le A_e,K\le e^{CN}.                             \tag{5}
$$

在 $L^2(\nu)$ 上以 $K$ 为核的算子正。确实两组记录恰由 $x=0$ 互相镜射，用欧氏场在该平面的反射正性。面记录由离反射面正距的体柱二次逼近，先取有界连续函数，再用稠密性即可。对任一有限分割，归一化指示向量上的对角和至多
$$
        \sum_{A:\nu(A)>0}\frac{1}{\nu(A)}
                      \int_{A\times A}K\,d\nu\,d\nu
                              \le e^{CN}.
$$
故 $\operatorname{tr}K\le e^{CN}$，这里用一列生成整份记录的递增有限分割。由 (4) 的 Gram 等式，存在反线性的 Hilbert–Schmidt 映射 $S:L^2(\nu)\to\mathcal H$，使
$$
           \Gamma(U)=S\Phi(U),\qquad \|S\|_{\mathrm{HS}}\le e^{CN}.
                                                                      \tag{6}
$$
先把 $K^{1/2}\Phi(U)$ 反线性等距送到 $\Gamma(U)$，再把等距在正交补取零，与 $K^{1/2}$ 合成。特别存在 $\mathcal H$ 值二次核 $s_0(\xi)$，使 $S h=\int\overline{h(\xi)}s_0(\xi)\,d\nu(\xi)$，二次范数为 $\|S\|_{\mathrm{HS}}$。

## 联合读数

先取 $D=\sum_j U_j V_j$ 有限和，写 $D_\xi=\sum_j\Phi_\xi(U_j)V_j$。按 (3)、(6)，所求差为
$$
                   \int\langle s_0(\xi),T_0\Lambda(D_\xi)\rangle
                                                        \,d\nu(\xi).
                                                                      \tag{7}
$$
只需估计 $\|D_\xi\Omega\|,\|D_\xi^*\Omega\|$ 的两个二次均值。用 $H_e=L^2(\nu_e)$ 为半壳稿内侧纤维，$\mu_e$ 为给定 $e$ 的上半壳律。定义正规态
$$
 \sigma(U)=\int
     \frac{\displaystyle\int
            \langle A_e(\cdot;s),U'_e A_e(\cdot;s)\rangle d\mu_e(s)}
          {\displaystyle\int\|A_e(\cdot;s)\|^2d\mu_e(s)}\,d\pi(e).
                                                                      \tag{8}
$$
逐 $e$ 在 $H_e\otimes\mathcal H$ 上作用 $\sum_j U'_{j,e}\otimes V_j$，右向量取 $A_e(\cdot;s)\otimes\Omega$，左端对第一因子取 $A_e(\cdot;s')$ 的偏内积。除以 (5) 分母得到 $D_\xi\Omega$。用 (5) 及 Cauchy 后，只剩右向量上的平方范数，$\nu$ 在 $(e,s)$ 的边际恰为 $d\pi(e)d\mu_e(s)$。伴随式用 $(e,s')$ 的边际相同。因此
$$
       \int\|D_\xi\Omega\|^2d\nu\le e^{CN}\tau(D^*D),
       \qquad
       \int\|D_\xi^*\Omega\|^2d\nu\le e^{CN}\tau(DD^*).               \tag{9}
$$
用 (3)、(6) 和两次 Cauchy 收束 (7)，得 (1)。半壳的乘积表示对 $\mathcal A,\mathcal B$ 忠实正规，按 Kaplansky 稠密以一致有界有限和作强星逼近，(1) 两端均收敛。此处不需对所有 $\xi$ 同时定义 $D_\xi$。

式 (8) 在内侧片迹乘法上的密度双向界由 (5) 和 $\pi(de)\nu_e(du)$ 是内片与缓冲的真实联合律得出。$P,L$ 对边际乘积的联合密度也在 $[e^{-CN},e^{CN}]$ 内。故对联合乘法在 (1) 中可换用真空二次范数。截去无界乘法再送极限即得 (2)。

## 两份对称壳的几何

这里只说明[半壳稿][split]由同心壳换成镜面对称两壳所需的细节。覆盖方片先略加厚并与 $x>d$ 相交，取其有限并为扩大后的 $P$，边界面积为零。平移 $d/2$ 不改变覆盖数的量级。对 $P'$ 取欧氏三维开邻域
$$
      O_\lambda=\{(x,y,t_{\rm E}):x>0,\
               \operatorname{dist}_\infty((x,y,t_{\rm E}),P')<\lambda x\}.
$$
平面片视为 $t_{\rm E}=0$。固定 $0<c<1/100$，以 $O_{2c}\setminus\overline{O_c}$ 为全壳，以 $O_{3c}$ 的平面截片减去内片为缓冲 $e$，对侧全作镜射。两边内片对应半壳稿的 $u,v$，缓冲对应 $e,f$，余下零面为 $r$。每枚原方片只须固定多枚边长为所在 $x$ 小倍数的立方就可覆盖其 $O_{3c}$ 部分。内片到缓冲外、壳到内片、壳到缓冲外零面及两壳之间的距离，在任一需分片的点均至少为其 $x$ 的固定正倍数。这用距离函数的 Lipschitz 性及各阈值之间的空档即可。两个全壳分隔内外，因而给定两壳及其余零时面后，内片的两个条件密度分开。具体的条件独立沿用[原格开壳][open]与[球壳的几何修改][shape]。每一固定的有限并，等值面由有限片平面组成，因为到矩形的无穷范数距离分段仿射。可在两阈值间放间隔为 $C h$ 的分隔层，层数 $\gtrsim h^{-1}$，每层至多 $O(h^{-2})$ 枚有界重数的边长 $O(h)$ 盒。任一内外格路径必穿越各层。这里常数只需在固定几何下有限，先传递条件独立，再作统一计数。

按半壳稿 (4) 逐片比较，所需每一份密度及其逆的对数至多 $CN$。这包括两侧 $(e,s,s')$ 对镜像的密度，因为整份记录本身已与镜像相隔所在尺度正倍距离。按该稿 (5)–(8) 取对数、分别去平均和还原平方根，得到 (4)–(5)。对 $\mathcal A,\mathcal B$ 的乘积表示另按下段分解，避免直接对无界的一侧逐片相乘。

整体分解中只给 $P$ 设置有界缓冲 $e$，选在 $x>d/2$ 内。令 $w$ 为其余平面，取 $d\pi(e)\nu_e(du)\rho_e(dw)$ 为参考，$\rho_e=\pi(dw\mid e)$。比较 $u$ 与 $w$ 的条件密度有双向界。再把 $\rho_e$ 按 $w=(r_0,f_0,v)$ 分解，其中 $v=L$，$f_0$ 必须覆盖所有会贴近 $v$ 的记录。在 $e$ 外再给一层宽度为所在尺度小倍数的有界缓冲 $r_0$，其余 $w\setminus L$ 全给 $f_0$。比较 $v$ 与 $(u,e,r_0)$ 给定 $f_0$ 的密度时只需分割有界的一组。$\pi(de,df_0)$ 对边际乘积等价，故用半壳稿 (3) 的两侧纤维表示确得 $\mathcal A\bar\otimes\mathcal B$。这些缓冲只用于乘积表示，不改变 (8) 的选择。

## 两个因子上的秩一测试

另有一条不使用 (4) 的结果。取 t16x [矩阵行稿 (1)、(6)][oldrow]（$d6325a83$）的任意两片及余量，片内有两个作用在不同因子的矩阵代数 $B(H_1),B(H_2)$。若 $D=|w\rangle\langle g|$，$w,g\in H_1\otimes H_2$ 均为单位向量，则该稿 (3) 对 $D$ 成立，两个向量都允许任意 Schmidt 秩。写
$$
        w=\sum_i\lambda_i e_i\otimes f_i,\qquad
        g=\sum_j\mu_j u_j\otimes v_j
$$
为 Schmidt 展开。取 $U_{ij}=\mu_j|e_i\rangle\langle u_j|$，$V_{ij}=\lambda_i|f_i\rangle\langle v_j|$，有
$$
   D=\sum_{ij}U_{ij}V_{ij},\qquad
       \sum U_{ij}U_{ij}^*\le1,\qquad\sum V_{ij}^*V_{ij}\le1 .
$$
若交换两片次序，把 $\mu_j$ 改给第二片、$\lambda_i$ 改给第一片即可。故两种次序在中间插入任意收缩后的范数都至多一。伴随用反向次序取伴随。先截有限和，以此上盖代入矩阵行稿 (4) 的两个半平面，独立小平移仍有同一低能连续模。平滑后第一片伴随作用真空与第二片作用真空的图范数平方和各有固定上盖，用行与列不等式和共同时间求导即得。一次换侧或换角用矩阵行稿 (6) 对这两族作 Cauchy，端点真空替换用两片积的共同导数。因此任意秩一均有同一误差，截去的 Schmidt 尾按普通算子范数恢复。迹范数一致有界的 $D$ 用奇异值分解立即推广。此论证允许不同倾角，没有给一般纤维中心标签的矩阵分解。

**边界。** (1) 只把联合片升级至完整代数。若待测向量只知在一条光线段的真实局域实空间，尚不能把其零时面函数当成只读这条光线因果影响区域。该次序下仍需控制未纳入 $P\cup L$ 的资料。

[quarter]: ../../20261211-conformal-locality/midpoint/quarter.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[oldrow]: ../../20261211-ising-kac-fold/mirror/row.md
[open]: ../../20261211-tangent-uniqueness/box/markov.md
[shape]: ../../20261211-conformal-locality/radial/space.md#球壳条件独立

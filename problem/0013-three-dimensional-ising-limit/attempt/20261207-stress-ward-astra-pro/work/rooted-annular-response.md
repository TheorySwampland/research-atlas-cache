# 从球环的两张边界到单源电流的一阶方向响应

取[原正磁窗与平移接触](flat-flux-calibration.md)，$q=e_1$，$D(v)=G(v+q)-G(v-q)$，$\theta$ 为过原点的 $q$ 镜。以下使用原仓[正 Coulomb 分支](fixed-shift-spectrum.md) $|v|G(v)\to A_c>0$。固定任一有限边集，令 $H$ 为其电流奇偶指示 $b_e$ 的任意实函数，$\lambda(H)$ 为单源电流 IIC（远磁端趋于无穷的局部极限）中的均值。下式定义了一个对各有限边集相容的线性泛函，极限不依赖远点在所示锥内的取法：
$$
 \nu_q(H)=\lim_{|v|\to\infty,\ |v_q|\ge c|v|}
 {G(v)\over D(v)}\big(\mathbb E^{0v} H-\mathbb E^{0,\theta v}H\big),\qquad c>0.       \tag{1}
$$
特别可用 $v=Nq$ 定义。它给出了真实有源律的一阶方向差，$\nu_q(1)=0$。只主张有限维相容性。

## 有限边记录的磁偶极

记 $t=\tanh\beta_c$、$d_0=t^{-1}-t$、$w_e=t+d_0b_e$。有限边集上各个 $w_A=\prod_{e\in A}w_e$ 是函数空间的一组基。逐边翻转给 $G(v)\mathbb E^{0v}w_A=\langle\sigma_0\sigma_{\partial A}\sigma_v\rangle$。线性延拓定义局部奇自旋多项式 $P_H$，使 $K_H(v)=G(v)\mathbb E^{0v}H=\langle P_H\sigma_v\rangle$。因此 (1) 的分子为 $\langle (P_H-\theta P_H)\sigma_v\rangle$，其分母就是原差腿。[奇偶图换源与单源局部极限](magnetic-source-neighborhood.md)

说明[整层谱矩与 Coulomb 偶极的识别](odd-layer-amplitude.md)在这里所需的空间界。记 $O=P_H-\theta P_H$，把它在过零点的 $q$ 镜下展开为半侧轨道的差自旋 $D_u$、和自旋 $S_u$ 及固定面自旋的乘积。每项有奇数枚差槽。给定异号域，差侧的远磁端须与一个局部差槽配对，其余条件因子由常数上盖。由铁磁偶矩的配对上界及折叠二点恒等式，$|\langle O\sigma_v\rangle|$ 至多为固定有限和 $C_H\sum_u |G(v-u)-G(v-\theta u)|$。对 $|v|$ 充分大此和至多 $C'_H|D(v)|$。在 $|v_q|\gtrsim|v|$ 这由 Coulomb 梯度给出；在掠过镜面的区间，两个核均在该面为零，逐步累加二阶格差。分子的每步为 $O_H(|v|^{-3})$，正 Coulomb 核给分母 $|D(v)|\gtrsim |v_q|/|v|^3$。[格差极限及镜面估计 (5)–(6)](odd-layer-amplitude.md)

两份 $O$ 横向分开距离 $r$，其差侧标记各有奇数枚；每个差侧配对至少有一对穿过两簇。其余配对及同号条件矩均有界。该跨簇差二点的无条件均值为 $O_H(r^{-3})$，因对应的两个局部高差是有界步长，且两簇沿横向分离。于是同层相关绝对可和，横镜平方范数也有该界。现在逐项满足[整层带符号谱测度 (1)–(3)](odd-layer-amplitude.md)的条件。放缩聚点在穿孔三维空间调和：横镜范数界允许用 $\Delta\phi$ 的零反射范数测试，避开原点的轴段按[对数截断](longitudinal-slab-cancellation.md)可去。$C_H/|x|^2$ 的两端上盖与 $q$ 镜奇性强制聚点为 $q$ 偶极；整层谱矩定出唯一系数 $b(O)/b(d)$。锥中局部一致收敛沿用[有限交叉谱测度、磁谱锥及格差界](odd-layer-amplitude.md)：当 $q$ 投影有宏观深度，对带切向相位的层方块应用同一反射方差估计，再由单磁谱锥控制固定阶格差。得到 (1)。

## 变更源点的精确公式

取任意固定格路径 $P:0\to h$（按模二边集计），$\tau_h H$ 表示把 $H$ 的支撑移至 $+h$。对奇偶配置 $b$ 置
$$
 (\mathcal R_h H)(b)=w_P(b)\,(\tau_h H)(b\mathbin\triangle P).
$$
翻转 $P$ 并平移根点给 $K_{\mathcal R_h H}(v)=K_H(v-h)$。因此
$$
 \lambda(\mathcal R_h H)=\lambda(H),\qquad
 \nu_q(\mathcal R_h H)=\nu_q(H)-h_q\lambda(H).                      \tag{2}
$$
这里包括路径与记录相交的情形。为证第二式，只取 (1) 的 $v=\pm Nq$。由单源局部极限，$K_H(v)=\lambda(H)G(v)+o_H(|v|^{-1})$。余差的一次有界步格差在两轴端为 $o_H(N^{-2})$：沿 $q$ 分开局部多项式与磁端，反射平方各由铁磁偶矩配对上盖为 $O_H(N^{-1})$（奇数簇间至少一份跨线）。中央留 $\asymp N$ 格，单磁端的谱锥给纯坐标二阶差 $O_H(N^{-3})$，在两端固定小邻域一致。用长 $\lfloor\delta N\rfloor$ 的同向差商估计一步差，误差至多 $C_H\delta/N^2$，随后令 $\delta\downarrow0$。于是移位对 (1) 分子增加 $\lambda(H)[G(Nq-h)-G(-Nq-h)]+o(N^{-2})$，除以 $D(Nq)$ 趋于 $-h_q\lambda(H)$。特别地 $\nu_q(w_P)=-h_q$，故两根根轴键的 $\nu_q(b_{0,\pm q})=\mp 1/d_0$，横向根键的响应为零。

## 对整个原球环求和

写 $B_j=\{x:|x|_2\le j\}$，球心为实际的 $y$（下式相对坐标的原点）。对各原四次族或六次族分别取其[非磁端条件代数 (5)](fixed-root-cancellation.md)的双线性散度 $\sum_i[J_i(x)-J_i(x-e_i)]$，$J_i$ 的[有向通量公式](shear-projection.md)仅含有界程两自旋乘积。在 $J_i$ 中吸收原得分的 $1/2$，这样用 $R/A_R^2$ 配磁窗恰给原 $R/2$ 读数。将每一乘积 $\sigma_u\sigma_v$ 编码为一条固定短路径的 $w_P$，取路径规则平移协变，得到局部边记录 $H_{i,x}$。记
$$
 B^{\partial}_{j}=\sum_{x\in B_j,i}(H_{i,x}-H_{i,x-e_i}).
$$
内部边记录精确消掉，只需 $O((1+j)^2)$ 个边界项。对应的自旋多项式是 $q$ 镜奇，故对每个窗端对，该记录的有源均值等于 (1) 括号中两种均值之差的一半。若 $0\le k<L$ 且 $L/R$ 小于原上窗的缓冲，$B_L\setminus B_k$ 全在恒移区，且不含两磁端。令 $U_{k,L,R}$ 为本族在该环的原带符号 Ward 和，含全部分裂及全连通项。存在 $K_R\uparrow\infty$、$K_R=o(R)$，使
$$
 \sup_{0\le k<L\le K_R}\big|U_{k,L,R}-\mathcal C_R
       [\nu_q(B^\partial_L)-\nu_q(B^\partial_k)]\big|=o(1).         \tag{3}
$$
对每个固定 $j$，(1) 在原窗位移锥一致，$RA_R^{-2}\sum gfD(z-y)=2\mathcal C_R$（若以测试导数定义接触则误差 $O(R^{-2})$）。对有限多个 $j$ 及族同时取极限，再逐级增长 $K_R$ 即得。若接触用导数定义，增长可同时保证边界系数乘该误差仍趋零。(3) 只作两张边界之差，环的厚度及其包含的径向分段数均未乘入误差。球心处从未对原族条件化；仅在构造相减的两个边界多项式时延拓了同一双线性散度。

(2) 还给出边界响应与体内一个根键记录的恒等式。对 $A=B_L\setminus B_k$ 且 $k$ 大于局部通量半径，令 $c_i=\langle J_i(0)\rangle$。在 $x\in A$，从 $0$ 至 $e_i$ 的单键与 $H_{i,x}$ 不交，取 $H=H_{i,x-e_i}$ 于 (2) 可得
$$
 \nu_q(B^\partial_L-B^\partial_k)=
 -\sum_{x\in A}[\lambda(H_{q,x-q})-c_q]
 -d_0\sum_{x\in A,i}\nu_q\big[(b_{0,e_i}-p)(H_{i,x}-c_i)\big],
 \qquad p=(1-t)/d_0.                                                \tag{4}
$$
确实 $\tau_{e_i}H=H_{i,x}$，而 $w_{0,e_i}-1=d_0(b_{0,e_i}-p)$；常数项由 $\nu_q(w_{0,e_i})=-\mathbf1_{i=q}$ 抵去。$p$ 也是根键的 IIC 占据均值。式中两项均为指定格律的读数，系数确定。第一项绝对值至多 $C\epsilon(k-C)\chi_{L+C}$。在 $K_{H_{q,x-q}}(v)-c_qG(v)$ 中逐键用[中心化局部偶插入与 switching](fixed-root-cancellation.md)；外源为 $0,v$，先固定 $x$ 令 $v\to\infty$，每个远磁腿除以 $G(v)$ 趋一。近腿是 $G(x+O(1))$，避让距离至少 $k-C$，然后求和即得。

因此在 (3) 的整个增长球环上，绝对 $o(1)$ 等价于两种 IIC 读数在 (4) 中的带符号匹配（取 $\mathcal C_R\ge c>0$ 的记录）。这把跨许多径向段的缺口具体定位为根键与中心化远通量的一阶方向相关。现有 $\epsilon(k-C)\chi_{L+C}$ 上界可以增长，(2) 定出的单根响应也不能独立决定这个混合记录。扩展到预定宏观半径还缺少 (1) 对增长支撑的定量收敛率。

## 两个分支上保留有限远端

在原非零接触记录上，令 $W_R(v)=RA_R^{-2}\sum_y g(y/R) f((y+v)/R)$，以精确中心差定义 $2\mathcal C_R=\sum_v W_R(v)D(v)$。置
$$
 \nu_{q,R}(H)={1\over 2\mathcal C_R}\sum_v W_R(v)[K_H(v)-K_H(\theta v)],\qquad
 V_R(v)=W_R(v)-W_R(\theta v).
$$
对预定的 $k<L\le\rho R$，$\rho$ 固定充分小、$k$ 超过通量半径，逐边变更源点直接给出原完整有源体项的有限格距恒等式
$$
\begin{split}
 U_{k,L,R}={}&-d_0\mathcal C_R\sum_{x\in A,i}
      \nu_{q,R}[(b_{0,e_i}-p)(H_{i,x}-c_i)] + T_{k,L,R},\\
 T_{k,L,R}={}&\tfrac12\sum_{x\in A,i,v}[V_R(v+e_i)-V_R(v)]
             \operatorname{Cov}(J_i(x-e_i),\sigma_0\sigma_v),\\
 |T_{k,L,R}|\le{}& C\epsilon(k-C)\chi_{L+C}.                       \tag{5}
\end{split}
$$
证明只需在中心化记录 $H=H_{i,x-e_i}-c_i$ 上使用 $\tau_{e_i}H-H=(\mathcal R_{e_i}H-H)-(w_{0,e_i}-1)\tau_{e_i}H$。$K_{\mathcal R_{e_i}H}(v)=K_H(v-e_i)$，故第一项在原 $V_R$ 权下的和，经格上分部求和，精确给出 $T_{k,L,R}$。另外 $U_{k,L,R}=\mathcal C_R\nu_{q,R}(B_L^\partial-B_k^\partial)$，因为此边界的自旋插入为镜奇。$V_R$ 的这一个格差满足 $\sum_v|\Delta_i V_R(v)|\le C/a_R$，$a_R=\chi_R/R^3$；移到光滑下窗后，单步消去 Ward 权的 $R$。其支撑的两批 $v$ 与所有 $x\in A$ 均有固定宏观缓冲。近根 switching 上盖协方差为 $C\epsilon(k-C) a_R\sum_{|b|\le C}G(x+b)$，从而得到 (5)。这里的 $\rho$ 还保证两张边界及中间所有锚都在恒移区。若不用近根避让，前两行仍严格成立。

对固定柱函数 $H$，上述折叠界在两分支均给 $|\nu_{q,R}(H)|\le C_H$：有限多处有界移位的 $G(v-u)-G(v-\theta u)$ 在窗内定号，将纵向格差移到光滑磁窗即可。故在带电尺度任取子列可再取子列，使所有有限奇偶柱函数同时收敛到 $\nu_*$。每一聚点仍满足 (2)。确实 $K_H-\lambda(H)G=o_H(1)G$ 在两批移位磁窗上一致，将有限步平移 $h$ 移到 $V_R$ 仅花 $O_h(1/a_R)$ 的权重总变差，因此 $(\nu_{q,R}(\mathcal R_h H)-\nu_{q,R}(H))$ 中的余差趋零。对 $G$ 本身，反射后只剩 $G(v-h)-G(v-\theta h)$，原窗与其有界格移的中心差读数相差 $O_h(R^{-1})$，除以 $2\mathcal C_R$ 后得到 $-h_q$。沿该子列，(3)–(4) 随之成立，将 $\nu_q$ 换成 $\nu_*$ 并慢选 $K_R$。正分支有 (1) 识别唯一聚点；弱分支目前只得到这组共同约束。无须取子列的 (5) 将固定小宏观半径的累计缺口归到同一个实际根键与远通量的方向相关，以及写明的磁窗梯度项。现有误差界尚不能证明二者的原符号和为绝对 $o(1)$。

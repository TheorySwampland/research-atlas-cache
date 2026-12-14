# 维数二以上的严格三球单调量，含三阶共振

## 1　全实剂量

用[三次搬移 (1)–(3)](irrenstep.md)、[收缩系数 (1)–(6)](irrenkernel.md)、[二次三球稿](uvsphereward.md)的反射正性及固定端初级场前提。以下为纸面候选。取实际固定端 $Q$，在单位三球选有限个磁偶、空间反演偶标量初级态，按分离二点正交归一。对非零实表 $v$ 令
$$
  h=\max_{v_a\ne0}k_a,\qquad
       2\le h<(3+e_*)/2,\qquad 1<e_*<3/2 ,
$$
$e_*$ 为[搬移稿](irrenstep.md)的偶传递下指数。若 $h<2$ 可直接用[二次三球稿 (1)](uvsphereward.md)。没有假设 $v$ 描述某条实际非固定运动。

设 $p_a=3-k_a$，$D=s\partial_s$，$f_a=s^{p_a}v_a$，$T_a=p_af_a$，$\mathscr L(f)=\log Z(f)$ 为**三次**真空扣除后的实对数。记 $d=|z-w|$ 为弦长，$\omega(z,w)=1-z\cdot w=d^2/2$。写
$$
\begin{aligned}
 I_a &= \int \omega(z,w)d^{-2k_a}\,dz\,dw ,\\
 J_{abc}(z,w)&=\int
       E_Q[\mathcal O_a(z)\mathcal O_b(w)\mathcal O_c(u)]\,du ,
 & I_{abc}&=\int \omega(z,w)J_{abc}(z,w)\,dz\,dw .
\end{aligned}
$$
第三点只在 $z\ne w$ 时积分。右侧用分离真空值。以上加权积分绝对收敛，见第 2 节。定义
$$
  r_\rho(s)=
    \begin{cases}
       s^\rho/(\rho(\rho-3)), & \rho\ne3,\\
       s^3\log(s)/3,&\rho=3 ,
    \end{cases}
$$
$$
  F_v(s)=\mathscr L(f)
       +\sum_a p_a^2 v_a^2 I_a\,r_{2p_a}(s)
       +\sum_{a,b,c} p_ap_b v_a v_b v_c I_{abc}\,
                               r_{p_a+p_b+p_c}(s).
$$
末项对**有序**三元表求和，不再乘 $1/6$。可另加任意常数乘 $s^3$。特别三枚维数二的作用有对数共振位，其系数由实际三点型决定，可以为零。

**定理。** 在三球中，实作用 $f$ 后 $\sum_a T_a\mathcal O_a$ 的分离连通二点 $C_s$ 是非负 Radon 测度，精确定义见第 2 节。对所有 $s>0$，
$$
  \boxed{\qquad
       D(D-3)F_v(s)=\int_{z\ne w}\omega(z,w)\,dC_s(z,w)>0 ,
       \qquad D\left(\frac{D F_v(s)}{s^3}\right)>0 .
       \qquad}                                                      \tag{1}
$$
等式两端有限且随 $s$ 实解析。$s^{-3}D F_v(s)$ 在零端趋于负无穷。这里未与平直无限体积压力或真实离开端的参数作认同。

## 2　分离测度不需要完整的壁密度

先在对角线外定义
$$
 C_s=H_s+
       \left(\sum_a T_a^2 d^{-2k_a}
       +\sum_{a,b,c} T_a T_b f_c J_{abc}(z,w)\right)dz\,dw,\qquad
 H_s[\varphi\otimes\psi]=\mathscr L''(f)[\varphi T,\psi T].           \tag{2}
$$
$H_s$ 在整个乘积上按分布解释。由整性和实轴正下盖，右端双线性型对两窗的上确界乘积有界。它有唯一的分布延拓，具体把光滑联合测试在有限坐标片分解成乘积 Fourier 级数，系数绝对可和；光滑张量积稠密。**无需**从核逐阶一次可积推出全阶求和仍在一次可积空间。

由[收缩稿第 2 节](irrenkernel.md)的近对估计，若三点中最近距 $t$、其余两距可比 $r$，则三点真空值的模至多
$$
                            C t^{e_*-2h}r^{-e_*-h}.
$$
确实减去最近对的真空矩不影响三点，第三枚居中。最近对传到固定比例 $r$ 处，第三枚付 $C r^{-h}$。对一致小截断仍成立，若 $r$ 也小于截断则直接用三份模上盖。固定 $z,w$ 距离 $d\ll1$，第三点靠近一端至距离 $O(d)$ 时，积分费用至多 $C d^{3-3h}$，因为 $2h-e_*<3$。余下至多
$$
       C d^{e_*-2h}\int_d^{O(1)} u^{2-e_*-h}\,du\le C'd^{3-3h},
$$
用了 $e_*+h>3$。因此 $J_{abc}=O(d^{3-3h})=o(d^{-2h})$，且 $I_{abc}$ 绝对收敛，因 $h<9/4<8/3$。$I_a$ 有限因 $h<5/2$。分离测试上的 (2) 正是截断真作用的连通二点极限。对 $\log Z_\epsilon$ 取两个导数，将二次和三次扣项的二阶导数加回，各给 (2) 中一项。三次项的两次微分抵消 $1/6$，剩下一枚作用标签。用[收缩稿第 1 节](irrenkernel.md)的导数收敛及上述分离可积上盖传递。背景可以在截断时删去任意固定反射面宽 $2\epsilon$ 的贴面带，不改变极限。

取该面的任一正侧光滑紧支测试，对镜像测试配对。删带后的作用两半分别可测且互为镜像，故原真空的反射正性保持；可先将正侧测试居中。由上段得 $C_s$ 与这一对测试配对非负。任取一对不同的中心 $z,w$，使它们互换的大球面镜射同时互换两枚同半径径向平滑小帽。令每枚帽积分为一，半径小于中心测地距离一半。由前式，$C_s$ 经这对帽子平滑后在此二点处非负。对任一分离紧区用同一充分小半径，帽近似恒等在光滑测试拓扑收敛，故 (2) 在对角线外是正分布，亦即非负 Radon 测度。

## 3　用 Fourier 表示消去对角余项

固定非负光滑径向函数 $\chi$，在 $\mathbb R^4$ 中单位球上为一、半径二以外为零，径向非增，写 $\chi_\delta(z,w)=\chi((z-w)/\delta)$。有
$$
  |H_s[\chi_\delta]|\le C_s',\qquad
  |H_s[\omega\chi_\delta]|\le C_s'\delta^2 .                       \tag{3}
$$
第一式把 $\chi$ 作 Fourier 反演，每一频率给两份模为一的测试 $e^{i\xi\cdot z/\delta},e^{-i\xi\cdot w/\delta}$，权的绝对积分与 $\delta$ 无关。第二式同理，用 $|u|^2\chi(u)/2$ 的变换并提出 $\delta^2$。对固定 $\delta$ 此表示也在光滑拓扑中收敛。故
$$
   \int_{z\ne w}\omega\,dC_s
       = H_s[\omega]+\sum_a T_a^2 I_a
                       +\sum_{a,b,c}T_aT_bf_c I_{abc}.              \tag{4}
$$
确实乘 $1-\chi_\delta$ 后在分离区有 (2)，左侧用单调收敛，右侧由 (3) 和加权绝对可积给极限。

严格性可直接从无权的 (3) 读出。最高层平方项之和有正系数乘 $d^{-2h}$。由第 2 节估计，在足够小的固定邻域，(2) 中显式两部分的和至少是该首项的一半。以 $\chi_{\delta_0}-\chi_\delta$ 测试，固定小的 $\delta_0$，令 $\delta\downarrow0$。显式部分趋于正无穷，$H_s$ 部分有界。故 $C_s$ 在对角线外不为零，(4) 严格正。这也说明为何不能把未加权的真协方差直接当作全局有限测度。

## 4　共形恒等式

由[收缩稿 (6)](irrenkernel.md)，对常数表 $f$ 有 $\mathscr L(f)=\mathscr L((\lambda^{p_a} f_a)_a)$。取 $\lambda=(\cosh t+z_i\sinh t)^{-1}$，对 $i=1,\ldots,4$ 在零点求二阶导数相加，得
$$
       0=\mathscr L'[U]-3\mathscr L'[T]
                +\sum_{i=1}^4\mathscr L''[z_iT,z_iT],
                 \qquad U_a=p_a^2 f_a .
$$
与 $D^2\mathscr L=\mathscr L'[U]+\mathscr L''[T,T]$ 合并，$D(D-3)\mathscr L=H_s[\omega]$。用 $D(D-3)r_\rho=s^\rho$ 加回 (4) 两个显式项，即得 (1)。实解析性由实轴正性和整性。最后，扣除后 $\mathscr L$ 从总次数四起，$D\mathscr L=O_v(s^{4(3-h)})=o(s^3)$。显式三次项即使有对数，仍低于最高层的二次项在小 $s$ 的贡献。该二次项在 $s^{-3}D F_v$ 中系数严格负且次数为 $3-2h<0$，故有上述零端行为。


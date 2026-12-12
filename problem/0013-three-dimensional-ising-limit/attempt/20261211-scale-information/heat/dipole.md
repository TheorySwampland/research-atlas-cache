# 一枚热插入与镜奇磁偶极的严格负配对

ising-max-04（t180），Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。任取轴距一单位的实际磁切线 $X$，$K(r)=E X(0)X(re)$，$g^2=K$。以下均为候选的条件推导。用 t16v 的[热插入 (1)](../../20261211-tangent-uniqueness/thermal/insertion.md)、[热秩一 (1)–(3)](../../20261211-tangent-uniqueness/thermal/rank.md)、[热荷 (1)–(4)](../../20261211-tangent-uniqueness/thermal/charge.md)、[两端乘积](../../20261211-tangent-uniqueness/thermal/product.md)、[分离 (1)](../../20261211-tangent-uniqueness/thermal/separation.md)（均 176765b9）、[远磁腿 (1)](../../20261211-tangent-uniqueness/thermal/far-leg.md)（d342bc05）、[单镜 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)、[热斜率 (1)–(6)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)（均 8ae28ad0），以及 t16w 的[磁点](../../20261211-conformal-locality/local/point.md)、[平移](../../20261211-conformal-locality/local/translation.md)（e7114716）。用到各稿所列全尺度估计。以下只用分离插入，不要求热场平方在同点存在。

## 两个方向

热荷 $\Lambda$ 按一枚固定径向光滑紧支体概率窗的平方标定为一。$\varepsilon(p)$ 是对应的中心化热插入，原格取该窗平方的原格热系数 $\lambda_R$ 乘一枚中心化最近邻热键。写
$$
  A(r)=\Lambda(X(0)X(re)),\qquad
  B(r)=\mathcal L(\varepsilon(0)X(re)),\qquad
  D(r)=-r^{-1}\mathcal D_e(\varepsilon(0)X(re)).
$$
这里 $\mathcal L$ 是普通远磁荷，$\mathcal D_e$ 是以过原点法向 $e$ 的镜面读远磁偶极，标定为 $\mathcal L X(z)=1,\ \mathcal D_e X(z)=e\cdot z$。$T_z$ 表面上一枚法向导数。对所有 $r>0$，
$$
 \boxed{\begin{gathered}
   \mathcal D_e(\varepsilon(0)X(z))=-(e\cdot z)D(|z|),\qquad
   -\mathcal D_e(\varepsilon(0)T_z)=D(r)
                    \quad(e\cdot z=0,\ |z|=r),\\
   D(r)\asymp B(r)\asymp K(r)/A(r)>0 .
 \end{gathered}}                                                    \tag{1}
$$
常数统一于所有实际切线。第二行的 $B$ 对应反号两腿换成同号两腿，$D$ 则对一组成反号的近腿和远腿同时保留一次法向。

### 外端和角度

回顾一种只用单镜的传递，另见[磁坐标 (1)](../../20261211-scale-rigidity/mirror/charge.md)（a3b2ec4a）。对有界区域内读数 $F$，先读
$$
       \mathcal D_e(F)=\lim_{L\to\infty}
             \frac{E[F(X(Le)-X(-Le))]}{-2 K'(L)}.                 \tag{2}
$$
分母可比于 $K(L)/L$。沿原格轴向镜由单镜 (2)，以 $T_{0,1}=(\sigma_{e_3}-\sigma_{-e_3})/2$ 为参照，用[一格传递 (4)–(6)](../../20261211-ising-c4-09/bias/station.md)（5c3f0bba）及外点周围小壳投影，得 (2) 的比与原格磁偶极按物理单位换算之差在格极限至多 $C_F L^{-\gamma}$。这是先把 $F$ 的镜奇部分向外投，保留 $T_{0,1}$，再将一格按 (4) 换成固定小物理高度的半差商后送高度到零。外点与其反射方向分别处在分离壳，故统一旋转到任意 $e$。读局部 $L^1$ 函数时，紧片固定，误差常数可取该范数乘固定常数。分离插入时先投到各自小壳，核估计相同。单热键投到固定物理小壳有统一上界，由热秩一 (2)。它与磁点的固定远配对由热插入 (1) 中的磁平方替身确定，该替身逼近误差也可由热秩一 (1) 在各自固定壳上估计。

若把远端两单位方向改为 $v,w$，$v\ne w$，它们关于法向 $e=(v-w)/|v-w|$ 的镜面对称。仍除以 $-2K'(L)$ 时，极限为 $|v-w|\mathcal D_e(F)/2$，因为参照法向腿与外端配对正好多此因子。固定方向即可，不需外腿相碰的一致估计。三条差可相加，所以将 $\mathcal D_e(F)$ 正齐次延伸到任意向量后可加。确实任何两个不共线向量是某个三角形的相继两边，经共同伸缩使其外接圆半径为一，即可用三条单位方向之差；共线用反向变号。因此它是向量配对。旋转不变性和 $\varepsilon$ 的标量性给 (1) 第一式。对磁点位置求一次导数给第二式。此处求导在不碰热点的固定小片上进行，磁点到小壳的平移导数有各固定阶上盖，可与外端极限交换。

$B(1)\asymp1$ 由远磁腿 (1) 以热键为内根，乘回 $\lambda_R\asymp P(1,R)^{-1}$。$D(1)$ 的绝对值有统一上盖，用 (2) 的壳代表即可。按热荷 (4) 和定标，$A(1)\asymp1$。把空间改为 $rz$、磁点改为 $X(rz)/g(r)$，热荷改为新的概率窗平方定标。这时热插入需乘原来的 $\Lambda(X(\phi_r)^2)/K(r)\asymp A(r)/K(r)$，$\phi_r$ 为质量不变的宽 $r$ 窗。磁荷与磁点的单位相消，偶极另除 $r$，这正好是 $D(r)$ 的定义。故只剩 $D(1)>0$ 需证。上述逼近及固定尺度壳上盖也说明 $B(1),D(1)$ 对实际切线连续，严格性可用紧性统一化。

## 域标微扰

固定 $e=e_3$，$\theta$ 是关于 $e^\perp$ 的反射，$U_z=(X(z)-X(\theta z))/2$ 在此页表示上下半差。取 $z$ 在正侧。镜内热键放在原点，沿面方向取键。原格在若干镜像站对加入任意实的单体域标势 $V=\sum b_i\sigma_i\sigma_{\theta i}$。按热斜率 (4)–(5) 的折叠，给出域标后两枚反号腿与镜内热键分别用两份独立的铁磁符号图。前者的条件均值随反号域扩大而增，后者相反。域标 FKG 在单体势下不变。因此对一枚位于正侧的远反号腿与 $U_z$ 的积，和热键的协方差非正。先送远，得
$$
   \mathcal D_e(\varepsilon(0)U_z e^V) E e^V
         -\mathcal D_e(U_z e^V) E[\varepsilon(0)e^V]\le0 .          \tag{3}
$$
此式可先全用原格定标读。取 $V=0$ 时给 $D\ge0$。

假设 $D(1)=0$，取 $z=e$。令 $V=tV_R$，其中
$$
 V_R=(R^3g_R^2)^{-1}\sum_{i_3>0} f(i/R)\sigma_i\sigma_{\theta i},
$$
$f$ 实光滑，紧支于正侧，避开 $z$。$g_R$ 是原格轴向二点的平方根。对固定 $f$，(3) 左边在 $|t|\le1$ 具有一致二阶导数上盖。实指数矩和有限幂用热斜率稿 (5) 之后的同一估计，两个支撑有固定正距。再把热键、$U_z$ 分投到各自不碰支撑的固定小壳，偶极只用外围固定壳上的一致有界权。假设使常数项趋零，两侧 $t$ 的 Taylor 界迫使线性项趋零。该项只有一次 $V_R$，按分离核取极限，改变 $f$ 得
$$
 \mathcal D_e\!\left[\varepsilon(0)U_z X(w)X(\theta w)\right]
             = E[\varepsilon(0) X(w)X(\theta w)]
                         \quad(w_3>0,\ w\ne z).                   \tag{4}
$$
这里 $\mathcal D_e(U_z)=1$，而热键已中心化。

取 $w=(1+s)e$。左边对 $z,w$ 和 $\theta z,\theta w$ 分别用热斜率 (3) 的近对替换，得
$$
        -K(s)\mathcal D_e[\varepsilon(0)U_w]+O(s^\xi)
             =K(s)(1+s)D(1+s)+O(s^\xi).
$$
用分离小壳后，余下单热点、另一磁点与偶极外端的范数均有界。$D$ 非负且在一处为零，故 $D(1+s)=O(s^2)$，由分离磁点的二阶平移界。因 $K(s)\le C s^{-2\beta}$ 且 $\beta<3/4$，左边趋零。右边趋向严格正数，由热分离 (1) 对热键的两端和 $\pm e$ 使用后乘 $\lambda_R$ 即得。矛盾，证明 (1)。

这里使用的负配对是**一枚热键在有限处、远磁腿带法向**。热斜率稿给出的 $A'(r)$ 是两枚近磁腿都带法向、热键送远。下游同时使用这两种配对。

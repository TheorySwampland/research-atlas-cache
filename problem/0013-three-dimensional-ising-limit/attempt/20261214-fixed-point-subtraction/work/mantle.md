# 用一枚完整圆盘保住贴光锥的两个读数

本篇及[固定点](inversion.md)、[双向取等](arc.md)采用题定的临界自由态实际磁切线。依赖 t13v [磁网][energy]及[楔对偶][wedge]、[时间片 (1)][slice]、02 [补缝与传播][mesh]、[模图及共同域][domain]、[三个有限因子的相对熵界 (1)][cocycle]、07 [完整互信息差 (1)–(5)][intrinsic]。这些前件按各自上游作候选。用 $\mathcal M$ 表内菱形网，对一般开集取内部菱形生成。此时由时间片与加性也可以用内部实时间磁场网。

## 1　两片与条件

时空坐标 $(t,\rho n)$，$n\in S^1$，$\rho>0$。写 $D_r=\{|t|+\rho< r\}$，其底盘仍可指零时面的普通圆盘。以 $(-r,0)$ 为锥顶，记 $O_r(b)$ 为 02 [方向函数区域][sort]取截止 $2rb(n)$ 的平移像，即写 $z=(t+r,\mathbf x)$ 时
$$
         z\in I^+(0),\qquad z^2<2rb(n)(z^0-\mathbf x\cdot n)
                                    \quad\text{对全部 }n .
$$
等价地，$z$ 在开锥内且与每颗边点 $rb(n)(1,n)$ 严格类空。$b=1$ 时为 $D_r$。这里**锥顶固定**。例如将 $b$ 换成常数 $h>1$，得到底盘半径 $rh$、底盘时刻 $r(h-1)$ 的菱形。

取 $1\le b\le3/2$ 连续，$b-1$ 支于一段闭真弧。对 $\epsilon>0$ 取真正有内部的薄窗
$$
    P_\epsilon(b)=
    \left\{0<\rho-t-r<\epsilon r,\
           0<\rho+t-r<2r(b(n)-1)\right\}.                           \tag{1}
$$
各窗严格在 $D_r$ 的类空补内。若 $b-1,c-1$ 的支撑可放进两段不交闭弧，则充分小的 $\epsilon$ 下两窗互相类空。确实闭极限是同一光锥上半径至少 $r$ 的两段，任意一对点的负洛伦兹平方至少是 $2r^2(1-\cos\delta)$，$\delta$ 为角距下界。$r$ 只在本篇作长度参数，不是格距。

记 $M_0=\mathcal M(D_r)$，$P,Q$ 在代数式中指两窗代数。取完整条件互信息
$$
  d_\epsilon(b,c)=d(P:Q\mid M_0),\qquad
  d_\partial(b,c)=\lim_{\epsilon\downarrow0}d_\epsilon(b,c)\ge0.     \tag{2}
$$
允许无穷，极限由两端单调存在。这里先用 07 式 (1) 的有限因子上确界定义，任意开窗未预设有内部矩阵穷尽。第 5 节给出所需分片。关键是**中间一直保留完整的 $M_0$**。

## 2　窗口退去时，四角代数仍可确定

记 $N_\epsilon(b)=M_0\vee\mathcal M(P_\epsilon(b))$。用锥顶为零时的 $O(a)$ 记号，有
$$
 \boxed{\quad
   \mathcal M(O(2rb))\ \subset\
      \operatorname{Ad}U(r e_0)\bigcap_{\epsilon>0}N_\epsilon(b)
       \ \subset\ \bigcap_{s>r}\mathcal M(O(2sb)).
      \quad}                                                        \tag{3}
$$
两窗并对应 $b+c-1$。缩小极限可以先沿任意共尾的正数列。对每一固定轮廓，左右两端至多在可数多个 $r$ 不同，因为作用空间可分，递增闭单位球的右跳点至多可数，参见[盘对偶 (1)–(2)][dual]。特别在其余半径，四角的模图都趋于目标。若 $X$ 已有伸缩协变，所有半径都没有这种跳跃。

证明左包含。用原时空坐标。对 $0<\beta<1$ 取全空间类空图
$$
       t=\beta(\rho-r)_+ .
$$
只要 $1-\beta$ 足够小，图上 $r<\rho<rb(n)$ 的部分严格在 (1) 中，$\rho<r$ 的部分由底盘给出。$\rho=r,\ b(n)>1$ 的接缝也已覆盖。事实上在 $t=0$ 的小盘上，圆弧外的点也落入 (1)，按[平面补缝][mesh]加入圆弧。这里覆盖指该点有一枚小菱形的代数已包含在 $N_\epsilon(b)$ 中。

给定 $O_r(b)$ 内紧集，任何经过该集的无尽因果线，$\beta$ 充分趋一时必在上述已覆盖部分穿过图。因图的全局斜率小于一，每条线有唯一交点。若测试点时间非正，其锥内条件使它属于原菱形，向未来到零时面已穿在内盘。若为正，点严格在图的上方，交点在过去，且径向位置一致有界。若出现交点 $\rho\ge rb(n)$，取子列使测试点和交点同时收敛。极限交点在光锥上，且在同一方向边点或其光向未来。于是极限测试点在该边点的闭未来，违反严格类空性。这也处理 $\rho=r,\ b(n)=1$ 的情况。由[未覆盖因果线论证][mesh]，紧含菱形的代数均在 $N_\epsilon(b)$ 中。这里未把一张零面自身当作 Cauchy 面。

证明右包含。在锥顶为零的坐标中，(1) 的极限点为 $p=a(1,n)$，$r\le a\le rb(n)$。任取 $s>r$，将这些点往未来移 $\tau e_0$。$\tau>0$ 一致充分小时它们在 $O(2sb)$ 内。事实上对任一方向 $m$，与 $sb(m)(1,m)$ 的平方差为
$$
       -2a s b(m)(1-n\cdot m)+2\tau(a-sb(m))+\tau^2 .
$$
靠近 $n=m$ 时第二项有统一严格负的一次系数，离开后首项有统一严格负界。移过的点也已严格在锥内。闭原菱形同时可移入更大开菱形，取 $\tau<2(s-r)$。由紧性，固定这样小的 $\tau$ 后可取足够小的 $\epsilon$ 使同一包含成立。先交 $\epsilon$，再在代数上用平移强连续撤去 $\tau$，得 (3)。

下降代数的 Tomita 图收敛可用交换子转成递增情形。各窗与底盘有共同外部类空菱形。对固定 $r,b,c$，所有充分薄的窗和基区都含在一枚固定的大菱形内。各角都有共同模域和模尾，使用[共同域稿 (1)][domain]。固定轮廓的 $r$ 例外也可由固定锥顶、用稍小的好半径从左穷尽消去。

## 3　一份有界的正损失

在 (3) 的非例外半径，写
$$
 M_{00}=M_0,\qquad
 M_{10}=\mathcal M(O_r(b)),\quad M_{01}=\mathcal M(O_r(c)),\quad
 M_{11}=\mathcal M(O_r(b+c-1)).
$$
下式本身在例外半径也直接用这四个真实代数定义。取任一共同外菱形所给代数 $E$，其真空循环且与所有充分薄窗、底盘及各 $M_{ij}$ 对易。令 $\Delta_{ij}$ 为四份真空模算子。对 $A,B$ 取 $M_0$ 中压缩，设
$$
 \begin{aligned}
  h_{A,B}(t)&=
  \langle\Delta_{11}^{it}B\Omega,\Delta_{01}^{it}A\Omega\rangle
     -\langle\Delta_{10}^{it}B\Omega,\Delta_{00}^{it}A\Omega\rangle,\\
  q(t)&=\sup_{A,B,\ T\in E}
       \frac{\big(|h_{A,B}(t)|-2\|\Delta_{01}^{it}A\Omega-T\Omega\|\big)_+}
                                                    {1+\|T\|},\\
  \mathcal L_X(r;b,c)&=\int_{\mathbb R}
                   q(t)^2\,\frac{\pi\,dt}{2\cosh^2(\pi t)} .
 \end{aligned}                                                      \tag{4}
$$
上确界中 $T$ 范数任意有限，$A,B$ 的范围如上。连续函数的上确界可测。$0\le\mathcal L_X\le4$，所用 $E$ 可以改变数值，零值条件不变。

**约定与上盖。** 在每个正厚度也可按 02 [有限余循环][cocycle]用共同有限矩阵逼近四角。准确说，取 $P_i\subset P,\ Q_i\subset Q,\ B_i\subset M_0$ 含单位矩阵因子，使各角由这三组组成并在有界元上强星逼近各自的代数，记沿这样的列取 $\liminf I(P_i:Q_i\mid B_i)$ 再取下确界为 $\widehat d_\epsilon$。没有这样的列时按正无穷。若两窗能由含单位矩阵因子内部逼近，按 07 [单侧差 (3) 和第 3 节][intrinsic]，$\widehat d_\epsilon\le d_\epsilon$。不需要在一般开窗上预设该性质。第 4 节将借平面外罩直接构造够用的比较。对非例外半径，
$$
 \boxed{\begin{aligned}
   \mathcal L_X(r;b,c)&\le \liminf_{\epsilon\downarrow0}
                                             \widehat d_\epsilon ,\\
   \mathcal L_X(r;b,c)=0
      &\iff \Delta_{11}^{-it}\Delta_{01}^{it}
              =\Delta_{10}^{-it}\Delta_{00}^{it}
                                \quad(t\in\mathbb R).
 \end{aligned}}                                                     \tag{5}
$$
第二行对全部半径成立。事实上 $q(t)=0$ 时，用 $E\Omega$ 稠密逼近得到每对 $h_{A,B}(t)=0$，再用 $M_0\Omega$ 稠密及强连续即可。

证明第一行。固定正厚度先在矩阵逼近中用 $U,V$ 表[有限余循环 (1)][cocycle]中的两酉。设 $x=\sigma^t_{11}(B)\Omega,\ y=\sigma^t_{01}(A)\Omega$，暂用矩阵层的 $A,B$。同该稿 (2) 前的内积计算，
$$
 \begin{aligned}
   |h_{A,B}(t)|&\le\|(U-V)y\|+\|(U-V)\Omega\|\\
    &\le 2\|y-T\Omega\|+(1+\|T\|)\|(U-V)\Omega\|.
 \end{aligned}
$$
第一行先将 $\langle Ux,Uy\rangle$ 中第二槽换为 $Vy$，再在
$\langle\sigma_{10}^t(B)U\Omega,\sigma_{00}^t(A)V\Omega\rangle$
中把 $V\Omega$ 换成 $U\Omega$。剩余内积恰是参考项，由 $U\Omega$ 在 $10$ 角仍有原态。第二行用 $T$ 与两酉对易。故对任意固定的 $A,B,T$，把 $A,B$ 从矩阵层以压缩强星逼近，所得极限的商不超过 $\liminf\|(U-V)\Omega\|$。这个下极限与 $A,B,T$ 无关，可以再取上确界。Fatou 及 $\cosh^2\ge\sinh^2$ 给正厚度版本。最后用 (3) 的模图强收敛再做一次相同的下极限估计，证 (5)。此处不需模幂可微或有限矩阵有最小特征值下界。

## 4　相对的两段短弧

以下证明一项**无需假设任意时空开窗有矩阵穷尽**的比较。假设对某个单位向量 $e$，两弧分别在 $n\cdot e\ge\kappa>0$ 与 $n\cdot e\le-\kappa<0$，且
$$
      \eta=\max(\|b-1\|_\infty,\|c-1\|_\infty)<\kappa^2/100 .
$$
则 $\epsilon<\eta$ 时两窗的菱形生成元可分别放在[直扫](sweep.md)的两条平面臂的代数内，取两臂长度 $10r\eta/\kappa$。为看清几何，第一片窗中点有 $0<\rho-r<2r\eta$，$|t|<\rho-r$。以其空间位置为心、半径 $|t|$ 的闭圆盘在零时面严格在 $D_r$ 以外。把盘心减去 $(10r\eta/\kappa)e$，用平方展开即知该闭盘又严格在平移后的半径 $r$ 圆盘内。因此可略扩一次，得所需的内菱形包含。第二片反向。由 07 [平面补缝][plane]，完整开臂代数可用内部矩阵逼近。

如要对 (2) 用 07 的定义，即便两窗不先具备矩阵穷尽，也可以用其 (1) 的有限因子上确界。此时由包含关系和[直扫传递 (1)](transfer.md)，在该式适用的半径
$$
           d_\epsilon(b,c)\le
                        (10\eta/\kappa) g(\sigma_{\log r}X).
                                                                    \tag{6}
$$
第 3 节对 $\widehat d_\epsilon$ 的比较还须处理联合逼近。下面不靠完整开窗的矩阵穷尽，直接得到 $\mathcal L_X\le d_\partial$。

## 5　薄窗内部的一份共同表

各 $\epsilon$ 取圆周上有限个单位向量 $n_i$，最近的角距至多 $\epsilon$，$0<\epsilon<1/10$。在同一张分片平直图上取两臂，
$$
   t=(1-\epsilon/2)\big(\max_i \mathbf x\cdot n_i-r(1+\epsilon/4)\big)_+,
       \qquad r<\rho<rb(n) \quad\text{或}\quad r<\rho<rc(n).
$$
原盘及其外一圈都仍在零时面。两臂分别在各自开窗内。确实 $t<\rho-r$，而
$$
      0<\rho-r-t
         \le (\epsilon/2)(\rho-r)+\epsilon r/4
                                      +\rho(1-\cos\epsilon)<\epsilon r .
$$
另一个不等式直接由 $\rho<rb(n)$ 或 $\rho<rc(n)$。在每个平直面内用紧含相应开片的小基盘生成，臂代数记为 $P_*,Q_*$。可要求小菱形的闭包亦在相应开窗内，因为任意细覆盖仍生成同一开片代数。各平直面片可用有限直角多边形并从内部穷尽，相邻两层间按[平面补缝及 I 型因子][mesh]的分裂证明插入 I 型因子，逐层取有限矩阵逼近。所用多边形可取有限个紧含矩形的并，更新和参考片的实现用该稿 (1)，两壳分离只需每对固定多边形有正间隔。不同面的矩阵因子对易，故相乘给含单位的矩阵因子。

第 2 节的覆盖证明适用于这张图，因它在紧集上一致趋于 $(\rho-r)_+$，在外侧严格低于极限图，并在接缝附近与中盘同面。片内用开片覆盖，平直拼缝和内部顶点用[分片平直图][mesh]。于是对每个固定的 $V\Subset O_r(b)$，在充分小的 $\epsilon$ 上有
$$
             \mathcal M(V)\subset M_0\vee P_*
                              \subset N_\epsilon(b),
$$
其余同理。左端可用包含一枚固定内部菱形的递增开域穷尽目标，每一份所需的 $\epsilon$ 阈值容许不同。共同图投影按序夹逼，非例外半径上仍有模酉强收敛。在固定 $\epsilon$ 先按 07 [完整条件差及四角逼近][intrinsic]为 $P_*,Q_*,M_0$ 取共同矩阵表，使其条件互信息的上极限不超过
$d(P_*:Q_*\mid M_0)\le d_\epsilon(b,c)$。再按 (5) 证明的向量估计和夹逼过极限。由此在 (3) 的非例外半径得到
$$
                 \boxed{\qquad
                 \mathcal L_X(r;b,c)\le d_\partial(b,c).
                  \qquad}                                          \tag{7}
$$
特别在 (6) 的相对短弧上，这给出只用一次原格长时间经验上盖的完整模群估计。没有在几何极限前先固定矩阵维数。与[错开探针失读 (9)][loss]的差别在于，(7) 只压条件量，完整中盘和两份相邻资料的联合图仍保留了真实区域。

[loss]: ../../20261213-bridge-entropy/work/corner.md

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[slice]: ../../20261213-single-source-dynamics/work/timeslice.md
[dual]: ../../20261213-single-source-dynamics/work/dualdisk.md
[mesh]: ../../20261211-ising-c4-02-entropy/seam/slice.md
[sort]: ../../20261211-ising-c4-02-entropy/sort.md
[domain]: ../../20261211-ising-c4-02-entropy/domain.md
[cocycle]: ../../20261211-ising-c4-02-entropy/cocycle.md
[intrinsic]: ../../20261211-ising-c4-07-radial-comparison/cone/intrinsic.md
[plane]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md

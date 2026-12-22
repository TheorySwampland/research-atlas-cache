# 原单位切面上，两种磁流换配的二阶贡献

保持[原两枚正磁窗、切口、平移系数](flat-flux-calibration.md)。下端为 $z$，上端为 $y$，$z_q<y_q$。令 $a_R=\chi_R/R^3,\ \delta_R=R a_R$，$\omega_{yz}=R f(z/R)g(y/R)/A_R^2$，$A_R^2=R^3\chi_R$。在同一面元取下、上两层之间的两条真实对角线，方向向量为 $n+q,n-q$。下文写 $[F]=\gamma\sum_{x,y,z}\omega_{yz}(F_+-F_-)$，$\gamma=\sinh(2\beta_c)/4$。这个差始终包括全部切面。

对给定对角线 $(b,c)$，下、上端依次为 $b,c$，设
$$
 g_1=G(b-z)G(c-y),\quad g_2=G(b-y)G(c-z),\quad s=g_1+g_2,\quad d=g_1-g_2 .
$$
在这两种源配对下各取两份独立原电流，$p_i$ 是并图中 $b,c$ 接通的概率。写 $\bar p=(p_1+p_2)/2$。由 $g_1p_1=g_2p_2=-\kappa_4/2$，原磁对协方差分为两项，
$$
 C=s(1-\bar p)+Q,\qquad Q=\tfrac12 d(p_2-p_1)=\bar p\,d^2/s .        \tag{1}
$$
这是[Ising cache 的并合概率恒等式 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/bde363fa5a85c6b7fa004cd7c8f0190840f1ea79/research/critical-3d-ising-stress-renormalization/work/paired-current-shear.md)。算术平均对每种源条件各给一半。原切面 $N_1=[C]$，原二点交叉配对 $W_1=[s]$。下面确定 $[Q]$ 在原 Ward 单位的系数。若采用[经典两点极点留数 $L_c$ 的原仓结论](fixed-shift-spectrum.md)及[固定近根的接通输入](fixed-root-cancellation.md)，则
$$
 [Q]=\tfrac43 W_1+o(1)=\tfrac83\gamma L_c\,\mathcal C_R+o(1).
                                                                    \tag{2}
$$
此式使用原二点与真实两流接通，未使用分离四点的高斯极限。若只给出某列 $\delta_R\to0$，两项 $[Q],W_1$ 各为 $O(\delta_R)$，这一绝对精度结论独立于接通输入。非零但非经典的磁切线上还可在 $\delta_R$ 本身的单位比较它们。

## 逐端点控制分母与空间尾

对任意格距有
$$
 \gamma\sum\omega_{yz}\left(\frac{d_+^2}{s_+}+\frac{d_-^2}{s_-}\right)
       \le C\delta_R .                                               \tag{3}
$$
半径 $MR$ 以外右端还可乘 $C/M^2$（$M$ 充分大）。说明除以 $s$ 的步骤如下。令 $l\asymp R$ 于包含两窗投影的固定倍率圆盘，远处取 $l=|x|_\infty$。法向缓冲使从每个内根到每枚磁端的距离在相应区域为 $\asymp l$。记 $a_l=\chi_l/l^3$。对任一磁腿，在这组点的 $c l$ 邻域有 $G\le C a_l$，任一固定方向的中心二阶差至多 $C a_l/l^2$。[有缓冲的纯差分、横向格差及局部插值](https://github.com/TheorySwampland/ising-model-cache/blob/bde363fa5a85c6b7fa004cd7c8f0190840f1ea79/research/critical-3d-ising-stress-renormalization/work/current-orientation-difference.md)

在长 $2cl$ 的格线内，对任一这样非负的序列 $u$ 及中心相邻值 $u_0,u_1$，有
$$
 (\sqrt{u_1}-\sqrt{u_0})^2\le C a_l/l^2 .
$$
若 $u_0+u_1\le C a_l/l^2$ 可直接取和上盖。否则沿首差的反向从较小端向外走 $h$ 步，非负性与二阶差界给 $|u_1-u_0|\le (u_0+u_1)/h+C h a_l/l^2$。取 $h$ 为 $l\sqrt{(u_0+u_1)/a_l}$ 的一个充分小固定倍数并截至可用的整数步，即得结论。对角一步也可分作两次坐标步。接着用
$$
 (u-v)^2/(u+v)\le 2(\sqrt u-\sqrt v)^2
$$
于两份乘积 $u=g_1,v=g_2$。把乘积平方根的差拆在每条磁腿上，即有 $d^2/s\le C a_l^2/l^2$，无需各腿的相对下界。每壳有 $O(l^2)$ 枚面元，$\sum_{yz}\omega_{yz}=O(R^4/\chi_R)$。滑动红外给 $a_l\le C\delta_R/l$ 对 $l\ge R$ 成立，按二倍壳求和得 (3)。两近根总为一条单位面对角的两端，两外源离它们至少 $cR$。[固定不同近根的全并图接通式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)给 $1-\bar p=o(1)$ 一致，故 $[Q]=[d^2/s]+o(\delta_R)$。此处用的是全图概率。

## 在原窗上计算极限

平移宏观切面到 $X_n=0$。沿分离点上盒单位的磁切线 $K>0$，写 $Y=y/R,Z=z/R$（均计入此平移），$Y_0(X)=K(X-Y),\ Z_0(X)=K(X-Z)$。下标 $q,n$ 表示对切面点的空间导数，例如 $Y_q=\partial_q Y_0$；以下积分简记 $\int=\int f(Z)g(Y)dZ\,dY\int_{X_n=0}d^2X$。对两个真实端点在同一个面元中心展开。由分离格差的局部一致极限，$s_\pm/a_R^2\to 2Y_0 Z_0$，而
$$
 R d_\pm/a_R^2\longrightarrow
 Y_0Z_0(\partial_n\pm\partial_q)\log(Y_0/Z_0).
$$
由 (3) 得 $[Q]/\delta_R\to Q_*$，其中
$$
 Q_*=2\gamma\int
 \left[Z_0\frac{Y_nY_q}{Y_0}+Y_0\frac{Z_nZ_q}{Z_0}
                            -Y_nZ_q-Z_nY_q\right].                  \tag{4}
$$
同一记号下，$W_1/\delta_R\to W_*=-2\gamma\int(Y_n Z_q+Z_nY_q)$。可先沿 $q$ 整线把原两点交叉配对写作近层的有向行和减远层的有向行和；中心切向差给因子二，近远差给法向导数，再按 $q$ 分部求和。这个结果也直接来自[整面 Wick 通量的双格差 (2)](fixed-shift-spectrum.md)。用两腿各一阶的差，其壳尾同 (3)；连续分部积分的端项由相同衰减消失。

若 $K(X)=c_*|X|^{-p}$，在两个不同的轴向上有精确恒等式
$$
 K_nK_q/K=\frac{p}{p+2}K_{nq}.
$$
式 (4) 的前两项按 $q$ 分部积分后恰是后两项的 $p/(p+2)$ 倍。故对任何这样的真实磁切线，
$$
 Q_*=\left(1+\frac{p}{p+2}\right)W_* .                            \tag{5}
$$
在 $\delta_R\to\delta_*>0$ 的经典分支，$p=1$，即得 $4/3$。结合 (3)、$W_1=O(\delta_R)$ 及原仓 $W_1=2\gamma L_c\mathcal C_R+o(1)$，得到 (2)。沿弱分支即便绝对数值趋零，(5) 仍给定幂律切线上的相对系数。

更一般地，若 $K(r)=r^{-1}\int e^{-mr}\,d\nu(m)$ 是正的 Yukawa 混合，则在原两窗上 $0<W_*<Q_*<2W_*$。为证，令 $k=K(r)$，设 $\lambda=-k'/k=1/r+\mathbb E_r m$ 为指数倾斜后的均值加 $1/r$。当 $i\ne j$，有
$$
 \frac{K_iK_j}{K}=F(r) K_{ij},\qquad
 F(r)=\frac{\lambda^2}{\lambda^2+r^{-2}+\operatorname{Var}_r(m)+\lambda/r}\in(0,1).
$$
固定一行和两磁端，绕 $X\cdot q=Y\cdot q$ 作反射。对上端腿，$\partial_{nq}K(X-Y)$ 在这条反射线左侧为正，右侧为负，$F$ 关于该线偶。另一条腿在左点的值严格大于其镜像值，因为 $Z$ 的纵坐标更小。对下端腿绕 $Z$ 的纵坐标反射，正半侧在右，上端腿在该侧较大。因此两份自乘项的积分都严格为正，而且各严格小于将其 $F$ 换成一的积分。后两份积分之和正是 $W_*/(2\gamma)$。这也证明原磁窗上 $W_*>0$。

## 对应的物理缺口

在 (1) 的原概率算术平均下，让 $H_R=[s(1-\bar p)]$。达到平移 Ward 恒等式的剩余条件是
$$
 rH_R=\left(1-\tfrac83 r\gamma L_c\right)\mathcal C_R+o(1).        \tag{6}
$$
$H_R$ 每个面对角都用两份真实回避概率，再在整面取向相减。式 (2) 已在绝对 Ward 单位上支付 $[Q]$，其系数在正经典留数、非零接触尺度上严格为正。式 (3) 的二阶小量来自 $d^2/s$；$H_R$ 中的 $s$ 大两个格距幂，因而单独的回避率趋零不足以得到 (6) 的阶一有向系数。

## 用两根指定边见证的部分系数

取每枚面对角的另一个方格顶点 $w$，例如与下端 $b$ 同一层的那一个。令 $E$ 为并图中 $bw,wc$ 都有正重数，两近根由这条指定折路接通。写 $p_i(E)$ 为两种配对下的原概率。带并图事件的 switching 保留 $g_1p_1(E)=g_2p_2(E)$。在 (1) 的 $Q$ 中取 $Q(E)=d[p_2(E)-p_1(E)]/2$，其补项 $Q-Q(E)$ 只计全图接通且这条折路没有开启的部分。沿上文任何真实非零磁切线，
$$
 \frac{[Q(E)]}{\delta_R}\to P_{\angle}Q_*,\qquad
 \frac{[Q]-[Q(E)]}{\delta_R}\to (1-P_{\angle})Q_*,\qquad
 0<P_{\angle}<1 .                                                   \tag{7}
$$
这个系数可以在原单磁态中显式写出。置 $c=\cosh\beta_c,\ t=\sinh\beta_c$（本节 $t$ 取双曲正弦），
$$
 \ell=\lim_{|v|\to\infty}
       \frac{\langle\sigma_b\sigma_w\sigma_c\sigma_v\rangle}{G(b-v)}.
$$
有限边换源和[单磁流局部极限](magnetic-source-neighborhood.md)给该极限；固定平移的远磁比趋一，故分母用 $G(c-v)$ 同值。原格旋转反射使两面对角用同一个 $\ell$。则
$$
 P_{\angle}=1-2e^{-\beta_c}(c-t\ell)
                      +[c^2+t^2-ct(1+\ell)]^2 .                    \tag{8}
$$
事实上在单电流 $uv$ 中让有限边集 $D$ 的各边重数均为零，其概率为未归一化带源配分权删边前后的比，即 $\langle\sigma_u\sigma_v\prod_{ij\in D}(c-t\sigma_i\sigma_j)\rangle/G(u-v)$。只删 $bw$，根在 $b$ 给极限 $c-t$，根在 $c$ 给 $c-t\ell$。同删两边，两种根均给 $c^2+t^2-ct(1+\ell)$，因两键能的乘积恰为 $\sigma_b\sigma_c$。两流独立，对并图中两根边的缺失作容斥即得 (8)。局部极限在两外端距此面元至少 $c_0R$ 时一致；再用 (3) 即得 (7)。这里不需将全图接通事件替换成无限有源流中的非局部事件。

两份系数都有严格下界。条件于所有边的奇偶，原流在各边上的重数独立。每根边在两流并图开启的条件概率至少为 $1-(\cosh\beta_c)^{-2}$，故 $P_{\angle}\ge(1-(\cosh\beta_c)^{-2})^2$。反向，单个有源流的一根指定边为空有一致正概率。先将其奇边构形按切换经过该边的一个单位方格边界配对，奇偶源集不变，权比介于 $\tanh^4\beta_c$ 及其倒数之间。因此该边偶数的概率至少为 $\tanh^4\beta_c/(1+\tanh^4\beta_c)$，条件于偶数其为零的概率是 $1/c$。两流同时在 $bw$ 为空的概率也有一致正下界。这证明严格上界，且在正经典分支上，两份真实并合事件分别承担 (2) 的严格正份额。

## 把剩余量只放在概率的方向差上

还能消去 (6) 中两种面对角使用不同配分权的影响。对切面的同一单位方格，分别以 $\widehat G_y,\widehat G_z$ 表示从两个真实磁端到该方格四个顶点的磁腿平均。令 $\eta_R$ 为 (3) 之后固定面对角的 $1-p_i$ 在所有上述面元和端点上的上确界。则
$$
 H_R=2\gamma\sum_{x,y,z}\omega_{yz}\widehat G_y\widehat G_z
                      (\bar p_--\bar p_+)+O(\eta_R\delta_R).        \tag{9}
$$
证明可逐方格完成。设四角的一条磁腿为 $U_{ij}$，其中 $i,j=\pm1$ 是切向、法向符号。写作 $U_{ij}=\widehat U+iU_q+jU_n+ijU_{qn}$。在 (3) 的每一壳有 $|U_q|+|U_n|\le C a_l/l$，$|U_{qn}|\le C a_l/l^2$。同一对角的两端下标互为负。两条磁腿的两份交叉积相加后线性项消去，故两方向各有 $|s_\pm-2\widehat G_y\widehat G_z|\le C a_l^2/l^2$。乘各自至多 $\eta_R$ 的真实回避率，按 (3) 的壳计数求和，即得 (9)。无穷切面上的和可先在有限盘内成对求差再耗尽；误差本身逐端点逐面元绝对可和。

这样，(6) 的左侧可换成 $2r\gamma\sum\omega_{yz}\widehat G_y\widehat G_z(\bar p_--\bar p_+)$，误差在 $\delta_R$ 单位亦趋零。两方向的确定权已完全相同，所求系数只涉及把同一对源流的近根从一条面对角移到另一条后，全图并合率的有向改变。

## 一份已在整条切面上精确相消的局部并合

在 (7) 的同一个下层拐点 $w$，可保留一份有明确权重的真实接通，并单独求出它对**完整四点累积量**的剪切。令 $k=\tanh(\beta_c/2)$。在一条有源电流上，对靠近源的指定边 $e$，用独立均匀标记及其原重数 $j$，按概率
$$
 A(0)=0,\qquad A(j)=k\coth\beta_c\quad(j\text{ 奇}),\qquad
 A(j)=1\quad(j>0\text{ 偶})
$$
保留该边。设该电流的源为 $b,z$，$e=bw$，则
$$
 G(b-z)\,\mathbf P^{bz}(e\text{ 被保留})=k G(w-z).                  \tag{10}
$$
这是有限自由盒上的精确等式。固定其余各边，原本需要 $e$ 奇时，保留权重之和为 $\sinh\beta_c\, k\coth\beta_c=k\cosh\beta_c$，恰为移动源到 $w$ 后的偶边权重乘 $k$。原本需要偶时，保留权重之和为 $\cosh\beta_c-1=k\sinh\beta_c$。两种配分权除以同一个真空配分权即得 (10)。在只按这三种重数选取、且保证保留的边开启的规则中，后一个等式也给出了 $k$ 的最大允许值。

在两种源配对中，让以 $b$ 为近根的那一色保留 $bw$、以 $c$ 为近根的那一色保留 $cw$，两个标记独立，事件记为 $E_*$。它逐构形蕴含 $E$。设 $p_i^*=\mathbf P_i(E_*)$；按两色独立对 (10) 作两次，得到
$$
 g_1p_1^*=g_2p_2^*=k^2G(w-z)G(w-y).
$$
这个事件显式区分颜色，两份换配的共同权由 (10) 保证。取 $+$ 对角时 $w=(x+q)^-$，取 $-$ 对角时 $w=x^-$。所以在每对真实磁端、每根完整切向纵线上，属于该事件的四点累积量 $-2g_1p_1^*$ 的面对角差之和**严格为零**：它是同层两点乘积的一步平移差。有限线段只留下两端值，固定格距送两端至无穷后均为零。不需要分别求两个取向在无穷平面上的非负总量。

相应的概率差项 $Q_*^{\rm mark}=d(p_2^*-p_1^*)/2$ 在两点幂律分支一般有非零的整面读数。事实上，单磁腿在靠近近根处平移一步的比值在远端趋远时一致趋一，这是[固定格移的单磁源比](magnetic-source-neighborhood.md)。由 (10) 有 $\bar p^*=(p_1^*+p_2^*)/2=k^2+o(1)$ 一致于原窗与全切面。因此
$$
 [Q_*^{\rm mark}]=k^2[Q]+o(\delta_R),\qquad
                [s\bar p^*]=[Q_*^{\rm mark}] .                       \tag{11}
$$
第二式是上段在真实四点累积量中的逐行抵消。这样，(2) 中比例为 $k^2$ 的概率差项在同一批已并合电流内已由另一项精确补回。其余并合配置仍占 $1-k^2$ 的概率差系数。对未加标记的完整通量，所缺的接触匹配仍由 (9) 指定。

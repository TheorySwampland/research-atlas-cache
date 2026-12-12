# 一枚面点的二次法向位移

沿用[两磁腿](pair.md)和[法向变化](height.md)的输入及记号，$\gamma(r)=\sqrt{K(r)}$，$k(r)=-K'(r)/r$。面坐标写为 $z,w$。以下先用有限个 $\cos D(f)$ 的实线性组合 $H$，$f$ 为实光滑紧支面窗，含常数。这个代数对乘法封闭。$D=X-Y, S=X+Y$，两层取同一条实际磁切线的独立样本，不预设尺度律。

## 三个线性量

写 $\partial_3 X(z)$ 为正负侧磁点半差除以高度的极限，只在下述配对中使用。定义

$$
 \begin{aligned}
 m_z(H)&=\tfrac12\mathcal L_+[S(z)H(D)],\\
 n_z(H)&=\lim_{L\to\infty}
   \frac{E[X(0,L)\partial_3X(z)H(D)]}
        {E[X(0,L)\partial_3X(z)]},\\
 j_{zw}(F)&=-\frac{\mathcal L_+[\partial_3X(z)\partial_3X(w) F(D)]}
                          {k(|z-w|)}\qquad(z\ne w),\\
 a_z(H)&=\tfrac12\int_P |z-w|^2 k(|z-w|)\,j_{zw}(\nabla_w H)\,d^2w .
 \end{aligned}                                                     \tag{1}
$$

前两项是 t15q [贴面标记与法向标记](../../20261211-ising-c4-10-replica-coupling/boundary/replica.md)的两种位置概率，$m_z(1)=n_z(1)=1$。法向标记可直接用其[反号远端 (1)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)。第三项是其[高度稿 (4)](../../20261211-ising-c4-10-replica-coupling/plane/height.md)两端都贴面时的泛函，对 $z,w$ 对称。最后一项只固定一个点，允许 $H$ 依赖其周围任意分离的面窗。$a_z(1)=0$。在镜外点分离时可将其看作把 $w$ 沿法向移动 $t|w-z|^2$ 后的混合一阶项，本文以 (1) 的积分为定义。

## 近点可积

对有界三角柱读数 $F$ 有

$$
   |j_{zw}(F)|\le C\|F\|_\infty/\gamma(|z-w|),\qquad
   |a_z(H)|\le C\int_P \gamma(|z-w|)\|\nabla_w H\|_\infty\,d^2w .
                                                                    \tag{2}
$$

第二式的常数不依赖窗、频率或支撑。为证第一式，先把 $z,w$ 抬到高度 $a,b\ll |z-w|$，各取磁半差，以宽度与距离同量级的面远窗实现 $\mathcal L_+$。对两反号腿用[单流删除](../choice/magnetic/delete.md)，抽出归一二点 $E[T_{z,a}T_{w,b}]\asymp ab k(|z-w|)$。余下每张删图用[和域远端 (3)](label.md)，再按[外径 (2)](radius.md)求和，与[法向变化 (5)](height.md)相同，这次无额外磁点，故只留下 $1/\gamma(|z-w|)$。宽远窗固定时先取网格，再送高度至零，最后放远。也可先把面窗挖去两端附近的圆盘，见下段。由 $r^2 k(r)\lesssim K(r)$ 及 (1) 即得次式。

这里说明极限的具体含义。在面磁多项式上先去掉各面标互撞和碰两端的带。在剩下的分离紧集用[点核解析性](../stress/kernel.md)及其小壳证明，归一的远腿只需投影到公共大壳，故可在固定分离构形上取各个极限。没有去带时，单流删除让剩余的第一层面磁标连同可能的远腿都落在同一张删图，第二层不变。按 Wick 取绝对窗上盖，远腿总有一枚到紧支面的二点支付其单位。每个固定阶误差在去带宽度趋零时一致消失，因为 $K$ 在面内可积。三角函数的 Taylor 和以同样的绝对窗 Wick 上盖逐项可和。这个论证也适用于 $m_z$，此时没有删图；$n_z$ 用反号远端稿。因而 $j_{zw}$ 的极限存在，且上述选择次序稳定。用有号三角系数逼近固定偶多项式时，可按 Taylor 系数或有限差分传递，不需对频率无界的族交换极限。

## 整个面上的检验

对 $G(D)=\sin D(f)$ 或这类测试的有限线性组合，用[切向稿](curl.md)的 $p,d,b$，有

$$
 \boxed{\begin{aligned}
    p(G)&=\int_P n_z(\nabla_z G)\,d^2z,\qquad
    d(G)=\int_P m_z(\nabla_z G)\,d^2z,\\
    b(G)&=\int_P a_z(\nabla_z G)\,d^2z .
 \end{aligned}}                                                   \tag{3}
$$

首行用[法向分部积分 (7)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)及定义。为证末行，取 $P_x(H)=\tfrac12\mathcal L_+[S(x)H(D)]$，$x=(z,h)$。由[高度稿 (2)](../../20261211-ising-c4-10-replica-coupling/plane/height.md)并送 $h\downarrow0$，

$$
       \partial_{z_i}m_z(H)=
              \int (z_i-w_i) k(|z-w|) j_{zw}(\nabla_w H)\,d^2w .
                                                                    \tag{4}
$$

这里的导数只作用于标记点，不动 $H$。去近区时可用 (2) 的面外同一证明，绝对核上盖为 $C\gamma(|z-w|)/|z-w|$，因磁滑动上指数 $\beta<1$ 在面上可积。亦可先按分布导数理解 (4)。$b(G)$ 恰为 $\int z\cdot \nabla_z m_z(H)|_{H=\nabla_z G}\,d^2z$，只先微分标记。把 (4) 对 $z,w$ 对换再平均，借 $j_{zw}=j_{wz}$ 和 Hessian 对称性得到 $|z-w|^2/2$，即末式。

## 一枚非尺度切线的见证

若某一实际磁切线 $U$ 不具尺度律，则在避开零点的环带窗余弦代数上，取 $z=0$ 的三个泛函 $n,m,a$ 满足

$$
                   n\ne m,\qquad a\notin\mathbb R(n-m).            \tag{5}
$$

事实上若 $a=\lambda(n-m)$，可去掉窗避开标记的条件。将窗乘趋于一的光滑截断，只去标记附近小圆。$m,n$ 用前面的固定标去带，$a$ 在 $w$ 靠近标记时用 (2) 一致消去，其余逐个 $w$ 用去带及支配收敛。于是对任意 $z$ 也成立，因为平移不改三者的定义。按 (3) 得 $b=\lambda(p-d)$ 对各正弦成立，取零处系数并极化即对全部柱多项式成立。由[单面比例与尺度律](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)得到矛盾。$n=m$ 同理推出 $p=d$，而这在一枚正窗的三次幂上不成立，见 t15q [三次核对](../../20261211-ising-c4-10-replica-coupling/plane/opening.md#用三次矩核对系数)与[严格缺口](../../20261211-ising-c4-10-replica-coupling/plane/weight.md)。

可将有限个见证窗的支撑同放在 $0<r_-\le |z|\le r_+<\infty$。因为 $m(1)=n(1)=1,a(1)=0$，(5) 还给出一枚有界光滑偶读数 $H$ 满足 $m(H)=n(H)=0,\ a(H)=1$。这是[同心环带乘法](ring.md)所用的单环模板。这里没有把场律的接近性或一个点的几何角度用于不同切线之间的比较。

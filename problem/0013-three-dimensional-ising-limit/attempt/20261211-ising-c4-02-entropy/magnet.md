# 从圆盘的模生成元差得到磁场的尺度律

ising-c4-02，Lacia。条件证明，依赖 [截锥平均 (A)](cap.md) 的结论、t13v 的 [楔与圆盘](../20261211-ising-kac-fold/modular/wedge.md)、[面场的能量界](../20261211-ising-kac-fold/modular/energy.md)、[欧氏替身 (2)](../20261211-ising-kac-fold/modular/selection.md) 与 t13s 的 [有号首项](../20261211-tangent-uniqueness/higher/signed.md)、[滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)。这些上游研究稿在本端只作输入。

## 结论

若一枚实际切线满足上述前件，则在全部测试上有某个实 $\Delta$ 使 $X$ 与 $e^{s\Delta}X(e^s\,\cdot)$ 对每个实 $s$ 同律。下文只用全未来锥的模群 $V(s)=e^{isD}$ 的平移关系和局部公式 [截锥 (5)](cap.md#两端拼接与整个未来锥)。无需另假设该群在有界区域上几何作用。

## 局部导数可以用有界算子逼近

在真空 Hilbert 空间取实、偶、紧支、光滑的时间概率窗 $\eta$ 和非负紧支光滑的面概率窗 $\varphi$，都支于单位球内。设
$$
 A_h=M(\varphi_h),\qquad\varphi_h(x)=h^{-2}\varphi(x/h),\qquad
 v_h=\int\eta(s)U(hs e_0)A_h\Omega\,ds .
$$
$M$ 是零时面磁乘法。写 $g(h)$ 为物理轴距 $h$ 的二点平方根。$B_{A_h}\le C g(h)$，$g(h)\lesssim h^{-\beta}$，其中 $\beta<3/4$。第一式用滑动幂在二维面上的局部可积性，且 $A_h/g(h)$ 有一致次高斯尾，由正窗 Wick 界。

取 $\rho=2h$，$R=40h$，记 $K_\pm=K_{\pm R/2,R}$。由 [共同域 (2)](domain.md#实时间光滑窗) 和 [截锥 (5)](cap.md#两端拼接与整个未来锥) 有
$$
 Dv_h=(K_+-K_-)v_h,\qquad \|K_\pm^j v_h\|\le C_j g(h).                \tag{1}
$$
两枚菱形及各自的类空补均容纳所需半径的小菱形，中心距原点为 $O(h)$。向 $v_h$ 加正虚时后，可由时间积分的有限和在两个 $K_\pm$ 图范数下逼近，且 (5) 控制 $D$ 的图范数。再去掉正虚时，(1) 成立。

给定 $0<\epsilon<1$，存在自伴 $B_h$ 属于以零为心、半径 $2R$ 的菱形代数，使

$$
        \|B_h\|\le C_\epsilon g(h) h^{-\epsilon}(1+|\log h|),
             \qquad \|B_h\Omega-iDv_h\|\to0 .                        \tag{2}
$$

取 $J$ 使 $J\epsilon>\beta$。以 $j h^\epsilon$、$0\le j\le J$ 为节点对 $e^{itK_\pm}v_h$ 作一阶导数差分。系数为 $h^{-\epsilon}$ 乘固定实常数，在次数 $\le J$ 的多项式上精确。由 (1) 误差为 $O_J(h^{J\epsilon}g(h))$。把 $A_h$ 先在高度 $g(h)(1+|\log h|)$ 截断，在真空向量上误差比任何固定正幂小。再用上面的实时间窗平均其平移共轭，得到两个菱形中共同的自伴有界算子。每个节点的演化用相应模群共轭此算子，在真空上恰给演化向量。模群保持各自代数，故两份差分的差满足 (2)。各差分系数之和为零，所以 $\omega(B_h)=0$。

令 $C$ 为时间反射的反酉，在零时面是复共轭。它交换 $K_+,K_-$，固定实偶窗平均。由 (1) 有 $C(iDv_h)=iDv_h$。将上述算子换成 $(B_h+C B_h C)/2$，仍用原记号。它满足相同的 (2) 和支撑条件，且 $B_h\Omega$ 为实。此处必须作对称化或改用中心奇差分，前向差分在反酉下会换成反向差分。

## 单场向量的伸缩

写 $T_r=e^{-rH}$。正虚时单场点向量记作 $\psi(r)=X(i r e_0)\Omega$，采用重构的 Wightman 管内记号。它也等于 $T_r A_h\Omega$ 在 $h\downarrow0$ 时的强极限，因为两个向量的内积用严格正欧氏时间差的光滑二点核给出。对每个 $r>0$，

$$
 T_r v_h\longrightarrow\psi(r),\qquad
 H T_r v_h\longrightarrow H\psi(r).
$$

这是因为 $T_{r/2} A_h\Omega$ 强收敛、实时间为 $O(h)$ 且 $H T_{r/2}$ 有界。

令 $\zeta>0$ 为有号磁首项的余量指数，(2) 中选 $\epsilon<\zeta$。由欧氏替身和有号首项，存在与 $r$ 无关的实数 $a_h$，使每个固定 $r>0$ 都有
$$
               \|T_r iD v_h-a_h T_r A_h\Omega\|=o_r(1).              \tag{3}
$$
详述如下。先选择固定的标准外向量 $u=T_1 M(\varphi)\Omega$，用
$a_h=\langle u,B_h\Omega\rangle/\langle u,A_h\Omega\rangle$。
分母有正下界。分子由上述反酉对称化为实。用 [欧氏替身](../20261211-ising-kac-fold/modular/selection.md) 把 $B_h$ 换成只读半径 $O(h)$ 的中心化读数，绝对值至多 $C\|B_h\|$。对它与 $A_h$ 两个内端，$u$ 与 $T_r G$ 两个外端，$\|G\|\le1$，应用 [有号首项的中心化行列式估计 (4) 的证明](../20261211-ising-kac-fold/modular/selection.md#只保留一个磁方向)。该版本只要求两内端中心化。同一替身用于两个外端。行列式上界为
$C_r h^\zeta g(h)^{-2}\|B_h\| g(h)=o(1)$。
面迹可按面窗逼近，$\|G\|_1\le1$。除以标准分母，对 $G$ 取上确界，再用 (2) 即得 (3)。

平移关系给 $V(s)T_r V(-s)=T_{e^sr}$，故
$$
          iD T_r v_h=-r H T_r v_h+T_r iD v_h.
$$
固定一枚 $r>0$，用 $\operatorname{Dom}D$ 中与 $\psi(r)$ 配对非零的向量测试。左边有极限，(3) 使 $a_h$ 必有有限实极限 $\Delta$。于是对每个 $r>0$，闭性给

$$
       iD\psi(r)=r\partial_r\psi(r)+\Delta\psi(r),\qquad
       V(s)\psi(r)=e^{s\Delta}\psi(e^s r).                           \tag{4}
$$

第二式由对 $e^{s\Delta}V(-s)\psi(e^s r)$ 微分得到。平移后取 Wightman 分布边值，给出对所有紧支光滑实时间窗 $f$ 的等式
$$
   V(s)\phi(f)\Omega=e^{s\Delta}\phi(f_s)\Omega,\qquad
            f_s(x)=e^{-3s}f(e^{-s}x).                                \tag{5}
$$

## 从真空向量到算子

选 $p$ 使 $f$ 支在 $I^+(p)$ 内，令 $M=M(I^+(e^s p))$。由全未来锥的几何作用，$V(s)\phi(f)V(-s)$ 和 $e^{s\Delta}\phi(f_s)$ 都从属于 $M$。它们在 $M'\Omega$ 上作用相同，理由是 (5) 且真空在各自定义域中。还要验证公共核。

令 $N=1+H$。依 [能量界 (2)–(3)](../20261211-ising-kac-fold/modular/energy.md)，两算子均在 $\operatorname{Dom} N^\nu$ 上有图范数控制，该域均为核，其中 $\beta<\nu<1$。第一算子用 $V(s)HV(-s)=e^sH$。取 $p'=e^s p-\delta e_0$，$\delta>0$，则 $M(I^+(p'))'\Omega$ 稠密，且这些向量的时间平移在 $|t|<\delta/2$ 时属于 $M'\Omega$。对这种向量用支在此时间段的光滑核平均，仍是 $M'\Omega$ 的向量，因为可直接对有界算子共轭作弱积分。所得向量在 $\operatorname{Dom}N^\nu$ 稠密。确实固定磨光核后算子从 Hilbert 空间到图空间有界，先用稠密性，再用近似单位。因此两算子相等。

最后由酉保持真空得到全部 Wightman 矩的伸缩律，正虚时间给分离欧氏矩。Wick 上盖的局部可积性排除对角附加项，联合指数矩确定磁场律，得所述结论。二点及双侧滑动幂给 $\alpha\le\Delta\le\beta$。该论证没有比较两枚不同的切线。

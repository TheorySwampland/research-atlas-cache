# 稀薄附板集迫使协方差有平面 Markov 性

沿用[尺度稿](scale.md)和[厚板稿](fold.md)。本页不要求原格的反射正性、红外界或谱密度。假设 $q(s)\to0$。$U_0$ 表普通双无源中所有碰固定厚板的分量之并。

**排除引理。** 以下两条不可能沿同一列 $R\to\infty$ 成立。

* 对每个离开平面的紧集 $E\subset\mathbb R^3$，有
$$
                     q(R)\,E\operatorname{cap}(U_0\cap RE)\to0.     \tag{1}
$$
* 有 $1<\alpha<2$ 和固定 $C$ 使所有固定 $L\ge1$ 皆满足
$$
                     \limsup_R q(LR)/q(R)\le C L^{-\alpha}.          \tag{2}
$$

只要 (1) 对一个坐标面成立即可，其他方向从立方对称得到。思路是把删簇损失夹在平面线性投影及其非负锥版本之间。极限中二者重合，故跨板二点能完全通过平面上线性观测传递。以下证明此结论进而强制低频易感率至少二次增长。

## 极限协方差与平面迹

给光滑紧支实测试 $f$，记 $f_R(x)=R^{-3}f(x/R)$，$Q_R(f,h)=G(f_R,h_R)/q(R)$，此处 $Q_R$ 带参数表示形式。沿子列有
$$
 Q_R(f,h)\to Q(f,h)=\int f(x)h(y)k(x-y)\,dx\,dy.
$$
事实上 $R^{-3}\sum_z[G(z)/q(R)]\delta_{z/R}$ 在紧集上有界。按[尺度稿 (4)](scale.md)，局部弱极限有密度，黎曼和给上式。写 $p=2-\gamma<2$（必要时减小 $\gamma$），用最大范数或欧氏范数均可。由 (2) 与二幂环带比较，对几乎所有 $x$，
$$
 \begin{array}{ll}
 c\le k(x)\le C |x|^{-p},&0<|x|\le1,\\
 c|x|^{-p}\le k(x)\le C |x|^{-\alpha},& |x|\ge1 .
 \end{array}                                                        \tag{3}
$$
小球质量 $O(\epsilon^{3-p})$ 排除原子。写 $\rho$ 为正谱测度，$Q(f)=\int|\widehat f|^2d\rho$，傅里叶变换用 $e^{-ix\cdot\xi}$，常数吸收在测度内。以下可复化；一般实双线性叙述按复化取共轭。Hilbert 空间是测试的 $Q$ 完备化，等同 $L^2(\rho)$。

沿第一坐标分解 $\xi=(v,u)$。对任何 $\phi\in C_c^\infty(\mathbb R^2)$，用非负积分一的光滑近似单位 $\eta_\epsilon(t)$，有
$$
 \sup_{\epsilon\le1}Q(\eta_\epsilon\otimes\phi)<\infty,
 \qquad \int|\widehat\phi(u)|^2\,d\rho(v,u)<\infty.
$$
前式由 (3) 和 $|z|^{-p}$ 在二维局部可积，后式用 Fatou。故 $\delta_t\otimes\phi$ 作为 Hilbert 空间向量存在，光滑平行层从任一侧都范数收敛到它，谱代表为 $e^{-itv}\widehat\phi(u)$。$\nu(du)=\int_{\mathbb R}d\rho(v,u)$ 是局部有限温和测度，因为用同一非零均值 $\phi$ 的频移，上界对频移一致，故每个单位球质量一致有界。零面这些迹张成的闭子空间是全部只依赖 $u$ 的 $L^2(\nu)$，由光滑测试的傅里叶变换稠密。记正交投影为 $\mathcal P$。

## 删簇损失的下界

先在固定格距沿[厚板稿 (8)](fold.md)的有限穷竭逐元取子列，得 $0\preceq P_{\rm lat}\preceq G$，正侧与负侧之间矩阵元等于 $G$，各矩阵元在 $0$ 与 $G$ 之间。再以 $Q_R$ 的单位取连续子列极限 $P$，有 $0\preceq P\preceq Q$。后一步可按受 $Q_R$ 核测度控制的局部弱收敛抽取，故 $P$ 是 $Q$ 空间上的正压缩形式。

对分居两个开半空间的测试 $P(f,h)=Q(f,h)$。让 $h$ 从对侧逼近零面迹，得该等式对任一单侧 $f$ 和任一零面迹 $h$ 成立。去掉 $\{|x_1|<\epsilon\}$ 的光滑截断在 $Q$ 中收敛，由 (3) 的局部可积性即可。因此所有 $f$ 都有上述等式，推出
$$
                         P(f)\ge\|\mathcal P f\|_Q^2 .              \tag{4}
$$
这一步不需要单层格自旋收敛到连续场的迹。

## 正锥上界

固定 $f\ge0$ 光滑紧支。取 $L$ 充分大，$\epsilon>0$ 充分小。在有限图中对 $U_0$ 的每个记录，将删后磁腿限制到 $Q_{\lfloor LR\rfloor}$ 内，GKS 保证非负源的方差只会降低。等价地，可在原图只删除盒内 $U_0$ 及盒外厚度 $m$ 的整壳，两域不通。由[正锥删点 (2)–(3)](scale.md)，损失的上界可分三份。在固定 $R,L,\epsilon$ 先取自由耗尽，所用站集有限，极小值按正定性连续，$U_0$ 的有限站律收敛。

* 对外壳，壳内两点均至少 $c q(LR)$，而 $\sup_{\mathrm{壳}}G f_R\lesssim_f q(LR)$，故归一费用至多 $C_f q(LR)/q(R)$。
* 盒内 $|x_1|\ge\epsilon R$ 的被删站组成 $A_R$。由行和与 (4) 的尺度界，$\sup_x G f_R(x)\le C_f q(R)$。故费用至多 $C_f q(R)E\operatorname{cap}(A_R)$，由 (1) 趋零。
* 在剩下的薄层 $F=\{|x_1|\le\epsilon R\}\cap Q_{\lfloor LR\rfloor}$ 允许全部站补偿，归一费用至多
$$
                     q(R)^{-1}\sup_{b\ge0,\ \mathrm{supp}\,b\subset F}
                                  [2G(f_R,b)-G(b)].                 \tag{5}
$$

固定 $L$，先沿所取列令 $R\to\infty$ 再令 $\epsilon\downarrow0$，(5) 的迭代上极限至多 $\|\mathcal P f\|_Q^2$。以下给出紧性细节。在实现迭代上极限的对角列上取极大荷 $b_R$。由 $G(b_R)\ge c_L q(R)(\sum b_R)^2$ 与线性项的行和估计，总荷有界。故可令 $\sum_x b_R(x)\delta_{x/R}$ 弱收敛到零面上的非负有限紧支测度 $\mu=\delta_0\otimes\mu_0$。卷积 $Gf_R(x)/q(R)$ 在固定放大盒上趋于 $k*f(x/R)$，误差一致趋零，由位移测度的局部弱收敛和测试平移族的紧性。因此线性项的极限为 $2\int(k*f)\,d\mu$。能量满足
$$
            \liminf_R G(b_R)/q(R)\ \ge\ \int|\widehat\mu|^2d\rho.    \tag{6}
$$
取光滑紧支非负积分一的三维近似单位 $\zeta_\delta$，把 $b_R$ 按其格点化概率权作平移平均。平移不变性和凸性使能量不增。固定 $\delta$，平均荷乘 $R^3$ 在放大坐标下一致趋于 $\zeta_\delta*\mu$，支撑在统一紧集，故下极限至少为 $Q(\zeta_\delta*\mu)$。再令 $\delta\to0$ 用 Fatou 得 (6)。该能量有限，$\widehat\mu=\widehat{\mu_0}(u)$ 在零面子空间，线性项正好为 $2Q(f,\mu)$，可用同一平滑和支配收敛验证。由配方得到 (5) 所述上界。

最后 $L\to\infty$，由 (2)、(4) 得 $P(f)=\|\mathcal P f\|_Q^2$ 于非负 $f$。两式之差是半正定形式，非负测试张成实测试，故
$$
 P(f,h)=Q(\mathcal P f,\mathcal P h),\qquad
 Q(f,h)=Q(\mathcal P f,\mathcal P h)\quad(f,h\text{ 分居两侧}).       \tag{7}
$$

## 三个方向的谱

将 $\rho$ 沿 $u$ 分解为 $\nu(du)\rho_u(dv)$，条件测度为对称概率。令 $c_u(t)=\int e^{-itv}d\rho_u(v)$。在 (7) 中分别取时间 $s>0,-t<0$ 的迹。任意横向测试给出
$$
                         c_u(s+t)=c_u(s)c_u(t)
$$
对 $\nu$ 几乎处处成立。先取有理时间和可数稠密横向测试，再用特征函数连续性。故 $c_u(t)=e^{-\lambda(u)|t|}$，$0\le\lambda<\infty$。没有 $\lambda=0$ 的质量。事实上沿法向平移任意紧支测试的协方差由 (3) 趋零，时间 Cesàro 平均给出 $\{v=0\}$ 上的谱质量为零。于是
$$
 \rho(dv,du)=\frac{\lambda(u)}{\pi(v^2+\lambda(u)^2)}\,dv\,\nu(du)
                              \quad(0<\lambda(u)<\infty).             \tag{8}
$$
立方对称给另外两个坐标相同结论。故 $\rho$ 与三维 Lebesgue 测度等价。具体地，(8) 说明零测集在沿该坐标平移下仍为零测集。三个方向合起来使零测集族在所有平移下不变。与严格正的快速下降密度卷积不改变零测集族，所得密度处处正且有限，因 $\rho$ 温和且非零。

设 $s=d\rho/d^3\xi$。按 (8)，$s^{-1}$ 在每个坐标的几乎每根截线上，都是该坐标平方的一次多项式，系数随其余坐标而定。故几乎处处等于
$$
                  H(\xi)=\sum_{I\subset\{1,2,3\}}a_I\prod_{i\in I}\xi_i^2 .
$$
可用 Fubini 在第一坐标选平方互异的两个好截面，插值出系数，其余坐标分别仍具同一性质，递归即可。$H\ge0$ 由连续性。若 $H(0)>0$，则 $s$ 在原点附近有界，任一非零非负光滑紧支 $g$ 有 $Q(L^{-3}g(\cdot/L))=O_g(L^{-3})$，远频由温和性和快速下降控制。这与 (3) 给出的 $\gtrsim_g L^{-p}$ 矛盾。故 $H(0)=0$，于小球 $H(\xi)\le C|\xi|^2$。于是同一二次型至少 $c_g L^{-1}$，但 (3) 给出 $O_g(L^{-\alpha})$，又矛盾。排除引理证毕。

这里的线性 Markov 性只是反设导致的矛盾步骤，没有断言实际的临界切线为 Markov 场或原核满足反射正性。

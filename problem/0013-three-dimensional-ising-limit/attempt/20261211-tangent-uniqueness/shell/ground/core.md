# 双楔测试对大推进的二次位置型足够

本页用于[倾斜的二次位置首态](tilt.md)。实际切线固定，不假设任何尺度律。采用 05 [双楔 Gaussian](../../../20261211-ising-c4-05/energy/audit.md#同槽正测度的定量版本)、[二次尾 (1)](../../../20261211-ising-c4-05/energy/tail.md)、[强极限 (1)](../../../20261211-ising-c4-05/boost/strong.md)，02 [截锥等式 (1)](../../../20261211-ising-c4-02-entropy/review/orbit.md)、08 [二次增长剖面 (1)–(2)](../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。相关物理输入均保留候选状态。特别使用同一增广网的局域代数、楔和截锥。只在固定测试槽要求二次尾，变化的另一槽可只有二次型上界。

## 规范

用 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，平移相位为 $au+bv-ky$。记 $A=(a+b)/\sqrt2$，$P=(b-a)/\sqrt2$。$J$ 是沿第一水平轴的自伴推进，$U_\epsilon=e^{i\eta J}$，$\epsilon=e^{-\eta}$，坐标 $u,v$ 分别乘 $\epsilon,\epsilon^{-1}$。在非真空谱上有
$$
   \mathcal H=L^2(db\,dk/b;\mathcal K),\quad
   2ab=M^2+k^2,\quad J=-i b\partial_b,\quad Y=i\partial_k,\quad
   Q=b(Y^2+\Lambda^2).
$$
$Q$ 是光面上的抛物线荷。这里 $C=L_{x^2+y^2}$ 表示真面二次位置型，$Q$ 和 $C$ 予以区分。写
$$
    C_\epsilon=\sqrt2\epsilon U_\epsilon C U_\epsilon^*,\qquad
    T=Q+b=b(1+Y^2+\Lambda^2),\qquad
    \mathcal G=\operatorname{Dom}J\cap\operatorname{Dom}\sqrt T .
$$
各自带通常的和图范数。用 $Q_f^{\rm pos}=(D A^{-1/2})^* f (D A^{-1/2})$ 表归一位置算子。核只在去常数空间使用。内积按第二槽线性，$c_\epsilon(\cdot,\cdot)$ 表 $C_\epsilon$ 的型。

## 图核

取右楔 $W$ 内紧局域的有界自伴元，先用小的实光滑紧支 Poincaré 核磨光，保持支撑在楔内。取其真空向量，沿推进用任意正宽度的实 Gaussian 磨光。所得向量的复线性张成记作 $\mathcal D$，可去掉真空分量。它即 05 使用的双楔测试。不同 Gaussian 宽度只改变常数，另一楔表示用同一核沿虚轴移动 $i\pi$。则
$$
       \boxed{\qquad \overline{\mathcal D}^{\,\mathcal G}
                            =\mathcal G .\qquad}                      \tag{1}
$$

记 $V(W)$ 为自伴楔元的真空向量实闭包，$V_c$ 对应剖面 $c(1+y^2)$，$c>0$。由二次增长剖面，
$$
           V_c=e^{icT}V(W),\qquad
           e^{isJ}V_c=V_{c e^s},\qquad
           V_{c'}\subset V_c\quad(c'\ge c).
$$
若 $z$ 来自 $V_c$ 的紧局域光滑自伴元，则
$$
                    c\,\|\sqrt T z\|^2\le\langle z,J z\rangle .     \tag{2}
$$
确实在截锥内 $J-cT$ 为负对数模算子除以 $2\pi$。用 Tomita 半圈保范数和 $-\log x\ge1-x$ 即得。域可用 02 [跨楔域](../../../20261211-ising-c4-02-entropy/review/domain.md)，或先按 05 [二阶矩 (4)](../../../20261211-ising-c4-05/energy/wave.md)取有界剖面再单调送到 $c(1+y^2)$。对有限个紧局域光滑自伴元的实和仍成立。各个支撑可不同，因整份实和的真空向量仍在同一截锥实域。

取任意 $z\in V_c$，以这类实和 $z_j$ 在普通范数中逼近它。可按截锥内小菱形的有界局域元生成、Kaplansky 强星稠密、取自伴部和小群卷积完成。这里对不含于一枚菱形的有限乘积也允许用同一紧支并，小群卷积对整份乘积处理。对实函数 $g\in C_c^\infty([-l,l])$，写 $g* z=\int g(t)e^{itJ}z\,dt$。对 $g*(z_i-z_j)$ 用 $c e^{-l}$ 的 (2)，可先在各固定光滑输入取 Riemann 和，用 $J$ 图收敛和 $\sqrt T$ 下半连续。于是
$$
   \|\sqrt T\,(g*(z_i-z_j))\|^2
             \le c^{-1}e^l\|g\|_1\|g'\|_1\|z_i-z_j\|^2 .
$$
故 $g*z_j\to g*z$ 于 $\mathcal G$。而每一 $g*z_j$ 都在 (1) 的左边，因它仍是右楔紧局域光滑元的真空向量之和，补上越来越窄的 Gaussian 即可。这里用 $e^{itJ}$ 在 $\mathcal G$ 中强连续，图算子范数至多 $C e^{|t|/2}$。若 $z\in V_c\cap\mathcal G$，再用实紧支近似单位即可得到 $z$ 也在左边。

最后说明这些实域的复张成足够。把 $k$ 换到 $Y$ 表示，置 $S=1+Y^2+\Lambda^2$，则 $T=bS$。先取支在 $\log b$ 紧段、关于 $\log b$ 光滑、$S$ 在有界谱段的向量。它们在 $\mathcal G$ 稠密，先截 $S$ 和 $\log b$，再沿 $\log b$ 卷积即可。沿 $\log b$ 用正宽度 Gaussian 磨光得 $w$。此时 $w$ 和右楔 Tomita 算子 $\mathcal S_W=\mathcal J_W e^{-\pi J}$ 作用后的向量都在 $\operatorname{Dom}J\cap\operatorname{Dom}T$。确实 $e^{-\pi J}$ 只须将 Gaussian 核作虚移，仍有任意固定指数权；楔模共轭保持 $T$，由 $\mathcal J_W e^{icT}\mathcal J_W=e^{-icT}$ 及反酉性得出，亦保持 $\operatorname{Dom}J$。因此 $w$ 是两枚 $V(W)$ 向量的复组合，分别为 $(w+\mathcal S_Ww)/2$、$(w-\mathcal S_Ww)/(2i)$，两者在上述共同域。给它们同乘 $e^{icT}$ 后落在 $V_c\cap\mathcal G$。由 $e^{itJ}T e^{-itJ}=e^tT$，在 $c\downarrow0$ 时按 $\mathcal G$ 收敛，因对 $J$ 只多一份 $cT$。最后送 Gaussian 宽度到零，证 (1)。

## 弱极限中的型配对

若 $z_\epsilon\rightharpoonup z$ 且
$$
   \sup_\epsilon\left[\|(1+A)^{1/2} z_\epsilon\|^2
                            +c_\epsilon(z_\epsilon,z_\epsilon)\right]<\infty,
$$
则
$$
 \boxed{\begin{aligned}
       &\|\sqrt Q z\|^2\le\liminf_\epsilon c_\epsilon(z_\epsilon,z_\epsilon),\\
       &\lim_\epsilon c_\epsilon(\psi,z_\epsilon)
                      =\langle\sqrt Q\psi,\sqrt Q z\rangle
                                     \qquad(\psi\in\mathcal D).
 \end{aligned}}                                                     \tag{3}
$$
将 $x^2+y^2$ 先换为连续有界的 $0\le f_N\le x^2+y^2$，在半径 $N$ 内不变，随 $N$ 单调增加至原权。记 $E_\epsilon=b+\epsilon^2 a$。相应的型是
$$
 \langle E_\epsilon^{1/2}\psi,
       U_\epsilon Q^{\rm pos}_{f_N}U_\epsilon^* E_\epsilon^{1/2} z_\epsilon\rangle .
$$
右侧末项弱趋 $b^{1/2}z$，左侧首项强趋 $b^{1/2}\psi$，中间的有界算子按 05 强趋 $G_{f_N(0,\cdot)}$，其平方根亦然。于是有截断时同槽下半连续，异槽收敛。单调收敛及抛物线二阶矩给首式。固定测试槽的二次尾由 05 二次尾 (1) 一致消失，另一槽只用原上盖，两槽 Cauchy 去截断得到次式。

(3) 没有断言变化向量的二次位置矩自身收敛。若由本征方程得到关于 $\psi\in\mathcal D$ 的极限弱方程，在每项对 $\mathcal G$ 连续时才用 (1) 将该方程扩展。全程无须把任意能量光滑向量的二次尾认作已知。

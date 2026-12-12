# 真面的两种梯度可联合闭合

采用 03 的[混合分部积分 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)、[点标记 (1)–(4)](../../20261211-ising-c4-03-even-channel/mark.md)、[曲线稿 (1)–(3)](../../20261211-ising-c4-03-even-channel/curve.md)及[互奇异 (6)](../../20261211-ising-c4-03-even-channel/variance.md)，以及 05 的[法向能量 (1)](../../20261211-ising-c4-05/energy/normal.md)、[相对梯度 (1)–(2)](../../20261211-ising-c4-05/energy/rank.md)、[链式法则](../../20261211-ising-c4-05/energy/chain.md)、t13t 的[通量 (1)–(8)](../../20261211-conformal-locality/choice/comparison/flux.md)及 t13s 的[单面传递](../../20261211-tangent-uniqueness/fk/sharp.md)。各前提均按工作稿使用。无需伸缩协变。

## 记号与陈述

令 $\xi$ 为实际磁切线的一张真面迹，律为 $\pi$。实 Hilbert 空间 $\mathcal H=L^2(\pi)$ 上的正时间传递为 $e^{-tA}$。正高度紧支有界实读数 $F$ 的真面预测为 $u_F$，法向局部通量 $L_f=-\mathcal R_3(f)$，光滑面权 $f$ 取实紧支。按 03 的[两端稿](../../20261211-ising-c4-03-even-channel/plane/chain.md)约定将常数 $a_q$ 并入面积随机测度 $M_q$，故 $E M_q(dy)=a_q\,d^2y$。正参考窗 $H_y=A_1^y$，$D_y H_y=1$。置
$$
        \mathcal K_q=L^2(\pi(d\xi)M_q(\xi,dy)),\qquad q=1,2 .
$$
$M_q$ 在任何紧片上的质量属于 $\mathcal H$。位置与记录的两份联合测度互奇异，由上述互奇异稿的联合测度证明，或用其和测度的可测 Radon–Nikodym 导数在每张面上区分。

在原始面磁窗 $m_j=\xi(g_j)$ 与预测 $v_i=u_{F_i}$ 的联合多项式代数 $\mathcal C$ 上，取
$$
 \boxed{\quad
 d_1 P=\sum_j P_{m_j} g_j(y),\qquad
 d_2 P=\sum_i P_{v_i} D_y F_i,\qquad
 d=(d_1,d_2):\mathcal H\longrightarrow\mathcal K_1\oplus\mathcal K_2 .
 \quad}                                                           \tag{1}
$$
窗取实光滑紧支。若 $P$ 含有未截断的 $m_j$，$d_2P$ 在无穷远的二阶可积性还需要下节的估计。

**结论。** $d$ 在整个联合代数上良定义、稠密定义且可闭。若 $\bar d$ 是闭包，则
$$
 \begin{aligned}
     &\ker\bar d=\mathbb R\,1,\\
     &\operatorname{Dom} A^{1/2}\subset\operatorname{Dom}\bar d,\qquad
       \bar d_1 U=0,\qquad
       \|\bar d_2 U\|_{\mathcal K_2}=\|A^{1/2}U\|_2
                          \quad(U\in\operatorname{Dom}A^{1/2}).
 \end{aligned}                                                     \tag{2}
$$
这里 $\bar d_q$ 指联合闭包的第 $q$ 个分量。单取原始面窗多项式域并闭合 $d_1$，记所得闭算子为 $D^{\rm mag}$。则
$$
 \boxed{\qquad
  \operatorname{Dom}D^{\rm mag}\cap\operatorname{Dom}A^{1/2}
                           =\mathbb R\,1.
 \qquad}                                                          \tag{3}
$$
两个域都在 $\mathcal H$ 稠密。若把 $d_1$ 或 $d_2$ 单独视为整个 $\mathcal C$ 上的算子，则各自都不可闭。

## 二次可积性

在任一固定紧片内，$D_yF_i$ 有确定上界，$M_q$ 的局部质量二次可积，且 $m_j$ 有全部有限阶矩，故由 Cauchy 得局部结论。全局只须处理预测方向。按 [05 链式法则 (2) 及该稿真空配对节](../../20261211-ising-c4-05/energy/chain.md#从真空配对到生成元域)，
$$
       \int |D_y F|^2 M_2(dy)=M^{F,F}(\mathbb R^2)\in\mathcal H.
$$
两边在每个紧片上的相等由[两端稿的参考窗换元](../../20261211-ising-c4-03-even-channel/plane/chain.md#单位)给出，再穷尽即可。再次 Cauchy 便得 (1) 的像在所写空间。

## 分离测试稠密

令 $\mathcal X$ 为所有 $f(y)J(\xi)$ 的实线性张成，$J$ 是只读与 $\operatorname{supp} f$ 距离严格正的面区域的有界函数。则
$$
             \mathcal X\text{ 在 }
           L^2\big(\pi(d\xi)(M_1+M_2)(\xi,dy)\big)\text{ 稠密}.        \tag{4}
$$
先限制 $y$ 在固定紧片。矩形测试稠密，位置边际为面积的固定倍数，故只需逼近 $f(y)\psi(m_1,\ldots,m_n)$，其中 $f$ 光滑紧支，$\psi$ 有界 Lipschitz。确实记录边际对 $\pi$ 绝对连续，光滑紧支面窗的可数子族生成资料，先用有限维条件期望再作有限测度下的连续函数逼近即可。

取宽度 $s$ 的有界重数光滑非负分割 $\chi_j$，用 $O_f(s^{-2})$ 块。每个 $f\chi_j$ 对应的 $\psi$ 中将所有窗在该块的固定倍邻域内切去。这个函数只读离块正距的面。用 $B_j$ 表略大的固定倍片。由 Wick 及面二点的可积上盖，任一被切掉的窗读数 $\Delta m$ 满足 $\|\Delta m\|_4\le C s^{2-\beta}$，其中滑动幂上端 $\beta<3/4$。由曲线稿的二阶核上盖，$\|M_q(B_j)\|_2\le C s^{2-\rho/2}$，某个 $\rho<1$。于是总二阶误差的平方至多
$$
     C s^{-2}s^{2-\rho/2}(s^{2-\beta})^2=o(1).
$$
此处用有界重数或非负分割的 Jensen 不等式。再穷尽位置即得 (4)。证明没有将位置随机测度换为确定面积，尤其未假设两种标记的点态条件律对 $\pi$ 绝对连续。

## 联合闭包

固定 $H=H_0$，在任一紧片上 $D_yH$ 有确定正上下界，由 05 相对梯度在两种正窗间互换及固定倍清洁 Harnack。也可每个小片各取一个中心参考窗，利用 $D_yH_y=1$ 及局部确定 Hölder 模得到正下界。先把 $P$ 作为形式多项式计算。混合分部积分给
$$
 E[J P L_f u_H]
    = E\int f J\,D_yH
              \big[(d_1P)M_1(dy)+(d_2P)M_2(dy)\big].              \tag{5}
$$
若 $P_n\to0$ 于 $\mathcal H$，且两份导数在各自空间趋于 $W_1,W_2$，则左侧趋零，因为 $L_fu_H\in\mathcal H$，而 $J$ 有界。由 (4) 及两联合测度互奇异，右侧极限为零迫使 $D_yH\,W_q=0$ 于每个紧片的相应测度下。用正下界得 $W_1=W_2=0$。常列处理了 $P=0$ 几乎处处时的表示无关性。一般列给联合可闭性。$\mathcal C$ 含磁窗多项式，稠密性由有限维指数矩及这些窗生成真面资料得到。

将 (5) 中的 $H$ 改为任一 $F$、取 $J=1$，可对 $\operatorname{Dom}\bar d$ 取图极限。若 $\bar d U=0$，则 $\langle U,L_f u_F\rangle=0$。以光滑截断趋常数一，按通量稿的远环求和 $L_f u_F\to A u_F$ 于 $\mathcal H$，故 $\langle U,A u_F\rangle=0$。这些 $u_F$ 含 $e^{-tA}v$，$t>0$ 且 $v$ 为有界紧支面柱函数，按 05 链式法则的算子核证明构成 $A$ 的算子核。故 $U\in\ker A$。由[分离混合](../../20261211-tangent-uniqueness/fk/mixing.md)先对有界局部面函数、再按稠密性对整个 $\mathcal H$ 有 $\langle V,e^{-tA}V\rangle\to(EV)^2$，所以 $\ker A=\mathbb R\,1$。常数显然在联合核中。

在 $u_F$ 的线性域上，$\|d_2u_F\|^2=\langle u_F,A u_F\rangle$ 并且 $d_1u_F=0$。由算子核也是型核，取闭包给 (2)。同理原始面窗多项式闭合的域上有 $\bar d_2 U=0$。两者相交必在联合核中，即 (3)。若只闭合一个分量而允许两类多项式，另一个分量所属的原始稠密域已落在它的核中。可闭便强迫此分量在 $\mathcal C$ 恒零，这与非零窗或非平凡预测的严格正能量矛盾。

## 定量缺口

对任意非常数 $U\in\operatorname{Dom}A^{1/2}$，任何原始面窗多项式 $P_j\to U$ 于 $\mathcal H$ 均满足 $\|d_1P_j\|_{\mathcal K_1}\to\infty$。否则有界子列给图的弱极限，与闭线性子空间弱闭及 (3) 矛盾。反向以 $\operatorname{Dom} A^{1/2}$ 逼近非常数 $U\in\operatorname{Dom}D^{\rm mag}$ 也必使物理能量趋无穷。这里没有给出趋近误差和能量下界之间的最优速率。联合梯度与 t13t 的[切向生成元](../../20261211-conformal-locality/choice/comparison/generator.md)作用不同，(2) 没有推出尺度律。

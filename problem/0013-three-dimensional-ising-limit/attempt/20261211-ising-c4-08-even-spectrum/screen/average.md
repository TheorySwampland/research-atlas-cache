# 各向异性的平均态与撤平均

本端 ising-c2-08，Lacia。逐枚题定实际磁切线。记号同[对锥](pair.md)，上游取 t16v [整楔输入 1–2][wedge]、[零旋转与纵向推进 (3)–(4)][sum]、[远锥搬运 (3)–(7)][vac]及其所用的物理网、谱锥和候选前提。这里去掉[整楔输入 3][wedge]中真面全角梯度紧性的要求。适用于原轴两侧，**不在这里估计与原轴垂直的接缝**。

## 输入及结论

写 $z=Z_R$，$\omega(C)=\langle z,Cz\rangle$，$R\ge2$。用右侧写证明，另一侧作镜反。取
$$
      \Gamma_K(L)=\{-u>L,\quad L<v<K(-u),\quad |y|< K(-u)\}.
$$
由严格内菱形生成 $\mathcal G_K(L)$。设

* 两份点型 $P_p^\pm$ 对各自开楔有[整楔稿][wedge]的有界局域元交换，$p=(p_u,p_v,0)$ 在固定紧集。设 $E=1+H$，$H$ 是物理时间能量。对固定 $m$，两型的 $E^{-m}$ 两槽图各自有限，允许随 $R$ 增长。其差的两槽图至多 $CR^{-\nu}$，$\nu>0$。真空腿的负图一致有界，积分给同一真空波 $z=\int T(p)P_p^\pm\Omega\,dp$。这里及下文可用一份紧支固定测度，所需上盖按其全变差可积。
* $z$ 有共同 $E^{m+1}$ 图。纵向推进 $U_s$、保持 $v$ 轴的零旋转 $V_\theta$ 满足
$$
        \|(U_s-1)z\|+\|(V_\theta-1)z\|\le C(|s|+|\theta|),
                   \qquad |s|,|\theta|\le1 .
$$
* 用到全部距离时，另取[可和推进 (9)][sum]的整源多项式界和软槽界，以及整源的有余量交换。若只估计至固定多项式距离，可按下文改用独立的终端输入。

则有 $c>0$ 使
$$
 \boxed{\quad
   \sup_{\substack{C\in\mathcal G_K(L)\\\|C\|\le1}}
       |\omega(C)-\|z\|^2\omega_0(C)|
          \le C_0 L^{-c},\qquad 2\le L,\quad 1\le K\le L^{1/32}.
 \quad}                                                              \tag{1}
$$
因而[对锥 (1)](pair.md)仍按其原开度成立。该页扩大后的 $K'$ 对大 $L$ 至多 $(L')^{1/32}$。本页不需要静止自旋的共同截断。

## 两根轴分别磨光

固定非负实光滑概率窗，支在 $[-1,1]$。分别沿 $u,v$ 平移卷积，按宽度 $h,d$ 缩放，记所得收缩为 $C[h,d]$。横向若须磨光，可最后撤去任意小的额外横向卷积。以下所付图阶只微分物理时间，比较 $\tau_p$ 时 $p_y=0$。

先记一份保留磨光的单步估计。只要磨光支撑仍在相应开楔内，且 $\min(h,d)\ge l\ge2$，则
$$
     |\omega(\alpha_s C[h,d])-\omega(C[h,d])|
                 \le C (l^{-1}+R^{-\nu})^{c_1},\qquad |s|\le1 .    \tag{2}
$$
这里 $\alpha_s=\operatorname{Ad}U_s$，推进使 $v$ 乘 $e^s$。卷积中心的平移不花费。事实上[整楔 (2)、(4)–(7)][wedge]原样适用。在快度 $t$，卷积核的 $j$ 阶物理时间导数的一次范数至多 $C_j(e^{|t|}/l)^j$，固定 $p$ 的平移差再花 $Ce^{|t|}/l$。据此在点型条带的两边交换，得到与[整楔 (4)][wedge]相同的实主项与 $O((l^{-1}+R^{-\nu}) e^{C|t|})$ 余项。条带去竖边用 $e^{-(w-s_0)^2}$。实段主项的连续模来自 $U_t z$，故由条带内虚部小量及两边的短段平均得 (2)。不执行该稿 (3) 的撤磨光。先取自伴元，最后取实虚部。并用[向量半圈 (4)][tomita]中的强星逼近。若再加任意概率平均，使每份平移均满足楔支撑条件，(2) 仍成立。

令
$$
 B=L^{19/20},\quad M=L^{1/20},\quad
 d_L=L^{39/40},\qquad
               L^{1/4}\le h\le L/100,\quad d_L/8\le d\le 4d_L .
$$
下文只需 $L$ 大。设 $L\le R$。对 $\widetilde C=C[h,d]$，或再沿 $v$ 平移 $\lambda$，$-L/8\le\lambda\le 4L$，从零推进至 $-\log B$，有
$$
      |\omega(\alpha_{-\log B}\widetilde C)-\omega(\widetilde C)|
                                             \le C L^{-c_2}.        \tag{3}
$$
在每个中间负快度，$u$ 宽度只增，$v$ 宽度至少 $d/B\ge L^{1/40}/8$。整个支撑仍在开楔内。最多 $1+\log B$ 步使用 (2)，损失可吸收进严格正幂。这里不要求第一份宽度与第二份一起缩小。

在终点用[远锥搬运 (3)–(6)][vac]。推进前略放宽为 $\Gamma_{C_1 K}(c_0 L)$，固定 $C_1,c_0$。推进后 $r=-u\ge c_0 B L$，$v/r\le C_1 K/B^2$，$|y|/r\le C_1 K/B$。取该稿的 $n=\lfloor L^{1/3}\rfloor$、$\theta_i=iL^{-1/10}/n$，仍有 $K/B=o(L^{-13/15})$，故所有降频副本按该稿的证明类空分离。所谓降频副本是沿 $v$ 的降频核及其 $V_{\theta_i}$ 共轭。只用 $V_\theta z$ 的共同模和能量图。因 $|\lambda|/B\le4M$，可在推进后平移这段距离，代价 $C L^{-c_3}$。还原 (3) 得
$$
    |\omega(\tau_{\lambda e_v} C[h,d])-\omega(C[h,d])|
                \le C L^{-c_4},\qquad -L/8\le\lambda\le4L .         \tag{4}
$$
这里 $e_v$ 是 $v$ 坐标方向。若 $C$ 已经沿 $v$ 作另一份宽度 $\le4d_L$ 的卷积，单独取每一平移使用上述证明仍成立，常数不变。

## 推进一层后重设宽度

取 $C_0=C$，$L_j=2^jL$，$h_j=2^jL^{1/4}$。作
$$
       C_{j+1}=\alpha_{-\log 2}\tau_{3L_j e_v}C_j .
$$
如[远锥搬运 (7)][vac]所用，$C_j\in\mathcal G_K(L_j)$。$h_j/L_j=L^{-3/4}$，故所有层上 $L_j^{1/4}\le h_j\le L_j/100$。若 $L_j\le R$，则
$$
  \left|\omega(C_{j+1}[h_{j+1},d_{L_{j+1}}])
                     -\omega(C_j[h_j,d_{L_j}])\right|
                                             \le C L_j^{-c_5}.      \tag{5}
$$
为避免下一层可能跨过 $R$，在当前层就先把 $d_{L_j}$ 改成 $2 d_{2L_j}<4d_{L_j}$。把两枚不同宽度的 $v$ 窗各卷一次，与单卷的两端之差都由 (4) 支付，因每枚窗内的位移绝对值小于 $L_j/8$。再用 (4) 作 $3L_j$ 平移，并用 (2) 作固定负推进。此时 $u$ 宽度翻倍，$v$ 宽度恰为 $d_{2L_j}$，证 (5)。

停止在第一层 $L_j>R^{40}$。这里将式 (3) 至 (5) 所用的 $L\le R$ 或 $L_j\le R$ 放宽到 $L\le R^{40}$ 或 $L_j\le R^{40}$，统一用 $R^{-\nu}\le L_j^{-\nu/40}$，只改固定正幂。终端磨光算子支在 $\Gamma_{C_1 K}(c_0 L_j)$，放宽后的开度仍小于 $(c_0 L_j)^{1/24}$。终端及其后每个翻倍层，在[远锥搬运][vac]所用的全部中间快度，最小楔余量至少 $(c_0 L_j)^{1/20}$ 的固定倍，已大于 $R$，有界的小参数区间可增常数。故只用[单锥负幂 (2)–(6)][power]的大距离段和该稿末尾的开度核验，即以整源交换、软槽中线和有限次 Laurent 项得到足够的推进误差。此后直接按[远锥搬运 (3)–(7)][vac]及其后的几何求和，得终端的真空距离幂界。这里没有在中间快度引用依赖全角梯度的小距离估计。由 (5) 几何求和得
$$
   \sup_{\substack{C\in\mathcal G_K(L)\\\|C\|\le1}}
      |\omega(C[L^{1/4},d_L])-\|z\|^2\omega_0(C)|
                                          \le C L^{-c_6}.           \tag{6}
$$
有独立终端估计时，只须推进到相应层。对任何固定 $A$，若几何论证能在 $R^A$ 至 $2R^A$ 上给 (6) 所需的终端幂界，其中 $h/L_j$ 允许为任意小于 $1/100$ 的上述值，则至该层之前以 $\nu/A$ 替换 $\nu$ 即可。

## 从平均态返回原态

给出一般的撤平均办法。记 $\mathcal M=\mathcal G_{4K}(L/2)$。若支持在 $|p_u|,|p_v|\le d=o(L)$、$p_y=0$ 上的平移概率平均满足
$$
       \left\|\int \omega\circ\tau_p\,d\lambda(p)
                         -\|z\|^2\omega_0\right\|_{\mathcal M_*}
                    \le\epsilon ,
$$
则
$$
  \boxed{\quad
       \|\omega-\|z\|^2\omega_0\|_{\mathcal G_K(L)_*}
                              \le C(\sqrt\epsilon+d/L).
  \quad}                                                            \tag{7}
$$
可先用有限概率和 $(a_i,p_i)$ 代替积分。由 $p\mapsto T(-p)z$ 的普通范数连续性，误差在整个单位球上一致趋零。对向量列 $\zeta=(\sqrt{a_i}T(-p_i)z)_i$ 使用[交换子收缩 (1)][motion]的证明，把目标表示换成对角放大。得到 $V_i\in\mathcal M'$，
$$
   \sum_i V_i^*V_i\le\|z\|^2,\qquad
      \sum_i\|\sqrt{a_i}T(-p_i)z-V_i\Omega\|^2\le\epsilon .
$$
这里用 Hermitian 态差的正部作额外循环表示，并从 $\|z\| B\Omega$ 及该表示中 $B$ 的循环向量像映至对角 $B\zeta$。故对 $C\in\mathcal G_K(L)$ 单位球，写 $X_i=V_i^*V_i$，有
$$
    \omega(C)
       =\sum_i\omega_0(X_i\,\tau_{-p_i}C)+O(\sqrt\epsilon),
       \qquad
    \sum_i\omega_0(X_i C)=\|z\|^2\omega_0(C)+O(\sqrt\epsilon+\epsilon).
$$
第一式中平移号来自 $\langle T(-p_i)z,\tau_{-p_i}(C)T(-p_i)z\rangle=\omega(C)$。还须在真空期望中同时撤去不同的 $p_i$。

对任意 $X\in\mathcal M'$，函数 $F_X(p)=\omega_0(X\tau_p C)$ 在 $|p_u|,|p_v|<c L$ 内有 Taylor 级数，其次数 $k$ 的每一系数绝对值至多 $C_2(C_2/L)^k\|X\|$，并线性依赖 $X$。确实可先令 $C$ 平移光滑，略留几何余量。对 $p=t(1,\lambda,0)$、$0\le\lambda\le1$，在 $|t|<c_1 L$ 内有 $\tau_p C\in\mathcal M$。上半盘用 $X$ 在左的真空谱延拓，下半盘用其在右的谱延拓，两份实边一致。因此沿此方向的 $k$ 次 Taylor 系数至多 $\|X\|(c_1 L)^{-k}$。它是 $\lambda$ 的至多 $k$ 次多项式。以 $[0,1]$ 上 $k+1$ 个等距结点插值，系数至多再付 $C_3^k$，因为 $k^k\sum_{i=0}^k2^k/(i!(k-i)!)\le(4e)^k$。在邻近的每个实中心也有同一导数上盖，故多元 Taylor 余项在较小盒内趋零。一般 $C$ 可在最后强星逼近。

对次数 $k\ge1$ 的单项式，先把不同的系数权并进 $X$。因 $X_i\ge0$，
$$
      \left\|\sum_i(-p_{i,u})^l(-p_{i,v})^{k-l}X_i\right\|
                                        \le d^k\|z\|^2 .
$$
故总和代价为 $O(d/L)$，不乘离散点数。由此得 (7)。以 (6) 在 $L/2$ 处应用 (7) 即得 (1)。为容纳开度的固定放大，(3) 后的几何在初始 $K\le L^{1/28}$ 仍成立，且终端有 $1/24$ 的余量。

## 适用范围

对 $K=R$ 调制频率、任意固定 $D>1$ 的磁预解 $J[(D+m^2/R^2)^{-1}]$，取 t16w [固定极点稿][pole]中的窄窗中心由 $1$ 改为 $D$，原有分母下界只会增大。需保持同一组固定阶图输入。若还要扣去实磁倍数及除以纪录残差，须在新归一化下核实点型差、共用真空腿和整源软槽。上述推论不会把一份未归一化的 $O(R^{-\nu})$ 自动搬到任意小残差上。单锥和[对锥](pair.md)均在**同一轴**工作，与 t16x [角平均 (1)–(7)][fan]相接仍须单独排除高角扩散。

[wedge]: ../../20261211-tangent-uniqueness/harnack/rotation/wedge.md
[sum]: ../../20261211-tangent-uniqueness/harnack/rotation/summable.md
[tomita]: ../../20261211-tangent-uniqueness/harnack/rotation/tomita.md
[vac]: ../../20261211-tangent-uniqueness/harnack/rotation/vacuum.md
[power]: ../../20261211-tangent-uniqueness/harnack/rotation/power.md
[motion]: ../../20261211-tangent-uniqueness/harnack/rotation/motion.md
[pole]: ../../20261211-conformal-locality/light/pole.md
[fan]: ../../20261211-ising-kac-fold/modular/fan.md

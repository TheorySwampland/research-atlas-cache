# 固定比例的相位和位置概率

沿用[尺度和压缩](scale.md)。本节输入为秩 $p$ 的环境态 $\rho$，含九个完整 Hermitian 位置及原相对费米模块，平均 $H_{p,m}^{\rm amb}$ 能量至多 $C_0 p^2$。此处及本系列在明确写出全部迹方向时，环境算符含这些中心振子的能量。附加独立 $p\times q$ 复变量 $Z=Z_2$，波函数为 $\varphi(Z)\propto\exp(-p\|Z\|_2^2/2)$，故其模平方为[前文式 (7)](scale.md)的分布。它以后占用目标前三个矩阵中一个真实的跨块法向坐标。$Z$ 上尚未施加右侧 $U(q)$ 约束，左侧 $U(p)$ 按 $Z\mapsto gZ$ 作用。始终保留这个变量。

## 相位

用 [不变相位](../invariant-phase.md)的记号，$P_i$ 是后六个矩阵 $Y_i$ 的实际动量。只对这六个变量作 Fourier 变换。置
$$
 V=[B P_1 A,\ldots,B P_6 A],\qquad
 H_\varepsilon(V)=\sqrt{V^*V+\varepsilon^2 I}-\varepsilon I,\qquad
 \varepsilon=p/t .
$$
与之前不同，现对 $H_\varepsilon$ 的 36 个块逐个作用 $T\mapsto J_Z T J_Z^*$。记整个输出为 $\mathscr M(X,P,Z)$。用所在有限维实化 HS 空间的标准高斯 $\xi$，乘以酉相位
$$
 \exp(\mathrm i S_\xi),\qquad
 S_\xi=(t/\sqrt p)\langle \xi,\mathscr M\rangle_{\mathbb R},
\tag{1}
$$
再对 $\xi$ 作概率平均，输出为 $\sigma$。新收缩满足 $J_{gZ}(g Xg^*)=J_Z(X) g^*$，所以每个相位与**联合** $U(p)$ 对易，保持联合 Casimir 分布。初始 $\varphi$ 左不变，故该分布是原 $\rho$ 的分布。$S(\sigma)\ge S(\rho)$。

下面的各式以算符作用于纯化后的输入并对 $\xi$ 取期望解释，$\|\cdot\|_{L^2}$ 包括所有坐标及内部 Hilbert 范数。右侧的 $o_p(1)$ 在每个固定小比例下趋零。使用相位后的波函数记作 $f$，相位前（含附加高斯）记作 $f_0$。固定 $X,Z$ 后相位是 $P$ 的酉乘子，所以 $(X,Z)$ 的联合分布始终是原 $X$ 边缘乘独立高斯。

## 各方向能量界

有
$$
 \operatorname{Tr}\sigma H_{p,m}^{\rm amb}\le
       \operatorname{Tr}\rho H_{p,m}^{\rm amb}
       +p^2 [O(t+t^2s^{294})+o_p(1)] .
\tag{2}
$$
左侧只计原九个 $p$ 块。另有以下为后续轨道动能保留的估计，$e_\alpha$ 为 $p\times q$ 复矩阵的实正交基，$\partial_{Z;U}$ 表示沿 $U$ 的平直微分，
$$
\begin{aligned}
 \mathbb E_\xi\sum_\alpha\big(
 \|\partial_{Z;e_\alpha} f\|_{L^2}^2+
 \|\partial_{Z;X_2 e_\alpha} f\|_{L^2}^2\big)
 &\le p^3[O(b+s^2t^2)+o_p(1)],\\
 \mathbb E_\xi\sum_{\alpha}
 \|\partial_{Z;Z T_\alpha} f\|_{L^2}^2
 &\le p^3[O(t^2)+o_p(1)] .
\end{aligned}
\tag{3}
$$
第二行的 $T_\alpha$ 是 $\mathfrak u(q)$ 的反 Hermitian 实正交基，表示右侧群轨道。第一行只含 $X_2$，不是任意位置矩阵，这正是 $S_2$ 所在的方向。

为检查 (2) 和 (3)，在固定的 $X,P$ 上对 $Z$ 积分。在 $B$ 和其导数均为零时相位及其一阶微分均为零。在活动区 $\|J_Z\|\le C$ 除去概率 $e^{-c_\theta p}$ 的坏集。每个导数的粗界可用 $\|Z\|/\sqrt b$ 和各因子的原微分界，在坏集上只多依赖 $\theta$ 的固定常数与 $\|Z\|$ 的固定幂，故平均后可纳入 $o_p(1)$。由[压缩估计 (10)](scale.md)及 $A,B$ 的平方和界，
$$
\begin{aligned}
 \mathbb E_Z \sum_\alpha\|\partial_{X^\alpha}\mathscr M\|_2^2
 &\le (C p s^{294}+o_p(p)) |P|^2,\\
 \mathbb E_Z \sum_\alpha\big(
 \|\partial_{Z;e_\alpha}\mathscr M\|_2^2+
 \|\partial_{Z;X_2 e_\alpha}\mathscr M\|_2^2\big)
 &\le (C p s^2+o_p(p)) |P|^2 .
\end{aligned}
\tag{4}
$$
第二行不插入 $X_2$ 时可去 $s^2$。若方向改成 $ZT_\alpha$，在每个 $Z$ 处按基展开至多额外乘 $\|Z\|^2$，仍适用无 $s^2$ 版本。这里 $H_\varepsilon(V)$ 不依赖 $Z$，所以前述独立性条件成立。高斯相位导数的平方和再乘 $t^2/p$。结合 $\langle |P|^2\rangle=O(p^3)$ 得 (3) 中非高斯导数的部分。原始高斯的右群导数为零，平直梯度平方均值为 $O(p^2q)$，插入 $X_2$ 后为 $O(p q\langle\operatorname{Tr}X_2^2\rangle)=O(p^2 q)$。这证明 (3)，也给出了 (2) 中前三个动能的估计。

其余能量按[不变相位的 Hessian 论证](../invariant-phase.md)逐项应用。在 $J_Z$ 有界的好集上，$P$ 梯度位移 $\nabla_P S_\xi$ 的各 Hermitian 矩阵算符范数二、四阶高斯矩为 $O(t^2),O(t^4)$，二阶色收缩矩阵的平方均值为 $O(pt^4)$。在坏集上，上述界只需乘 $1+\|J_Z\|^8$ 的常数倍。所有归一化前的 $Y$ 梯度、位置矩、对易子平方和是在 $f_0$ 上测量，与 $Z$ 独立。坏集仅通过 $X,Z$ 选定，故固定 $X$ 的一致尾界足够。混合表象势能的证明用 $X$ 的乘法、$Y$ 的微分，不需为这一步微分 $X$ 的好集。由此得 (2)、$\langle |C|^2\rangle_\sigma\le C p$。具体地，$\operatorname{Tr}\sigma$ 表示对密度积分，$O(p)$ 位置界包括九个方向。另可将 (3) 的每项左侧乘固定幂的 $\|Z\|$ 作权，结论只改常数。对 $\nabla_C f$ 亦可用此加权版本，因 $Y$ 动能在混合表象下不变。

## 固定尺度下的谱隙

令 $g$ 为[两组共轭平均](../phase-volume.md)的谱隙。声称
$$
 \Pr_\sigma\{g<s^{-346}\}=O(s^{-1/10})+o_p(1).
\tag{5}
$$
本节不对一般矩阵元作独立性假定。要点是以概率网代替按 $p$ 的幂细分的小球网。

先排除前三坐标的坏集、$|X|>\sqrt p\,s^{1/20}$、$|Y|>\sqrt p\,s^{1/20}$ 及[压缩的坏集 (8)](scale.md)。后两项分别由 (2) 的位置结论和 $(X,Z)$ 边缘不变保证。其余条件化与[相位小球证明](../phase-volume.md)相同。以 $E=\ker B$，$P_B=\operatorname{ran}B$，固定 $X,Z$ 和所有 $E Y_i E$。再在尚未条件化的动量变量上作一次总动量球 $|P|\le s^{1/20}p^{3/2}$ 截断，恢复时平方误差 $O(s^{-1/10})$，不按网点重复截断。选
$$
 G=E\cap\ker(A-I)\cap
 \mathbf1_{[0,s^2]}\!\left(\sum_i(E Y_i E)^2\right)\mathbb C^p .
$$
由[尺度文 (6)](scale.md)及位置球，$g_0=\dim G\ge0.99p$（充分大 $s$）。有 $\|P_G Y_i E\|\le s$。以下 $P_G$ 表示向 $G$ 的正交投影。

若 $g<s^{-346}$，则在[分层选择](../defect-noise.md#复核改进只损失一个对数)的证明中用 $h=s^{-16},\tau=s^{-72}$ 和 $K=\lceil p/s\rceil$。过大层的加权质量为 $O(K/p+\sqrt g/h)=o_s(1)$，无需乘 $\log p$。因 $s^{-346}\ll\tau$，该引理的 $0.92$、$0.90$ 两个常数仍可用（最初的无迹界为 $0.93$，标量误差趋零）。于是存在 $1\le k\le4K$、$k\le k'\le1.01k$，有[相位小球式 (2)](../phase-volume.md)中的约束
$$
 \sum_{j=1}^6 P_GY_j P_B M_{ji}
    =W A_i-P_G Y_i E V_E+D_i',
 \qquad \|D_i'\|_2\le C s\sqrt k\,s^{-173}
         = C \sqrt k\,t/s^2 .
\tag{6}
$$
矩阵 $M$ 为六行六列块，$M_{ji}: \mathbb C^k\to P_B$，$A_i:\mathbb C^k\to\mathbb C^{k'}$，$V_E:\mathbb C^k\to E$，$W:\mathbb C^{k'}\to G$。$\sum\|A_i\|_2^2+\|M\|_2^2\le C k$，$\|W\|_2^2\le p+|Y|^2$，且 $(I_6\otimes B)M$ 至少有 $2.20k$ 个奇异值不小于 $1/20$。这些结论只用层选的单位间隔和 $\|P_GY_i E\|$ 的估计。

### 第一处概率网

不对 $V_E,W$ 取网。将 $M,A_i$ 视为一个复向量，维数 $m_1\le C Kk$。用方差 $1/K$ 的独立圆复高斯作先验。在给定一个满足 (6) 的中心时，先考察以该中心为均值、方差 $v=t^2/(p s^4)$ 的扰动。新增数据的 HS 平方期望为 $m_1 v$。在 (6) 左右两侧所造成的平方误差之和的期望至多
$$
 C k v (|Y|^2+\|W\|_2^2)\le C k t^2 s^{-4+1/10}.
$$
因此以至少 $1/2$ 的概率，方程的 HS 容差可放为 $C\sqrt k\, t/s$，且保持至少 $2.18k$ 个奇异值不小于 $1/40$、参数 HS 平方至多 $C'k$。在这一集合上先验密度除以扰动密度至少
$(Kv)^{m_1}\exp(-C'Kk)$。故对于存在可行中心的任意事件，可以把其指标上界为
$$
 \exp(C Kk\log s)
$$
乘以先验下满足放宽约束的概率。若 $k'$ 在允许范围变化，可在每个 $k'$ 上分别使用。该比较是逐个实际位置成立的，无需选择依赖波函数的网。

对每个固定的先验样本，仍按[相位小球](../phase-volume.md)将 $W,V_E$ 对应的复线性空间除去，对好右奇异方向取交，得到复维至少 $0.1pk$ 的测试空间。实维记为 $D_*$。线性映射 $\mathcal T$ 与对偶的下界 (3) 只把 $1/40$ 改成 $1/80$。不需要先验样本的算符范数上界，只需下奇异值界。

### 第二处概率网

已固定 $X,Z$ 并在 (9) 的好集，故 $\mathscr M$ 两点差的范数至多 $u$ 时，平滑右绝对值的两点差范数至多 $Cu$。设 $z$ 为指向测试空间的 Fourier 变量，$V=V(P)$，$V'=V(P+\mathcal T^*z)$。沿用[相位小球式 (4)](../phase-volume.md)的左侧投影 $P_0$，有 $\operatorname{rank}P_0\le36k$、$P_0(V'-V)=V'-V$。给定 $u$，存在从 $P_B$ 到 $P_0$ 的收缩 $C_1$ 使
$$
 \|P_0 V'-C_1 V\|_2\le C(u+\varepsilon\sqrt k).
$$
对该收缩取方差 $1/K$ 的圆高斯先验，复维至多 $36 C Kk$。在中心加方差 $1/p$ 的独立扰动，HS 平方增量期望为 $O(k)$，乘 $V$ 后的平方误差期望至多
$$
 C k |P|^2/p\le C k p^2 s^{1/10}\le C k\varepsilon^2 .
$$
用与第一处相同的密度比较，子水平集指标至多是 $\exp(C Kk\log s)$ 乘先验下满足放大常数容差的概率。此时不再要求扰动后的样本是收缩，因固定样本后的直径界只用对偶下界。Fubini 积分即得与[相位小球式 (5)](../phase-volume.md)相同的体积界，网代价改为 $\exp(C Kk\log s)$。

### 恢复概率

对条件波函数用相同的特征函数和层积分，分布密度至多是条件质量乘
$\exp(C Kk\log s)(C\sqrt p/t)^{D_*}$。乘第一处的半径 $C\sqrt k\,t/s$ 的球体积并计两处网，得
$$
 \exp(C Kk\log s)(C'/s)^{D_*}.
$$
$K/p=O(1/s)$ 且 $D_*\ge0.2 p k$，故对足够大的固定 $s$，求和 $k,k'$ 后仍指数小于一。积分回去并恢复截断即得 (5)。条件化只涉及不被相位微分的变量，尤其 $Z$ 是实在的额外坐标，不是对 $X$ 独立性作事后假设。

## 好分支

用 $g(X,Y)$ 在 $[s^{-346}/2,s^{-346}]$ 上做[两支 IMS](../mixing-frame.md)。之后保留好支并归一化，记为 $\sigma_g$。保留质量 $1-\delta_0\ge1-O(s^{-1/10})-o_p(1)$。未归一化两支梯度平方和的增量 $O_s(1)$，好支单独归一化后至多为原值加这笔增量再除以 $1-\delta_0$。$\|Z\|$ 加权梯度也有此界，因为未选支时 $Z$ 的原高斯边缘不变，IMS 标量梯度一致有界。左侧 $U(p)$ 的 Casimir 期望至多为输入值除以保留概率。

这里丢失的熵为 $o_\theta(p^2)+o_p(p^2)$，其中 $o_\theta$ 指先取秩上极限后再令 $\theta\downarrow0$。证明如下。支标签直和的熵至少是原熵。坏支质量 $\delta_0=O(s^{-1/10})+o_p(1)$，它在完整内部振子、$Z$ 振子及费米空间上的未归一化粒子数期望至多 $C p^2+O_s(1)$，由两支正的二阶型和 (2)、(3) 得到。若 $\delta_0>0$，以均匀单模占据数上界 $C/\delta_0$ 的独立振子及费米最大混态比较，坏支未归一化熵至多 $C p^2\delta_0\log(e/\delta_0)-\delta_0\log\delta_0+o_p(p^2)$，趋于所需量级。好支再归一化只需计入二元熵。原 $p$ 块正能量（或加固定 $C_m p^2$ 后为正）在 IMS 后的平均超额与归一化代价均为 $o_\theta(p^2)+o_p(p^2)$。式 (3) 中的 $Z$ 导数不作用于选择乘子，故照用。

实际法向嵌入只使用平直的 $Z$ 导数界和好支 $(X,Z)$ 分布的高斯支配。式 (3) 的加权与右侧群导数界可独立使用。

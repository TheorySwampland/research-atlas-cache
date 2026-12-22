# 固定剂量下，哪些尺度能把两枚辅助自旋的传输压到高斯值以下

在有限零场自由宿主 $H\subset\mathbb Z^3$ 放两枚光滑非负体窗 $X,Y$，各自格点权和为一，直径和间距与 $R$ 成固定比。令 $F=X+Y, G=\langle XY\rangle_H, V=\langle F^2\rangle_\infty, d=-\kappa_{4,\infty}(F)/V^2$。在两窗分别加一枚自由自旋，窗内各站与之耦合 $t f_x$ 或 $t k_y$。取 $a=t\sqrt V$，记
\[
 \theta=t^2G,\qquad
 K=\operatorname{atanh}\langle u v\rangle_{\rm 双星},\qquad
 m=\langle Y\rangle_{H,tX}.
\]
在同协方差的高斯场中，终端恰有 $K=tm=\theta$。原铁磁模型则逐个有限图满足
\[
   0\le\Gamma(t)\le K\le tm\le \theta,
   \qquad d\ge {24\over a^4}(\theta-K)
            \ge {24\over a^4}(\theta-tm).                              \tag{1}
\]
这里 $\Gamma(t)=\log[\langle e^{tF}\rangle_H/(\langle e^{tX}\rangle_H\langle e^{tY}\rangle_H)]$。第一项比较用两个独立副本的同号域、分歧域的负相关。第二项是在左窗取 $\pm tX$ 时，对右窗共同底场由零积分至 $tY$，每一步应用 Ding–Song–Sun 的磁化差比较。最后一项是 GHS。未加场的全格负四阶上盖有限宿主的同窗负四阶。各步均使用原体方差；以有限盒方差替代时须保留方差比平方。[复本证明与零场二点矩阵界](soft-star-comparison.md) · [单侧场及磁根](one-sided-star-response.md) · [原零点四阶界](two-block-current.md)

在磁腿良好的无界尺度，只须证明某个固定 $a>0$ 有 $\limsup(\theta-K)>0$。其中 $K$ 是普通铁磁图中两端号二点的反双曲正切，该二点等于软星 FK 的两端相连概率。任何为方便消元而作的**正向增键**都给 $K$ 的上盖，式 (1) 中的 $G,V$ 始终在修改前读取。保住严格差额的增强图可直接回传到原场。这个方向也能只研究单侧真实场，若 $G/V\ge c>0$ 且 $m/(tG)\le1-\delta$，就足以排除高斯。单侧混合响应的正谱形式已有更强系数；这里只用来定位需支付的物理费用。[已有混合源 MR2–MR4](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

## 一条可把细层费用加完的正调节轨迹

把右窗逐站接独立自由叶号，单叶迹是与实体自旋无关的常数。左窗先接成一枚软星，固定它为正或任其自由时，对下面的偶观测等价。按给定的空间块树，自底向上把孩子号同铁磁无穷键接好，准确收缩，再把幸存号及其原站耦合交给父层。每个阶段要保存左源存在与否两份模型，包括各自的归一。之前合并出来的胞 $Q$ 仍通过 $tY_Q$ 与那一整个实体磁窗相互作用。若顶层只收到幸存端口，略掉早期合并会改变 $Y_Q$。若另给顶层访问全部微观叶号的权限，一次认同也能重建相同终点。式 (1) 本身可直接计算；逐层操作这里证明的是把大量真实端口压到固定数目时，总共改动了多少偶费用。多层调节是否对原格的正余量不可替代，仍需在原格上证明。[逐次合并的非负精确费用](soft-star-transport.md)

在任一层分割 $\mathcal P$ 停住，写 $W_{\mathcal P}=\prod_{Q\in\mathcal P}\cosh(tY_Q)$。至这一刻所有细层的累计交叉费用**准确**是
\[
 D_{\mathcal P}=\log{\langle e^{tX}W_{\mathcal P}\rangle_H\over
                 \langle e^{tX}\rangle_H\langle W_{\mathcal P}\rangle_H}.
\]
剩下的层还能只用幸存符号读取。令 $p_+,p_0$ 分别为带左源 $tX$、无左源时，所有幸存右号均为正的概率。固定这些号后右窗场正好是 $tY$，于是
\[
                   \Gamma(t)=D_{\mathcal P}+\log(p_+/p_0).            \tag{2}
\]
两份模型的幸存作用可由原图分别取迹或按上述顺序继承；式 (2) 需要的是这两份实际作用。它也可以从分配在多个胞的源符号逐次合并到一个公共符号、再选正号得到。

细层全部合并的费用有与层数无关的上盖。令 $C_{ij}=\langle Y_iY_j\rangle_H, b_i=\langle XY_i\rangle_H$，
$L=\max_{x\in\operatorname{supp}F}\langle\sigma_x F\rangle_H$，$w_i$ 是右胞权和，$w_*=\max_i w_i$。前述矩阵估计连同 $\sum_j C_{ij}\le Lw_i, b_i\le Lw_i$ 给
\[
 0\le D_{\mathcal P}\le
 {t^4\over2}\|(I-t^2 C)^{-1} b\|_2^2
 \le { (t^2L)^2\over 2(1-t^2 Lw_*)^2}\sum_i w_i^2
 \quad(t^2Lw_*<1).                                                    \tag{3}
\]
这里第一步只要求 $t^2\|C\|<1$。每加一枚独立胞星，偶费用由上一步的真实零场模型给 $\log\cosh(t^2\langle XY_i\rangle_{i-1})$ 上盖；Lebowitz 微分不等式控制所有先前正调节引起的磁腿增幅。用这个次序来估 (2) 中同一个配分比，无须对两个不同终点作误差抵扣。

固定形状下，$L\le C\chi_{CR}/R^3\le C'V$。第一步只用每站窗权 $O(R^{-3})$ 及正二点；全格体窗方差比较和滑动红外给第二步。因此在固定 $a$ 时，一个边长至多 $s$ 的小胞有 $w_i\le C(s/R)^3$，$\sum_i w_i=1$，结论为
\[
                    0\le D_{\mathcal P}\le C_{a,f}(s/R)^3            \tag{4}
\]
只要 $s/R$ 足够小。无须假定临界指数，也无须每一层分别给一个与层数相乘的误差。在固定的宏观网格精度，$p_+,p_0$ 只涉及有限多个真实胞号。任何一列尺度若有 $\theta-\log(p_+/p_0)>C_{a,f}(s/R)^3+\delta$，便直接推出原场非高斯。式 (3) 的原二点上盖可取代 (4) 的形状常数。即使细层费用为零，顶层仍可能取尽高斯值；独立二联体给逐层精确例子。[同方差单位在三维体窗的比较](twin-window-measurement.md) · [高斯饱和例](soft-star-comparison.md)

## 单侧场的费用集中在哪些实体簇

在无场自由 FK 图上写 $x_C,y_C$ 为簇的两种非负窗质量，$B=\sum_C x_Cy_C$，故 $E B=G$。给左窗施普通场 $tX$ 后，物理 FK 边的边际准确乘 $W/EW$，其中 $W=\prod_C\cosh(tx_C)$。用 $E_t$ 表示这份物理边际，给定物理图后右窗磁化正好是 $\sum_C y_C\tanh(tx_C)$。由此
\[
 \theta-tm = L_t-P_t,\quad
 L_t=E_t\sum_C t y_C[tx_C-\tanh(tx_C)],\quad
 P_t=t^2(E_t B-EB).                                                   \tag{5}
\]
$L_t\ge0$，而 $P_t\ge0$ 是因为原 FK 满足 FKG，合簇只会增加 $W$ 与 $B$。$P_t$ 是施场后跨窗簇增多或质量增大带来的二点补偿。两项的差按 (1) 仍非负。式 (5) 定位了失去线性响应的物理来源，也说明只计算一根大簇的饱和不足以证明原场结论。

可以只为有限个大磁簇估第一个量。对 $0<\epsilon\le1$，删去 $tx_C<\epsilon$ 的簇，其 $L_t$ 贡献至多 $\epsilon^2 t^2 E_t B/3\$，因 $0\le z-\tanh z\le z^3/3$。固定 $a$ 时 $t^2 E_t B\le \sqrt3 a^2e^{a^2}$：$E W^2\le E\langle e^{2tX}\mid\omega\rangle\le e^{2t^2\operatorname{Var}X}\$，且 $E B^2\le E(Q_XQ_Y)\le3V^2$，其中 $Q_X=\sum x_C^2$。后者由条件 Rademacher 四矩至少为 $Q_X^2$ 和无场 Ising 四矩上盖推出。另一方面
\[
 E_t\#\{C:tx_C\ge\epsilon\}
   \le {t\langle X\rangle_{tX}\over\epsilon\tanh\epsilon}
   \le {a^2\over\epsilon\tanh\epsilon}.                              \tag{6}
\]
计入 $L_t$ 的大簇还须实际接触右窗。故在任意固定的目标精度内，只须控制磁质量大的有限期望数的实际跨窗簇，并对同一施场边际的补偿 $P_t$ 作上界。一个直接的充分条件是某列尺度上这批簇的 $L_t$ 部分超过整个 $P_t$ 一个固定正量。该三维原律估计仍待证明。[原图独立抽样与两项实测](soft-cell-measurement.md)

还能把整个左项缩为每张图上的**一枚**有界读数。对 $z_*,M>0$，令
\[
 H_{z_*,M}(\omega)=\max_{C:tx_C\ge z_*}
          \min\{M,\,t y_C[tx_C-\tanh(tx_C)]\}
\]
（空集取零）。逐图下界给 $d\ge24[E_tH_{z_*,M}-P_t]/a^4$。这项只选在同一张物理图上实际出现的最大贡献者。对补偿也可作一致的有界截取。写 $B_t=t^2B$，$P_t^{(D)}=E_t(B_t\wedge D)-E_0(B_t\wedge D)$，则
\[
 0\le P_t-P_t^{(D)}
 \le 2^{5/4}a^2\exp[a^2-D/(2a^2)].                                  \tag{7}
\]
左侧用原 FK 的 FKG 作用于 $W$ 与 $(B_t-D)_+$。右侧用 $4B\le Q_F=\sum_C(x_C+y_C)^2$。对 $\lambda<1/2$，条件 Jensen 给 $E\exp(\lambda Q_F/V)\le E\exp(\lambda F^2/V)\le(1-2\lambda)^{-1/2}$，最后将平方写成普通高斯辅助积分并用 Ising 次高斯界。结合 $EW^2\le e^{2a^2}$，有 $E_t\exp[B_t/(2a^2)]\le2^{1/4}e^{a^2}$，积分尾概率即得。由此，只要两个有界物理读数的净差超过 (7) 的截断费，就能回到原场。数值表直接使用未截断的 $P_t$。

单是磁质量集中在一枚跨窗簇，逻辑上仍容许高斯。取三个独立中心高斯 $U,P,Q$，把 $X=U+P,\ Y=U+Q$ 写成三个独立公平符号乘三个独立半正态幅值。此簇符号表示只有一枚共同分量，贡献两窗的全部协方差；给定幅值后仍用同样的 $\cosh$ 与 $\tanh$ 计算。然而 $L_t=P_t$ 对所有 $t$ 精确成立。这一例子只检验簇质量解释，其幅值律并非三维 FK。真实三维数据中，一枚有界的跨窗簇扣除**全部**物理重取权仍可留下多少，见[单簇逐链复算](check_soft_cluster.py)。

若需要案例中支撑两两分离的四窗，(1) 给出的单窗四阶同样适用。写 $u=-\kappa_4\ge0$；满足 $\|x_1-x_2\|_\infty\le\epsilon R$ 的四元组，以 $u\le2G(x_1,x_3)G(x_2,x_4)$ 及 $L\le CV$ 上盖，其归一总质量至多 $C(\epsilon+R^{-1})^3$。六个点对取并，剩余仍有正量。再用有限个直径小于 $\epsilon/4$ 的光滑单位分解切窗，某组四块沿子列有严格正量，且四支撑两两有正宏观距离。这一步可直接在全格做。磁腿、场剂量及有限物理宿主的改变不涉及重新定义磁化的归一。[原方法案例](https://github.com/ACACIA0047/research-discussion/blob/3d04eda7c05a0c54da59e49a7875968d96cd5691/topic/approximate-renormalization/archive/case-critical-ising-non-gaussianity.v1.zh.md)

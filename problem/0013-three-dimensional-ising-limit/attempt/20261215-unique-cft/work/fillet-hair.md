# 换标架给出的外扩加法与有限角缝消去

本页只使用[两半轴四角恒等式][sector]及两份常数截锥上的绝对一阶模矩。目的是在[有界带加法][level]所需的标量层面代替[有限角缝][hair]第 1、2 节。这里没有得到抛物线截锥的精确对偶，也没有假定[二阶矩识别][moment]。

沿用 [sectorcut (1)][sector] 的 $O(F)$ 和 $O(F;b)$。记 $H(F)$ 为同一固定向量 $\xi$ 的模生成元期望，模群约定为 $\Delta^{-is/(2\pi)}$。取 $0<c\le d$，假设 $O(c)$、$O(d)$ 对应标准代数且 $\xi$ 在这两处都有有限绝对一阶模矩。故对 $c\le F\le d$，由代数包含和预解式夹逼，$H(F)$ 有限且关于 $F$ 反单调。

## 外扩加法

设 $A,B$ 连续且都取值于 $[c,d]$。给定 $z$ 与 $\delta>0$，假设 $A=d$ 在 $[z-\delta,\infty)$ 上，$B=d$ 在 $(-\infty,z+\delta]$ 上。则
$$
            H(A\wedge B)+H(d)=H(A)+H(B).                    \tag{1}
$$
这里 $\wedge$ 表示逐点最小值。角轴另一端可以没有紧支条件。

令 $r=-1/(y-z)$。一次零旋转和一次空间半转实现此标架变换，记为 $J_z$。对 $F=A\wedge B,A,B,d$ 依次置
$$
        G_F(r)=r^2 F(z-1/r)\quad(r\ne0),\qquad G_F(0)=0.
$$
有界性给零点连续性。由 $p_{J_z X}(r)=r^2p_X(z-1/r)$ 和两侧连续性，省去的一个方向可补回，故 $J_z O(F)=O(G_F)$。另有
$$
                   w(J_zX)^{-1}=p_X(z).
$$
对于 $X\in O(F)$ 有 $p_X(z)>F(z)=d$。事实上取稍大于一的倍率 $1+\eta$，有 $(1+\eta)X\in O(F)$，故 $p_X\ge(1+\eta)F$。因此 $O(G_F)$ 的每点都满足 $w<1/d$。

对 $\epsilon>0$，四份轮廓 $\epsilon+G_F$ 均在常数 $\epsilon$ 与圆盘 $\epsilon+d r^2$ 之间。负半轴上 $G_A=G_d$，正半轴上 $G_B=G_d$。由[两半轴 (2)][sector]，纵向截断都取 $1/d$ 时四角模比相等。此处四角次序为 $A\wedge B,A,B,d$。

当 $\epsilon\downarrow0$，有
$$
        \bigcup_{\epsilon>0} O(\epsilon+G_F\,;1/d)=O(G_F).      \tag{2}
$$
为证从内穷尽，固定右侧一点 $Y$。由同一放大论证，在其一个邻域上有 $p\ge(1+\eta)G_F$。缩小邻域后再有 $p\ge b>0$，因为 $p\ge1/s$。这两条不等式给 $p\ge G_F+\eta b/(1+\eta)$。纵向截断已由上段得到，故 (2) 成立。

由开域内生成和嵌套模图收敛，四角模比在极限仍相等。再以 $J_z$ 对应的保真空酉共轭回原标架。仅在回到原标架后对 $\xi$ 取期望并求导。有限绝对一阶模矩保证每份模轨道增量为 $o(\sqrt{|s|})$，从而交叉项为 $o(|s|)$，得到 (1)。

## 平移与窄缝

记 $F_u(y)=F(y-u)$。由零旋转的真空协变，有
$$
        \sup_{c\le F\le d}|H(F_u)-H(F)|\longrightarrow0
                         \quad(u\longrightarrow0).               \tag{3}
$$
具体地，记 $U_u$ 为实现零旋转的酉，$\Delta_F$ 为对应模算子。对每个 $\lambda>0$，两份 $(\Delta_F+\lambda)^{-1}$ 型的向量期望差由 $4\|\xi\|\cdot\|U_u\xi-\xi\|/\lambda$ 控制。此界逐点趋零。另一方面，同一差的绝对值由 $O(c)$ 与 $O(d)$ 的预解式期望之差控制，后者关于 $\lambda$ 可积。任取趋零列和沿列变化的轮廓，用支配收敛即得 (3)。

若某一连续 $F$ 只在宽度趋零的单个角窗内可能不等于 $d$，则 $H(F)-H(d)$ 一致趋零。给定 $\eta>0$，选 $N$ 使 $N\eta/2>H(c)-H(d)$。由 (3) 可在足够小的平移范围内安放 $N$ 个等距、正距分离的角窗，使每次平移的读数变化小于 $\eta/2$。若单窗读数超过 $H(d)+\eta$，则取这 $N$ 份轮廓的最小值，反复使用 (1) 得总增益大于 $N\eta/2$，矛盾。

最后设 $c\le F_j\le d$，在固定有限点集的 $\epsilon_j$ 邻域外均为 $d$，其中 $\epsilon_j\to0$。给每点分别取连续轮廓，中心小段为 $c$，两侧线性升至 $d$，各窗互相分离。由单窗结论及 (1)，可让合并轮廓 $G$ 的读数增益任意小。充分大 $j$ 时 $G\le F_j\le d$，故 $H(F_j)\to H(d)$。这正是[有界带加法][level]的有限角缝前件。

## 核验范围

下游 [DiskFill][lean] 的 `DiskLaw.fill` 在实际完成网上证明上述结论。该定理保留归一盘在几乎所有半径上的四角模比条件。对实际端点探针的两常数一阶矩见 [Cap.Constant][const]。因此本页不承担从原格推出四角模比的任务。

[sector]: ../../20261214-fixed-point-subtraction/work/sectorcut.md
[hair]: ../../20261214-fixed-point-subtraction/work/hair.md
[level]: rigidity-level.md
[moment]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[lean]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Conformal/Sector/DiskFill.lean
[const]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Conformal/Cap/Constant.lean

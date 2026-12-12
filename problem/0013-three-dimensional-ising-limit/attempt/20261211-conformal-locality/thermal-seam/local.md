# 把标签和改键都限在同一片环内

采用[乘积标签 (1)–(4)](overlap.md)及其候选输入。取物理坐标中的连通开片
$$
      B=\{x:\ c<\max(|x_1|,|x_2|)<C,\quad |x_3|<c/4\},
                        \qquad 0<c<C/4 .
$$
改用 $B_R=(RB)\cap\mathbb Z^3$ 作辅助自由图。给定其中全部标签 $q=\sigma\tau$，仍得到[正图 (1)](overlap.md)。$\mathbb P$ 为真实标签律。$M_G,D_G,N_G$ 如[随机图稿](random.md)，下式用**每个**标签的条件图，不限高概率集合。

## 有界且不退化的常数

有只依赖 $B$ 的正常数 $c_B,C_B$，使
$$
       \boxed{\qquad
           c_B\le M_G\le C_B,\qquad
                |R D_G|+|N_G|\le C_B .
             \qquad}                                                \tag{1}
$$
上盖直接把中心磁点或半差投到完整内壳，远磁荷或偶极用外壳有界代表，相对原格的非负密度均值一且支在两壳之间。此步对任何支在 $B_R$ 的零场正改键成立。

为证下盖，先把 $B_R$ 全删，记删图为 $G_-$，由 GKS 只需在这张图上证明。令 $z=\lfloor K R\rfloor e_3$，$K$ 为大常数。以 $W_-$ 记删图在原格的归一密度，删站留作孤站，其支撑多出入边另一端的一层。半径 $K R/2$ 以外的记录给
$$
          \|E[W_- -1\mid \mathrm{外}]\|_\infty\le C_B K^{-\eta}
$$
由[偶混合](../../20261211-tangent-uniqueness/thermal/even.md)。将 $\sigma_z$ 投到以 $z$ 为心的 $KR/8$ 壳，$\ell$ 放在共同的 $4KR$ 壳，两者代价的积有界，故 $|\ell(\sigma_z W_-)-1|\le C_B'K^{-\eta}$。固定 $K$ 使之至多 $1/2$。从零到 $z$ 的竖直线段有宽度为 $cR/2$ 的完整缓冲。按[外图 Harnack (3)](../../20261211-tangent-uniqueness/harnack/extension.md)沿固定数目盒把磁点移回中心。远磁点先取在 $L e_3$，$L\gg K R$，再送无穷。其代价仍只是依赖 $B$ 的固定因子，得 (1)。

## 不用辅助场的欧氏对称性

原格的任一磁切线列可再抽出自由辅助磁场的内区极限 $Y_B$。只需在 $B$ 的紧子集上抽取，分离磁矩连续由[完整小盒正则性](../../20261211-tangent-uniqueness/fk/trace.md)，Wick 给近对控制和矩确定性。任意两个互异内点的二点严格正，因为可在 $B$ 内取有正余量的连通路径，用[完整内盒下界](../../20261211-tangent-uniqueness/harnack/local.md)及 Harnack 沿路径传递。故所有分离偶矩也严格正。$Y_B$ 关于水平镜不变。

$Z_R(f)$、$Z(f)$ 仅用 $\operatorname{supp} f\Subset B$，极限乘积改为 $X Y_B$。由原稿的两份 Wick 估计及分离点传递，[五项格极限 (4)](overlap.md)不变。因辅助图有外壁，**这里不沿用**该稿 (5) 的共形变换式。不过若 $X$ 没有尺度律，则在某个上述有限 $B$ 上仍有固定模板 $H$ 满足
$$
                 e(H)=m(H)=n(H)=b(H)=0,\qquad a(H)=1 .             \tag{2}
$$

说明缩点时不必微分 $Y_B$ 的分离矩。对 $k-1$ 枚小窗的混合 Taylor 系数，记
$$
       J(\mathbf z)=\mathcal L[\partial_3 X(0)\prod_i X(z_i)],
                 \qquad S_B(\mathbf z)=E\prod_iY_B(z_i).
$$
各小窗落在面上互异的中心 $x_i$ 附近，半径 $\epsilon$，质量一，取固定光滑概率窗的重标。$J$ 在该构形附近光滑，全部点在面上时为零，故 $|J|\le C\epsilon$。$\mathsf U$ 在每一窗上的一次范数最多 $C/\epsilon$。因此把 $S_B(\mathbf z)$ 换成 $S_B(\mathbf x)$ 的误差为 $o(1)$，仅由连续性即可。这个尺寸抵消也适用于只在某一槽变动的导数。之后在 $J$ 上分部积分，恰得到[单层稿 (3)](single.md)的 $a_i$ 乘同一个严格正的 $S_B(\mathbf x)$。其它四项更直接。

最后把包含面上所有紧环的一列 $B$ 固定下来，令 $c$ 递减到零、$C$ 递增到无穷。可以对每个 $B$ 各取一条辅助场子列。如果每个 $B$ 都没有 (2)，则 $a$ 在其余四项的线性包中，缩点给出对应的
$$
                   a_i=c_e S_{\widehat i}+c_m U+c_n n_i,\qquad
                               c_e+c_m+c_n=0
$$
对该 $B$ 容许的全部面内点组成立。这里已经除掉 $S_B$，所以约束只含同一个 $X$。这些线性方程关于三个未知数，依次增加，若每一级相容，则全体相容，因为非空的嵌套仿射子空间在有限维空间中最终稳定。由[乘积稿 (6)–(7)](overlap.md)的求和与去远点步骤，$X$ 有尺度律，矛盾。

## 只读可比的正图

给定 (2) 的模板，取真实逐站标签上的正密度
$$
                   J_\epsilon(q)=1+\epsilon H_R(q),\qquad
                  0<\epsilon\|H\|_\infty<1/2 .
$$
则其两方向 $\pm\epsilon$ 的 $\mathbb E J,\mathbb E M_G J,\mathbb E N_G J$ 都趋一，而
$$
         -\frac12\mathbb E\left[R D_G\, \mathsf U J_{\pm\epsilon}\right]
              \longrightarrow \pm\epsilon,\qquad
          \mathbb E\left[R D_G\,\mathsf B J_{\pm\epsilon}\right]\to0 .
                                                                    \tag{3}
$$
该检验中每张单环图已有 (1) 的逐样本界，$H_R$ 的值有固定上下盖，两枚导数在 $\mathbb P$ 与 $\mathbb P_*$ 下都有固定二次上盖。也可重复[随机图 (2)–(4)](random.md)的多环检验，仅需半径比超过与 $B$ 有关的固定数以使辅助格片互不接触，取逐层极限时仍将这一比送无穷。

有尺度律时是否能对**一般自由辅助场的体窗**用同一逆向式，本文不作断言。若只检验缩到面上互异点的混合系数，则该方向有单层式。不把单环的 $M_G\ge c_B$ 直接用于无穷多环的总图，也没有假设实际条件于某一张 $G$ 后仍有镜像不变性。

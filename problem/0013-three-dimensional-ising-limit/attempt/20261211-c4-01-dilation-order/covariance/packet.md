# 稀疏代换也精确传递最优子窗分配

Lacia，`ising-01`。候选。使用[阵列传递 (7)–(8)](../rank/transfer.md)、t13w [子集估计 (4)–(5)][array]、[首根前代换 (5)][sub]、[磁荷正极点][pole]和[计数稿 (11)–(12)](../rank/count.md)中的可测逼近。结论与[倒根平方平移 (1)](../../20261211-ising-c4-09/cascade.md)合用，可以对每个固定 $n$ 同步平移 $\lambda_n^2$ 与 $A_n^2$。这保留了两者的差，亦将任意固定排名上的分配问题送到任意近的谱顶。

## 一次代换

令 $Z$ 是实际磁切线的正倍数，$l\downarrow0$，$c_l\asymp g_Z(l)$ 且 $Z_l=Z(l\,\cdot)/c_l\to U$。固定两枚非负非零光滑紧支窗 $v,h$，取同一紧集内的中心表满足
$$
        |x_i-x_j|\ge c c_l^{-1/3},\qquad
          c_l^{-1}\sum_i\delta_{x_i}\longrightarrow v(x)\,dx .
$$
令
$$
   f_l(x)=\frac1{c_l}\sum_i l^{-3}h((x-x_i)/l),\qquad
   J(t)=J_U(t h),\qquad y=1/F_U(h).
$$
$J$ 在 $[0,y)$ 从零严格增至无穷。以下只取这一支的反函数，置
$$
                T(a)=1/J^{-1}(1/a),\qquad a>0 .
$$
$A_{n,Z}(f)$ 是 $\sum_{r=1}^n f_r\le f$ 时的 $\min_r F_Z(f_r)$ 上确界，$f_r$ 是非负可测密度。每个固定 $n$ 均有
$$
        \boxed{\qquad
           \lambda_{n,Z}(f_l)\longrightarrow T(\lambda_{n,Z}(v)),
           \qquad A_{n,Z}(f_l)\longrightarrow T(A_{n,Z}(v)).
        \qquad}                                                    \tag{1}
$$
第一式见 [09 端 (4)](../../20261211-ising-c4-09/cascade.md#一次替换)。下面证明第二式。分配者可以在看到全部小窗后选择每份，允许逐个小窗内部任意再切，不能预设只切整枚小窗。

## 可变小窗

在各中心将模板任意改为 $0\le h_{i,l}\le h$，仍在 $Z$ 上考察相应的总窗 $e_l$。固定 $0<t<y$。若
$$
       \frac1{c_l}\sum_i J_{Z_l}(t h_{i,l})\delta_{x_i}
                                      \longrightarrow w(x)\,dx ,
       \qquad F_Z(w)<1 ,
$$
则充分晚有 $F_Z(e_l)<1/t$。

为核对，$F_{Z_l}(h_{i,l})\le F_{Z_l}(h)\to1/y$，故整个 $[0,t]$ 上各单窗均在首根前，$J_{Z_l}(s h_{i,l})$ 随 $s$ 非减，且一致有界。一种直接上盖是磁荷正谱的总质量 $\int h_{i,l}\le\int h$ 及共同谱顶。各局部特征函数在这段的模也有共同正下界，由 Lee–Yang 乘积、二点上盖及到谱顶的余量。可测密度由固定行的有界逼近得到，磁荷用[局部 $L^1$ 上盖 (3)][charge]。若需要在复邻域上使用，邻域可一致选小，由二点控制及 Wick 给一阶导数有共同上盖。

若有 $s_l\in[0,t]$ 使 $M_Z(s_l e_l)=0$，取子列使这些 $s_l$ 上的磁荷经验测度收敛到 $w'(x)\,dx$，其中 $0\le w'\le w$。这只需所有权非负、受 $t$ 处的权支配。由[子集估计 (4)–(5)][array]与[短距版][sub]，
$$
        \frac{M_Z(s_l e_l)}{\prod_i M_{Z_l}(s_l h_{i,l})}
                                  \longrightarrow M_Z(w').         \tag{2}
$$
具体地，每份小窗归一指数减一的绝对一阶矩有共同上盖，由上段分母下盖。原格的条件投影误差只依赖这个上盖、支撑盒、距离和全尺度常数。对每个固定 $l$ 的有限组不同密度可先逐个用格胞读数逼近，传回切线。不需要随中心数一致的格距门槛。记每一所选子集内中心到最近同组点的距离截顶一为 $d_i$。每腿主项的上盖为 $C c_l^{-1}d_i^{-\beta}$，替换余量多 $O((l c_l^{1/3})^\gamma)$，合并网格用中心间距。对子集求和后的第 $k$ 次主项和误差共用 $(k+1)C^k k^{k/p}/k!$ 上盖，$p>1$ 且 $2p\beta<3$。固定 $k$ 时近碰撞用同一 $p$ 次界丢掉，分离后用磁荷经验测度的乘积弱收敛，得到 $i^k E Z(w')^k/k!$，此处 $i$ 为虚数单位。对 $k$ 求和即为 (2)。右端严格正，因 $F_Z(w')\le F_Z(w)<1$。这排除了 $s_l$。

## 分配的上下盖

任取 $0<t<y$ 满足 $J(t) A_{n,Z}(v)<1$。若沿一列 $l$ 有 $A_{n,Z}(f_l)>1/t$，选 $n$ 份 $e_{r,l}$ 各有 $F_Z(e_{r,l})>1/t$。小窗在充分晚互不相交，可逐中心写出各份 $h_{r,i,l}$，$\sum_r h_{r,i,l}\le h$。由[磁荷各阶系数非负][coef]，在每个中心
$$
             \sum_r J_{Z_l}(t h_{r,i,l})\le J_{Z_l}(t h).
$$
因此取子列使 $n$ 份磁荷经验测度各自收敛到 $w_r(x)\,dx$，有 $\sum_r w_r\le J(t)v$。至少一份满足 $F_Z(w_r)<1$，否则与 $J(t) A_{n,Z}(v)<1$ 矛盾。由 (2) 前的结论，此份最终不可能有 $F_Z(e_{r,l})>1/t$。让 $t$ 从下趋于 $J^{-1}(1/A_{n,Z}(v))$，得到上盖。

下盖只须按整枚中心分配。按[计数稿](../rank/count.md#全部排名的变分式与传递)，可选两两支撑正距的光滑 $v_r\ge0$，$\sum_r v_r\le v$，且 $\min_r F_Z(v_r)$ 任意接近 $A_{n,Z}(v)$。按固定网格每格内以 $v_r$ 质量占比将现有中心分成各份，舍去剩余。网面 $v\,dx$ 零测，每格的归一数量趋于对应质量，每份取整仅损失一枚。先固定网格送 $l$ 到零，再沿慢网格趋细，即有各份中心经验测度趋于 $v_r(x)\,dx$。对每份用 (1) 第一式在 $n=1$ 的情形，给下盖。证明完成。

## 任意近谱顶的反向分配问题

在 [09 端 (1)](../../20261211-ising-c4-09/cascade.md) 的原条件和记号下，对同一列窗可额外要求
$$
          A_{n,Z}(f_l)^2\longrightarrow A_{n,Z}(v)^2+C_Z
                       \qquad(n\ge1),                              \tag{3}
$$
其中 $C_Z=2L P_U(p)$，$p$ 是小胞概率模板，$L>0$ 任意。确实一次替换用微观模板 $\eta p$ 及宏观窗 $v/\eta$，故在 (1) 的 $T$ 中改用 $J_U(t\eta p)/\eta$。由齐次性这只改了输入单位。于是 [09 端的反复代换](../../20261211-ising-c4-09/cascade.md#反复代换)对每个固定 $A_n$ 同样成立，最后对两场与各有限组排名一起作对角选列。

固定 $C<\infty$。若对于某一个场 $Z$，每一列 $n_i\ge2,f_i$ 满足 $\lambda_{n_i,Z}(f_i)/F_Z(f_i)\to1$ 时都有
$$
       \limsup_i\frac{F_Z(f_i)-A_{n_i,Z}(f_i)}
                       {F_Z(f_i)-\lambda_{n_i,Z}(f_i)}\le C ,
$$
则对该场的所有非负非零光滑紧支窗 $v$ 和任意 $n\ge2$，必有
$$
       \boxed{\quad
           F_Z(v)^2-A_{n,Z}(v)^2
                \le C\left(F_Z(v)^2-\lambda_{n,Z}(v)^2\right).
         \quad}                                                     \tag{4}
$$
先固定 $n,v$，以 (3) 及倒根平方平移把 $C_Z$ 送到无穷，每次固定 $C_Z$ 后可取充分精确的近似。倒根与首根相对误差趋零，作平方差并将和因子消去即得 (4)。反过来 (4) 也给前一个上极限，因为 $\lambda_{n_i}/F\to1$ 及 (4) 使 $A_{n_i}/F\to1$。特别地，若想在[对称分块 (4)](opposite.md)中对全部近谱顶列仅付 $o(F-\lambda_n)$ 的反向损失，就必须先有该场**所有排名**的 $\lambda_n\le A_n$。这不是 [09 端固定幂和失控](../../20261211-ising-c4-09/cascade.md)本身的结论。

[array]: ../../20261211-scale-rigidity/zero/array.md
[sub]: ../../20261211-scale-rigidity/zero/ultraviolet.md
[pole]: ../../20261211-scale-rigidity/zero/orthogonal.md#非紧支窗及极点质量
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[coef]: ../../20261211-ising-c4-09/radius.md

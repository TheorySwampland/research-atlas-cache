# 实际耦合图在每个有限点都有确定热法向

## 1　去掉原来的大距离条件

采用[单值图](scattergraph.md)、[闭图及割线](scattertangent.md)、[整函数改造](cusprgpair.md)的全部候选输入，**删除**割线稿的长距假设 (2)。特别保留 t1 的双侧实际近临界输入和固定端低场的局部作用。$Q$ 固定，$\mathcal V$ 为短端 $Q$ 的实际耦合集，$D$ 为投影到非热坐标的闭集，$v=(j(\xi),\xi)$。对 $X$ 对应的 $v$ 仍取
$$
          \ell_v(u)=\Lambda_X(H_u(\mathbf1_{[0,1]^3})),\qquad
          \ell_v(e_1)=a_X>0 .
$$
以下均为纸面候选。

**定理。** 存在 $\nu>0$，使对 $\mathcal V$ 的每个紧段有统一常数，
$$
 \boxed{\qquad
       |\ell_v(w-v)|\le C|w-v|^{1+\nu},\qquad
       \|\ell_v-\ell_w\|\le C|w-v|^\nu .
       \qquad}                                                      \tag{1}
$$
因此在 $D$ 上
$$
       J(\xi)z=-\ell_v((0,z))/a_X
$$
给 $j$ 一份局部 $C^{1,\nu}$ 的 Whitney 微分资料，亦即
$$
       |j(\xi')-j(\xi)-J(\xi)(\xi'-\xi)|\le C|\xi'-\xi|^{1+\nu},
       \qquad
       \|J(\xi')-J(\xi)\|\le C|\xi'-\xi|^\nu .                     \tag{2}
$$
即使 $D$ 没有内点，(2) 仍确定每条实际割线的约束。结论只指这一份指定的微分资料，未断言从抽象闭集上的函数值能恢复所有横向导数。

## 2　热窗内的两种变形

令 $\delta=w-v$，$t=\ell_v(\delta)$，先假定 $|t|>0$。以下反证允许 $v,w$ 在固定紧段上同时变动。记 $k(s)=K_X(se_1)^{1/2}$。对 $\delta\to0$，选 $L$ 为首个使 $|t|L^3 k(L)\ge1$ 的二幂，则 $L\to\infty$，乘积亦有统一上盖。假设沿一列有
$$
                     |\delta| L^{3-\zeta} k(L)\longrightarrow0,     \tag{3}
$$
$\zeta$ 为[整函数 (1)](cusprgpair.md)中的幂。取 $u_*=\delta-(t/a_X)e_1$。$a_X$ 在实际紧段上有正下盖，由第 3 节的独立连续性证明和[热轴图 (1)](scattergraph.md)。故 $|u_*|\le C|\delta|$ 且 $\ell_v(u_*)=0$。

在 $X$ 上给半径 $M L$ 的球内分别施加 $H_\delta$ 与 $H_{(t/a_X)e_1}=t\mathcal E_X$ 的指数重权，此处省写指示函数。换到 $L$ 单位取固定大小的磁窗，$M$ 任意固定。按[整函数 (2)](cusprgpair.md)，两者在各自扣除完整真空方差一半后，与这些磁窗的联合整函数之差一致趋零于磁源紧集。因为归一的热参数有界，归一的余项参数为 $|u_*| L^3 k(L)=o(L^\zeta)$。磁单位可由 $g(L)$ 改成参考窗平方根，由一致可比性。

纯热那一项在零磁源的扣除后分母有统一正下盖。事实上依[热轴图 (1)](scattergraph.md)和 t1 [局部密度末式][density]，它恰是温度表 $t\tau_X(L)\mathbf1_{B_M}$ 在换尺后实际律 $X_L$ 上的 t1 [扣对分母][positive]。这里 $\tau_X(L)\asymp L^3k(L)$，换元见[尺度关系第 1 节](scatterchange.md)。$X_L$ 的热核虽然局部可积，积分却未必一致有界。t1 的分母下盖只依赖剂量与物理盒，故仍然适用。由此可分别除回分母，在固定窗的所有磁矩上获得两种变形之差趋零。只要求这些磁矩，未声称整份磁资料的全变差趋零。若改用未扣对的 Cauchy 比较，将在接触方差大时失去此结论。

第一种变形在给定球面后恰为实际 $w$ 的内核，故在中心 $lL$ 球上与实际 $w$ 律之比在 $e^{\pm C(l/M)^\alpha}$ 内，$M\ge2l$。取子列使 $X_L$ 趋于一份实际归一磁切线 $Z$ 且 $t\tau_X(L)\to b\ne0$。第二种变形的各固定磁窗矩趋于 $Z$ 上 $b\mathbf1_{B_M}$ 的紧支热变形读数。此处即使极限 $Z$ 不再具有可积热核，t1 的紧支温变传递仍成立。

现可直接套用[割线稿第 4 节](scattertangent.md)。其反证只用以上磁矩比较、实际临界幂与近临界升温质量和降温主簇，这些对变动 $X_L$ 的切线极限也成立。具体地先固定一只大 $M$，以参考窗平方的严格正极限和内核比较，给 $w$ 律在 $L$ 单位的共同磁幅正上下盖。于是它也有非退化实际极限 $Z'$。对 $b<0$，随后送 $M\to\infty$ 将迫使 $Z'$ 有指数衰减二点；对 $b>0$，让 $l$ 与 $M$ 成固定小比例一起增长，主簇下盖使 $Z'$ 的大盒平均磁化二次矩不能趋零。两者皆矛盾。关键是选完一条 $Z,Z',b$ 的子列后在每个固定 $M$ 上比较，再在该极限中使用两侧输入。

故 (3) 没有这样的列，$|\delta|\gtrsim |t|L^\zeta$。由 $k(L)\le C L^{-d_-}$，$L\gtrsim |t|^{-1/(3-d_-)}$。取足够小的共同 $\nu>0$ 得到 (1) 第一式，$t=0$ 自动满足。

## 3　热荷的联合 Hölder 性

令 $U_i=\mathcal O_i(\mathbf1_{[0,1]^3})$，$F_y=X(\phi_y)^2$，均在同一局部样本坐标下读取。$U_i$ 不依赖 $v$，可在 $Q$ 的概率一事件上定义。由[两团秩一](criticalchannel.md)的局部读数证明及[热荷 (1)–(2)][charge]，有
$$
     \ell_v(e_i)=
        \frac{\operatorname{Cov}_X(U_i,F_y)}
             {\operatorname{Cov}_X(F_0,F_y)}
         +O(|y|^{-\gamma}),\qquad
     \operatorname{Cov}_X(F_0,F_y)\ge c |y|^{-2d_+},                \tag{4}
$$
一致于实际紧段。这由将各团各自投到分离大球面、首项相乘得到。$U_i$ 在固定小球内的一次矩一致有界，局部逼近时可用同一上盖。由[小球稿第 1 节](cusprglocal.md)，固定窗的各阶矩，含 $U_i$，在两律下均有统一上盖，因此乘积即使两窗相距大也有高阶矩上盖。

令 $\varepsilon=|v-w|$，$R$ 大，$1\ll |y|\ll R$。在中心 $R$ 球给定球面后用[条件次高斯 (3)](tracebalancegibbs.md)计算改变内核的卡方代价，当 $\varepsilon R^{3-\alpha}\le1$ 时至多 $C\varepsilon^2 R^{2(3-\alpha)}$。把球面边际保持为 $X$ 的，先换成 $w$ 内核，再与完整 $w$ 律在内球比较。前一步由 Cauchy，后一步由[外权重建 (2)](tracebalancegibbs.md)，故 (4) 中各期望的变化至多
$$
             C\left(\varepsilon R^{3-\alpha}
                                  +(|y|/R)^\alpha\right).
$$
这里可以选球面边际为 $X$ 的，因为各有限球面边际与 $Q$ 等价，且 $w$ 具有对任意外权的同一上盖。不需变动球面本身的全变差小。用 (4) 的分母下盖及分子与分母之比有界，取
$R=\varepsilon^{-r}$，$|y|=\varepsilon^{-s}$，先取 $r<1/(3-\alpha)$ 再取 $s>0$ 足够小，得到 (1) 第二式。这个证明不使用第 2 节。

最后 $a_X$ 在实际紧段一致离开零，用 (1) 第一式将热坐标的一阶差吸收到左端，得到近点 Lipschitz 及 Taylor 余项；用第二式得到法向的 Hölder 界。由[闭图 (1)](scattertangent.md)，有界非热坐标只会用到实际紧段，这给出 (2)。

## 4　沿实际射线的限制

对 $\xi(t)=(e^{p_a t}\xi_a)_{a>1}$，$p_a=3-k_a$，按 (2) 对该曲线求导，有
$$
             \ell_v((p_a v_a)_a)=0 .                               \tag{5}
$$
这一式对所有实际有限点成立，不再需要筛选长距离热指数。它也从运动迹的热消去读出。更强的 (1) 控制两条不同轨道间的任意割线。仍未证明 $\mathcal V$ 只有原点。一个亚二次齐次函数可以满足这里的 Hölder 微分条件而非零，不能将其按解析 Taylor 级数消掉。

[density]: ../../20261212-ising-cft-independent/density.md
[positive]: ../../20261212-ising-cft-independent/positive.md
[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md

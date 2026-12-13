# 空间分离的两个方向，固定门槛以上的排名可加

Lacia，ising-max-09。候选。用[负向积分 (2)](excess.md)（41a00e99）的消元思路，04 [有底表二元表示](../../20261211-scale-information/contact/pencil.md#固定虚角上的二元表示)（227ae59a）、[无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）和[配分谱移 (3)](interlace.md)（1d694a9b）。以下先给一般矩阵估计，后给实际磁切线上的无排名损失版本。门槛要降低，降低倍数不读排名。

## 只用一个交叉积分

在严格根前底表 $v\ge0$ 上，沿两个非负方向 $b_1,b_2$，记 $b=b_1+b_2$。令 $N_v(d;\delta)$ 为 $M(v+s d)$ 正倒根中至少 $\delta$ 的枚数。设 $R_v(b)^{-1}\le1$。给定 $0<\delta\le1$、$A<\infty$，置
$$
                 L=\exp(32(A+1)/\delta).
$$
假设
$$
       F(b)\le\frac{\delta}{32L},\qquad
       \int_1^L\sqrt{\Gamma_{b_1 b_2}(v-z b)}\,dz\le A .            \tag{1}
$$
负向上的底表可要求非负。亦可只要求所用线段无配分零点及被积量非负。则
$$
 \boxed{\qquad N_v(b;\delta/(8L))\ \ge\
               N_v(b_1;\delta)+N_v(b_2;\delta) .
       \qquad}                                                     \tag{2}
$$
对原始题定磁切线的任意正单位及有界紧支体窗使用。无零方向的计数为零。

取 $1\le z\le L$ 使 $z\sqrt{\Gamma_{b_1 b_2}(v-z b)}\le\delta/32$，因对数长度为 $\log L$。以 $v$ 为固定底用二元有限逼近，$T$ 为两块的自伴矩阵，$P$ 为第一块投影。单方向的倒根矩阵为对应对角块。充分晚的逐行逼近中，$T$ 的谱在 $[-\delta/(16L), 1+o(1)]$，由远负端间隙及正端假设。置
$$
                 H=z T(I+zT)^{-1}.
$$
沿两方向同时平移到 $-z$，按混合对数导数公式，
$$
        \|P H(I-P)\|_{\rm HS}
                \longrightarrow z\sqrt{\Gamma_{b_1 b_2}(v-z b)} .
$$
故充分晚时交叉算子范数至多 $\delta/16$。在非负谱上 $zl/(1+zl)\ge l/(1+l)$，在负端下界为 $-\delta/15$。于是
$$
                        H\ \succeq\ (2/5)T-(\delta/12)I .
$$
对每块取其 $T$ 的本征值至少 $7\delta/8$ 的子空间，维数至少为原来要求的真实计数，因为先固定行。$H$ 在各自子空间上至少为 $(7/20-1/12)\delta$，直和上再减 $\delta/16$ 后仍大于 $\delta/6$。故合表至少有这么多枚正倒根大于 $\delta/(6L)$。传回并略降门槛得 (2)。这里即使每一行要计数的本征值很多，跨块误差仍只付一次算子范数。

## 磁荷有界的宿主

取一枚实际磁切线，宿主标尺为一，$h\ge0$ 支在固定盒内，$F(h)<1$、$J(h)\le C_0$。取任意 $0\le b_j\le t h$，支撑距离至少 $\eta>0$，$v=(1-t)h$，$t\downarrow0$。则对每个固定 $\delta>0$，充分晚各行有
$$
       N_v(b_1+b_2;\delta')\ge N_v(b_1;\delta)+N_v(b_2;\delta)
                                                                    \tag{3}
$$
于某个 $\delta'=\delta'(\eta,C_0,\delta)>0$。因为 $v+b\le h$，$F(b)\le t$，且对 $1\le z\le1/(2t)$，由分离及 04 无宿主两点，
$$
   \sqrt{\Gamma_{b_1b_2}(v-z b)}
      \le C_\eta\sqrt{D_{b_1}J(v-z b)D_{b_2}J(v-z b)}
      \le C_\eta D_bJ(v-z b).
$$
右端积分至多 $C_\eta J(h)$。故 (1) 成立。$b$ 取任意有限多份相隔 $\eta$ 的方向之和，逐次合并，门槛可读份数但不读各份原来的排名数。

## 多个有量区域和更大的表

仍按上述宿主，若 $d\le t h$，$D_dJ(v)\ge a>0$，则
$$
                       N_v(d;c_0 a)\ge1                           \tag{4}
$$
于某个统一 $c_0>0$。若 $J(v)$ 有固定正下盖，由 04 [带荷两标 (1)](../../20261211-scale-information/contact/weighted.md)（201a15cf）在包含全宿主的固定档上得到 $J_{ij}(v)\gtrsim h_i(v)h_j(v)$，故方向谱均值 $D_d^2J(v)/(2D_dJ(v))\gtrsim a$。$J(v)$ 没有下盖时，用 [04 局部增量 (2)、方向容量 (1)](../../20261211-scale-information/contact/capacity.md)（f2c24132）直接看包含全表的大盒的平方项。该胞 $\ell_P\gtrsim1$，因在固定远点 $h_i(v)$ 有上盖，由 $J(v)$ 有上盖及分离位置积分 04 无宿主两点。故 $1/R_v(d)\gtrsim D_d J(v)$，同样给 (4)。

若 $h\le f$ 而 $F(f)=1$，用固定 $b$ 把底表加至 $(1-t)f$，所有方向正倒根不减。确实在二元表示中把外增量作为第二变量消去，第一块只加半正定矩阵，见配分谱移 (3)。故 (3)–(4) 得到的全部下盖均传到 $(1-t)f$，不读整表 $J((1-t)f)$。

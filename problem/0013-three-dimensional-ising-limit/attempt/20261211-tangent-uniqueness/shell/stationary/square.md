# 首态平均的平方重权与两枚分离标记

沿用[短时磁模 (1)](loss.md)、[单磁窗 (1)](probe.md)、[首态高矩 (1)][moment]、[远处梯度 (3)][far]、[严格壁臂 (2)][strict]、[随机质量 (1)–(2)][density]、[小片质量 (2)][patch]、[片迹投影 (2)][sub]、[两面预测 (4)][count]及所引上游，均按候选输入。这里不假设磁切线的唯一性、尺度不变性或首态有几何转动律。

## 结论

取实际切线上的 $U=Z_r(f)$，记号如[短时磁模](loss.md)，$0<r\le1$，$f$ 支于固定紧集 $S$，$|f|\le1$。用 $\pi$ 表真面律，$\mu(d\xi,dy)=\pi(d\xi)M_\xi(dy)$ 为固定正磁窗 $H$ 的标记测度。$Y,Z$ 为任意固定紧片。以下常数对切线、半径和所允许的 $f$ 一致。对数取自然底。

* 若 $0\le W\le1$ 只读距 $S$ 至少 $d>0$ 的面片记录，允许任意广的外表，则有固定 $\theta>0$ 和 $C=C_{d,S}$ 使
$$
              E U^2 W^\theta\le C (E W)^\theta+C r .                \tag{1}
$$
* 对任意 $q>0$ 和 $\operatorname{dist}(S,Z)>0$，
$$
                  E U^2 M(Z)^q\le C_{q,Z,S}.                        \tag{2}
$$
* 取 $a=3-2p<1$，$1<p<3/2$ 为严格壁臂幂，$\beta<3/4$ 为磁滑动幂上端。对任意 $0<\delta<2(1-\beta)/a$，有
$$
 \boxed{\quad E U^2 M(Y)^{1+\delta}\le C_{\delta,Y,S},\qquad
   E U^2 \big(M(Y)M(Z)\big)^{1+\delta}\le C_{\delta,Y,Z,S}
                      \quad\text{若 } \operatorname{dist}(Y,Z)>0.\quad} \tag{3}
$$
第三项中不用 $S$ 同任一标记分离。故若 $U$ 已能以二次误差 $o(1)$ 由面磁线性窗逼近，且该窗有一致的略高于二阶的矩，则用 $M(Y)M(Z)$ 重权的二次误差也趋于零。只要先截标记乘积再用 (3) 去尾，不要求标记随切线的强收敛。

## 重权传播

只须证 $f\ge0$，有号时分两项即可。取 $u$ 为 $U$ 的对称有界截断。由[互测 (3)][tail]、短时稿的有界二次范数和 $DU\ge0$，
$$
       Du\ge0,\quad E u^2\le C,\qquad
       \int\operatorname{dist}(y,S)^2 |D_yu|^2\,d\mu\le C r .        \tag{4}
$$
互测时直接保留到 $S$ 的距离，不用包住 $S$ 的大圆。令 $V=P_tW+\varepsilon$，$0<\varepsilon\le1$，$t>0$，$0<\theta\le1/2$。写
$$
       F=E u^2 V^\theta,\qquad
       I=\int u^2 V^{\theta-2}|DV|^2\,d\mu .
$$
由物理时间分部和[有界型域链式][strict]，
$$
       F'=-2\theta\int uV^{\theta-1}Du\,DV\,d\mu
                                  +\theta(1-\theta)I.               \tag{5}
$$

先给任一正磁窗预测 $h=h_L$ 的辅助估计。它以 $L$ 为长度单位、以 $g(L)$ 为磁单位，$\|h\|_\infty+L\|Ah\|_\infty\le C$，$Dh\ge0$。写
$$
      T=\int |u|Du\,Dh\,V^\theta\,d\mu,\qquad
      X^2=\int u^2 V^\theta |Dh|^2\,d\mu .
$$
以 $u|u|V^\theta$ 及 $u^2 h V^\theta$ 测 $Ah$，取绝对值并用 Cauchy 得
$$
       2T\le C L^{-1} F+\theta I^{1/2}X,\qquad
       X^2\le C L^{-1} F+ C T+C\theta I^{1/2}X .
$$
因而
$$
                     T+X^2\le C L^{-1}F+C\theta^2 I.                \tag{6}
$$
同一估计对任意有界型域的 $Du\ge0$ 成立。

令 $L=(1+t)^{3/4}$，内区为 $\operatorname{dist}(y,S)\le c L$，$c$ 足够小，取决于 $d$。在内区有
$$
                   |D_y V|\le C \big(L/(1+t)\big)^p V D_y h_L.    \tag{7}
$$
$t$ 足够大时由[严格壁臂 (2)][strict]，可把所用窗宽改固定倍。剩余有界 $t$ 段按[远处梯度 (3)][far]的横向分离论证，取低根上方半径为 $d$ 的小固定倍的盒，离全部顶面记录有正距。用[全表相对影响 (1)][osc]先对每个图样取上盖，乘非负的 $W$ 再相加，得到的因子为 $P_t W$。盒内固定比例磁窗与所需 $h_L$ 按固定步清洁 Harnack 比较。$t$ 在有界段时选择 $c$ 足够小保证上述分离，常数允许依赖此段。对一般 $W$ 可先在距 $S$ 至少 $d/2$ 的矩形中作同界非负柱逼近，固定 $t>0$ 后按 $D P_t$ 二次有界传递。原来只要求距离至少 $d$，故逼近可留这份余量。

外区对 (5) 的交项用 Cauchy 和 (4)，付 $\theta I/4+C\theta r L^{-2}$。内区用 (7)、$Du\ge0$ 和 (6)，付
$$
      C\theta \big(L/(1+t)\big)^p \big(L^{-1}F+\theta^2 I\big).
$$
取 $\theta$ 足够小，吸收 $I$ 项得到
$$
      F'\ge -C (1+t)^{-1-(p-1)/4} F-C r (1+t)^{-3/2}.
$$
两系数可积。乘积分因子后从零积到无穷，用物理半群的常数核和二次强连续性，得 $E u^2(W+\varepsilon)^\theta\le C(E W+\varepsilon)^\theta+C r$。撤 $\varepsilon$ 与截断得 (1)。

## 分离质量

固定紧片内，若 $Q$ 为足够小的固定方片，有
$$
       M(Q)\le C_Q E[M(Q)\mid \xi_{2Q}]\quad \pi\text{ 几乎处处}.   \tag{8}
$$
确实按[小片质量 (2)][patch]可先用 $N_2$ 代 $M$，固定片宽的归一常数在确定的正常数间。取内宽 $l>0$ 充分小。相应正宽质量在原格上逐图样与只读 $2Q$ 的非负量双向可比，因此也与它自身在 $2Q$ 上的条件期望双向可比。对这个两边只含正宽质量的式子取格极限，所用量为固定正宽低根与磁窗的预测组合，按[整面强收敛][sharp]及固定宽度正常数界二次强收敛，故条件期望也按[片迹投影 (2)][sub]强收敛。再按小片质量稿的二次极限送 $l\downarrow0$，得到 (8)。也可把 $2Q$ 换为固定较大倍数，事先缩小 $Q$ 即可。

若 $Z$ 与 $S$ 分离，以有限枚上述方片覆盖 $Z$，其二倍片仍与 $S$ 分离。由 (8) 有 $M(Z)\le C B$，$B$ 只读这些二倍片，且有一致全部固定正矩，由[随机质量 (2)][density]与条件 Jensen 得到。由[首态高矩 (1)][moment]、[单磁窗 (1)](probe.md)及滑动幂，存在 $\eta>0$ 使
$$
                         \|U\|_{2+\eta}\le C r^{-\beta}.            \tag{9}
$$
将 (1) 用于 $W=(B\wedge T)^{q/\theta}/T^{q/\theta}$，$T=r^{-1/q}$。于是 $E U^2(B\wedge T)^q\le C+C r T^q\le C'$。$B>T$ 的余尾由 (9)、Hölder 和 $B$ 的任意高矩控制，得 (2)。

## 对数截尾

对所有 $K\ge3$ 有
$$
          E U^2\mathbf1_{\{|U|>K\}}\le C(\log K)^{-(1-\beta)}.       \tag{10}
$$
取固定一张离 $S$ 有正距的远表 $\mathcal O_R$，记 $G=E[U^2\mid\mathcal O_R]$。由 (1) 及 Markov，
$$
                   E U^2\mathbf1_{\{G>K\}}\le C K^{-\theta}+Cr .
$$
在 $G\le K$ 上，按[两面预测 (4)][count]，令 $m$ 为给出远表和高度 $t$ 的整张面后对 $U$ 的预测。则 $|m|^2\le K\exp(C_R(1+t^{-2}))$。对足够大 $K$ 取 $t=C'_R(\log K)^{-1/2}$，$C'_R$ 选大，得 $|m|\le K/2$。由 $m$ 最优和[短时磁模 (1)](loss.md)，
$$
       E|U-m|^2\le\langle U,(1-P_{2t})U\rangle\le C t^{2-2\beta}.
$$
因此 (10) 右边加上 $C r$ 后成立。若 $r\le K^{-b}$，$b>0$，直接去掉此项。若 $r>K^{-b}$，则 (9) 给左边至多 $C K^{-\eta+b(2+\eta)\beta}$。取 $b$ 足够小，得 (10)。

现在令参考 $h=h_1$，故 $Dh=1$。在 (6) 取 $V=1$，截断再用 Fatou，得对任意递增型域读数 $z$，
$$
                         E z^2 M(Y)\le C E z^2 .
$$
取 $z=U-\max(-K,\min(K,U))$，由 (10) 得
$$
      E U^2 M(Y)\mathbf1_{M(Y)>T}
           \le C (\log K)^{-(1-\beta)}+
                      2K^2 E M(Y)\mathbf1_{M(Y)>T}.
$$
由[随机质量 (2)][density]，末项至多 $C K^2\exp(-c T^{2/a})$。故可取 $\log K=c' T^{2/a}$，$c'$ 足够小，右边为 $O(T^{-2(1-\beta)/a})$，得到 (3) 的第一式。最后将 $f$ 分为两份，每份与 $Y,Z$ 中一片有正距。在每一份 $U^2\pi$ 下对近片用稍高的 $1+\delta'$ 次矩，对远片用 (2) 的任意高矩，按 Hölder 即得 (3) 第二式。

本页不控制相撞标记中的奇核，也未证明二次位置首态的仿射生成元项在平移平均后趋零。

[moment]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md
[far]: ../../harnack/rotation/exterior.md
[strict]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md
[density]: ../../harnack/rotation/density.md
[patch]: ../../../20261211-ising-c4-03-even-channel/mass.md
[sub]: ../../fk/subplane.md
[sharp]: ../../fk/sharp.md
[count]: ../../harnack/rotation/count.md
[tail]: ../ground/tail.md
[osc]: ../../../20261211-ising-c4-05/oscillation.md

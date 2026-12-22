# 从当前平方泡读根的到达半径

沿用[原律 (1)](baseline.md)。记 $I_s(x)=\{z:s\le|z-x|_\infty<2s\}$，$N_s=|C_x\cap I_s(x)|$。最近邻性使 $N_s>0$ 与 $\rho_x\ge s$ 对整数 $s\ge1$ 等价。以下用 $c,C$ 表示可选定的固定几何常数，半径取整。令

$$
 b(s,R)=\min\left\{1,\,
 \frac{J_R+[B_{cR}-B_{Cs}]_+}{B_{CR}}\right\}.
$$

对每个大 $R$、每个 $x\in Q_R$、每个整数 $1\le s\le c_0R$ 有

$$
 E_{\nu_{x,R}}N_s\ge c' b(s,R)u_s,\qquad
 \nu_{x,R}\big(N_s\ge c' b(s,R)u_s\big)
 \ge \frac{c' b(s,R)}{\log^2(e/b(s,R))}.                         \tag{2}
$$

$c_0>0$ 取小。两点振幅可以振荡。式 (2) 在每一盒宽按**当前实际泡增量的一次方**计入中间壳。原磁损根估计 (5) 的一般式用了增量的平方，正对数幂分支才保留一次方。较早的定端融合稿也在好列上逐壳计过一次。这里使用较晚的全尺度磁化率比较，把逐宽估计送入原损失加权律。[原磁损根估计 (4)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/05f6c3228bce722ec78ecacc25047fd326e4610a/research/critical-3d-ising-yang-mills-transfer/work/incipient-root-scale-transfer.md) · [定端融合 (1)–(3)](../20261205-four-source-bubble/crossover.md) · [全尺度二点比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/bb9bf9c09da9fc045506d6fb0bea69e034fb2f23/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

## 逐锚证明

写 $U(x,z,Y,Y)=-\kappa_4(\sigma_x,\sigma_z,Y_R,Y_R)$，$p(x,z)=U(x,z,Y,Y)/(2F_xF_z)$。双标损失恒等式给

$$
 \nu_{x,R}(z\in C_x)\ge G(x,z) (F_z/F_x)p(x,z).
$$

对 $I_s(x)$ 取朝向原盒内的八分壳，$z$ 在其中时 $F_z/F_x\asymp1$。原定端首碰式对两枚磁端求和后，给任意下述试探区 $A\subset Q_R$ 以

$$
 p(x,z)\ge c\,
 \frac{(\sum_{v\in A} L_vM_v)^2}
      {B_{CR}\sum_{v\in A}(L_v^2+M_v^2)},\qquad
 L_v=G(x,v),\quad M_v=G(z,v).
$$

两条长腿在 $A$ 上求和得到 $F_v\asymp u_R$。分母来自两种交叉配对的二访，每行平方核支付 $B_{CR}$。取 $A$ 为朝内八分环，$C_1s\le|v-x|_\infty\le c_1R$。两条短腿的长度处于同一固定倍程，MMS 夹逼、$q(t)\asymp u_t/t^3$ 和 $u_{2t}\lesssim u_t$ 给 $L_v\asymp M_v$。于是分母末和至多 $C\sum_A L_vM_v$。对完整二幂壳求和，$\sum_A L_vM_v\gtrsim [B_{cR}-B_{Cs}]_+$。另取整个边长 $\asymp R$ 的内向小立方，离 $x,z$ 均为 $\asymp R$。在其中 $\sum_A L_vM_v\gtrsim R^3h_R^2=J_R$。两个下界取大。固定倍壳的磁量可比给 $\sum_{z\in I_s(x)\ {\rm 内向}}G(x,z)\gtrsim s^3 q(6s)\asymp u_s$。这证得一阶矩下界，包括靠边的锚。有限宿主先按固定 $s,R$ 作自由耗尽。[首碰式 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md) · [双标真实删损 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/f2ad6bc3c4da78e52912d03c46b9c3ae177b2025/research/critical-3d-ising-yang-mills-transfer/work/magnetic-projection-saturation.md)

磁损根的多标链矩给 $\nu_{x,R}(N_s>tu_s)\le C e^{-c\sqrt t}$，其证明只用 $F_v\lesssim u_R$、$F_x\asymp u_R$ 及 $u_{4s}\lesssim u_s$。以 $T=C_2\log^2(e/b)$ 截断 $N_s/u_s$，取 $C_2$ 足够大使高尾对均值的贡献小于 $c'b/4$。再扣掉 $N_s/u_s<c'b/4$，其余报告各付至多 $T$。这给 (2)，常数可以统一调小。

## 每个盒宽的固定概率

令 $s_R$ 为满足 $s\le c_0R$、$B_{Cs}\le B_{cR}/2$ 的最大二幂 $s$。三维临界平方泡发散，故 $s_R\to\infty$。MMS 给 $B_{CR}\lesssim B_{cR}$，于是每个大 $R$ 都有

$$
 \inf_{x\in Q_R}\nu_{x,R}(N_{s_R}\ge c u_{s_R})\ge c.             \tag{3}
$$

若 $\limsup_{R\to\infty}\log B_R/\log\log R=\infty$，可在一列上取 $\log s_R/\log R\to1$ 且保留 (3) 的**同一常数**。否则若有固定 $\delta>0$ 使 $s_R\le R^{1-\delta}$ 于全尾，则 $2s_R\le c_0R$，最大性给 $B_{cR}<2 B_{2Cs_R}\le 2 B_{(cR)^{1-\delta/2}}$。迭代到固定半径，只需 $O_\delta(\log\log R)$ 步，故 $B_R\le C(\log R)^{K_\delta}$，矛盾。(3) 也是旧泡差平方估计结合全尺度壳比较的显式选尺推论，因为这里的泡份额有固定正下界。改用 (2) 的一次泡增量，收益出现在该份额趋零的区间。固定 $\epsilon R$ 处，(2) 的一般保证仍是[基线](baseline.md)的 $b_R/\log^2(e/b_R)$。在[伸缩指数振幅](profile.md)中可以把这一截断的费用全部除去。

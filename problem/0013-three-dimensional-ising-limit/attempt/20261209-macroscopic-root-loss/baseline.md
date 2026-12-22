# 原律与派发前的估计

所有距离取最大范数。$H=\mathbb Z^3$ 取最近邻单位耦合、精确 $\beta_c$、零磁场及无限自由态，$Q_R=[-R,R]^3\cap\mathbb Z^3$。写 $G(x,y)=\langle\sigma_x\sigma_y\rangle$，$Y_R=\sum_{x\in Q_R}\sigma_x$，$V_R=G(Y_R,Y_R)$，$F_x=G(x,Y_R)$。在两份独立无源电流的并图中读出 $x$ 的整个分量 $C_x$，在删去其所有顶点的自由图中将已删磁端作零延拓。记

$$
 Q_{C_x}=V_R-G_{H-C_x}(Y_R,Y_R),\qquad
 \rho_x=\max_{z\in C_x}|z-x|_\infty .
$$

一访恒等式是 $E_{00}Q_{C_x}=F_x^2$。固定根的损失加权律记为 $\nu_{x,R}$。对任一根事件 $E_x$，原判据的联合律为

$$
 \mathbb P_R^\dagger(E)=
 \sum_{x\in Q_R}\frac{F_x}{V_R}\nu_{x,R}(E_x)
 =\frac1{V_R}\sum_{x\in Q_R}\frac{E_{00}[Q_{C_x}\mathbf1_{E_x}]}{F_x}.
 \tag{1}
$$

下文所说非高斯子列，均用原磁窗方差归一。对某个固定 $\epsilon>0$，若 $\limsup_R\mathbb P_R^\dagger(\rho_x\ge\epsilon R)>0$，就得到这样的子列，逆向也成立。设 $q(r)=G(0,\lfloor r\rfloor e_1)$，$u_r=\sum_{Q_r}G(0,z)$，$h_r=u_r/r^3$，$J_r=u_r^2/r^3$，$B_r=\sum_{Q_r}G(0,z)^2$。原判据的量化上界是 $\mathbb P_R^\dagger(\rho_x\ge s)^2\lesssim d_R q(\lfloor c s\rfloor)/h_R$，其中 $d_R=-\kappa_4(Y_R)/V_R^2$。[12 月 4 日半径判据 (1)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/d031c0e2489d7ab453faaa6696b612cb7ff4e1b5/research/critical-3d-ising-yang-mills-transfer/work/critical-vacuum-root-radius.md)

## 同一宽度能得到多少

已有正解分支包括 $\limsup_R J_R/B_R>0$，也包括轴向下衰减指数 $p_*=\liminf_{r\to\infty}[-\log q(r)]/\log r<3/2$。在这些条件下，原窗反泡下界给四阶缺口的正子列，原半径判据给固定比例的正概率。下面比较的是仍容许宏观概率趋零的情形和不预定分支时的统一保证。[反泡下界及已闭合分支 (2)–(4)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

| 两点输入 | 对原根的已有保证 | 证明所用的量 |
| --- | --- | --- |
| 无预定包络 | 在一列无界宽度，固定小 $\epsilon$ 处至少 $c/[\log R\,(\log\log R)^2]$。下段给出已有式的直接合成。 | 确定四端的逆对数下界、加权一访及占站尾 |
| 全高斯剩余分支 | 存在一列共同宽度，对每个固定 $0<\theta<\theta'<1$、每个窗内锚，在 $[R^\theta,R^{\theta'}]$ 环内占至少 $c_{\theta'}u_{\lfloor R^{\theta'}\rfloor}$ 站的概率有正下界。 | 近端与远端之间的平方泡及加权占站矩 |
| 全尾 $q(r)\asymp r^{-3/2}(\log r)^\alpha$，$\alpha\ge0$ | 每个大 $R$、每个根、$\sqrt R\le s\le c_1R$ 的到达率为 $\asymp[1+\log(R/s)]/\log R$。固定小 $\epsilon$ 处为 $\asymp_\epsilon1/\log R$。 | 实际删损的容量上界、带一个远标的六面估计、同律壳占站二矩 |
| 全尾 $q(r)\asymp r^{-3/2}(\log r)^\alpha e^{b(\log r)^\gamma}$，$b>0$、$0<\gamma<1$ | 已定量到同宽的 $d_R\asymp J_R/B_R\asymp (\log R)^{\gamma-1}$。代入原半径上界给 $\mathbb P_R^\dagger(\rho_x\ge\epsilon R)\lesssim_\epsilon (\log R)^{(\gamma-1)/2}$。 | 各尺度实际删簇的磁腿乘积与平衡荷 |

第二、三行均已有对完整 $Y_R$ 逐锚取权的推导，故可直接用 (1) 混合。只看联合律的半径，则每个固定 $\theta<1$ 在共同列上以正概率达到 $R^\theta$ 已无须额外假设。有非高斯子列时用原宏观判据，其余情形用第二行。另有逐端点取权的远窗证明。固定对数幂行以每个锚的完整方差损为分子，已经消去了从一访改读到达事件的两个迭代对数。[幂次尺度及占站矩 (1)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/05f6c3228bce722ec78ecacc25047fd326e4610a/research/critical-3d-ising-yang-mills-transfer/work/incipient-root-scale-transfer.md) · [逐锚尖估计 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/f2ad6bc3c4da78e52912d03c46b9c3ae177b2025/research/critical-3d-ising-yang-mills-transfer/work/magnetic-projection-saturation.md) · [一般慢变与伸缩指数振幅的四阶 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md) · [Atlas 的逐磁端取权](../20261205-four-source-bubble/loss-weight.md)

第一行的合成也有逐宽版本。仓内平面估计给 $q(r)\asymp h_r$，固定倍径的腿可比。在距 $x$ 为 $s=\lceil\epsilon R\rceil$ 至 $2s$ 的盒内向八分壳选 $z$。对 $x,z$ 与两枚宏观磁端应用首碰下界，试探盒有 $\asymp R^3$ 个地址，到四端的磁腿各为 $\asymp h_R$，两访分母至多 $CR^3 h_R^4 B_{CR}$。原损失一访遂给 $E_{\nu_{x,R}}N_s\gtrsim b_R u_R$，其中 $b_R=J_R/B_{CR}$，$N_s$ 数实际壳站。在 $C u_R\log^2(e/b_R)$ 以上用原占站尾 $C\exp[-c\sqrt{N_s/u_R}]$ 积分，低于该截点的报告仍付一半均值。因此每个大 $R$ 上同一概率至少为 $c b_R/\log^2(e/b_R)$。在旧四端共同尺度上 $b_R\gtrsim1/\log R$。仅靠这两项估计不能去除截断损失，例如抽象非负读数以概率 $b/\log^2(e/b)$ 取 $\log^2(e/b)$，其均值为 $b$，也符合这种尾界。[各宽度两点比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/bb9bf9c09da9fc045506d6fb0bea69e034fb2f23/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) · [首碰下界与共同尺度](../20261205-four-source-bubble/four-point.md)

全尾对数幂与伸缩指数两行是对实际两点函数的条件命题。仓内原稿已排除若干对数幂参数。所有比较依赖所引仓内推导。公开的临界二点下界提供泡图增长输入。[临界折叠与平方泡下界](https://arxiv.org/html/2404.05700v2#S1.SS2)

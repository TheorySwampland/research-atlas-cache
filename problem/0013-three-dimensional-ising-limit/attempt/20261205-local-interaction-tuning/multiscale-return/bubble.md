# 多尺度调节能从原泡图中消去多少

记 \(G\) 为精确临界无限自由态的二点，\(u_r=\sum_{Q_r}G\)、\(B_r=\sum_{Q_r}G^2\)、\(h_R=u_R/R^3\)。宿主是边长 \(O(R)\) 的自由盒，边长 \(n\asymp R\) 的中央立方 \(D\) 到宿主的边界距离至少为 \(aR\)，\(a>0\) 固定。考虑两种实际改动。对确定的弱键模型，令 \(\Lambda=\sum_e(\beta_c-J_e)\)。对普通双真空簇的多层站钟删域，令 \(\Lambda=\sum_z(1-e^{-\lambda_z})\)，即期望标记站数。后者实际删去的站数可以大得多。对确定图，下面的 \(\mathbb E\) 恒为本身。

对 \(1\le s<n\) 有

\[
 \frac{1}{|D|}\sum_{x,y\in D}\mathbb E G_H(x,y)^2
 \ \ge\ (1-s/n)^3 B_s
       - C \left(h_R+\frac{\Lambda}{|D|}B_{C R}\right)u_s.          \tag{1}
\]

常数只随固定几何变化，这个界允许任意多个尺度和任意空间剂量分配。全和还由 \(B_{C R}\) 上盖。若 \(n\le R\)，上盖可取为 \(B_R\)。

**证明。** 对 \(x,y\in D\)，把无限原格剪到自由盒，六面反射使二点损失至多 \(Cq(cR)\le C h_R\)。此步只用于未改动的原盒。对固定方向的端点位移 \(v\)，在 \(x,x+v\in D\) 上求和。确定模型里一条 \(ab\) 键的 Lebowitz 微分上界给两个乘积，例如 \(G(x-a)G(x+v-b)\)。对 \(x\) 用 Cauchy–Schwarz，其和至多 \(B_{CR}\)，与位移方向及键位置无关。再沿真实键强从原格积分到 \(H\)。对删簇模型，由[带钟换源式 (2)](design.md#以整簇为单位改变物理键)，删去带源根的概率至多为每个根站有标记的概率之和。单站换源给 \(G_0(x,y)P^{xy,0}(z\in K)=G_0(x,z)G_0(z,y)\)，\(G_0\) 指原自由盒。对 \(x\) 求和同样至多 \(B_{CR}\)。两者均得

\[
 \sum_{x,x+v\in D}\big[G(v)-\mathbb E G_H(x,x+v)\big]
 \ \le\ C|D|h_R+C\Lambda B_{CR}.                                  \tag{2}
\]

每份图上 \(0\le G_H(x,x+v)\le G(v)\)。平方损失至多为 \(2G(v)\) 乘一次损失。对 \(\|v\|_\infty\le s\) 求和，并用 \(|D\cap(D-v)|\ge |D|(1-s/n)^3\) 即为 (1)。[六面反射的逐对损失，QB6–QB10](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md) · [双真空删簇的两种精确换源](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/short-root-mass-transport.md)

## 对数幂边际中的全部空间调法

假设原格全尾 \(q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha\)，\(\alpha\ge0\)。写 \(\ell=\log(2+R)\)。若修改量满足

\[
             \Lambda u_R/|D|\le C_0\ell^b
             \qquad (b\ge0\ \text{固定}),
\]
则对上述两类模型，只要 \(n\le R\) 且 \(n\asymp R\)，都有

\[
 1-C_{\alpha,b,C_0}\frac{\log\ell}{\ell}
 \ \le\ \frac{\sum_{x,y\in D}\mathbb E G_H(x,y)^2}{|D|B_R}
 \ \le\ 1                                                        \tag{3}
\]
对充分大 \(R\) 成立。由 MMS 壳求和，\(u_R\asymp R^{3/2}\ell^\alpha\)、\(B_R\asymp\ell^{2\alpha+1}\)，并有 \(B_R-B_s\lesssim_K\ell^{2\alpha}\log\ell\) 于 \(s=\lfloor R/\ell^K\rfloor\)。取 \(K>\max(1,2(b+1)/3)\)。式 (1) 的热损失除以 \(B_R\) 后至多 \(C\ell^b u_s/u_R+ C h_R u_s/B_R=O(1/\ell)\)，边缘份额也是 \(O(1/\ell)\)。这就得到 (3)。旧的均匀选温结果给相应的泡图稳定性。式 (1) 把造成损失的键或标记站显式计价，因而可以同时处理异质多层模型及整簇删域。[单一温度下的历史泡，式 (7)](../../20261205-thermal-variance-window/ATTEMPT.md#方差减半后的实际泡图)

这也解释了四窗下界为何仍可能损失一个对数。设原几何上 \(F_i^0(x)\asymp h_R\) 于 \(D\)，\(V_I\asymp h_R\)。对确定弱化，若 \(T_H\ge c|D| h_R^4\)，则有一组占 \(D\) 固定正比例的站 \(S\)，其上各 \(F_i^H\ge c' h_R\)。在边长 \(s\) 的立方中，原格的平方核能量至少是 \(c B_s/s^3\) 乘其上正权总量的平方。用这种立方分割 \(D\)，再对各块质量用 Cauchy–Schwarz，得 \(\sum_{x,y\in S,\,|x-y|_\infty\le s}G(x-y)^2\gtrsim_c|D|B_s\)。平方损失在 \(S\) 上至多为全 \(D\) 上同一距离区间的损失。由式 (2) 对 \(|v|\le s\) 的平方加权，这一损失为 \(o(|D| B_R)\)。故任一配对 \(D_{\pi,H}\gtrsim_c |D|h_R^4 B_R\)。设计稿式 (1) 的四源数值证书至多为 \(C_c J_R^{\rm mag}/B_R=O_c(1/\log R)\)。对时钟设计的保守证书，分母用原格端腿与 \(\mathbb E G_H^2\)，可以直接在整 \(D\) 用 (3)。这里估的是两种具体证书，且原模型须满足所列尾部假设。[平方核容量下界，式 (3)](../../20261205-four-source-bubble/capacity.md) · [仓内对数幂分支的更强限制](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/surviving-clock-magnetic-noise.md)

反过来，若 \(\Lambda u_R/|D|\) 是充分小的常数，则在原四腿有上述下界的几何上，普通端腿总供给仍至少是原值的固定比例。对 \(\sum_{x\in D}(F_i^0(x)-\mathbb E F_i^H(x))\) 再用 (2) 证明中的逐键或逐标记不等式。原窗到每个站的腿至多 \(Ch_R\)，另一条从 \(D\) 求和的腿至多 \(Cu_R\)，所以损失至多 \(C\Lambda h_R u_R\)。对四个因子逐项展开，乘另外三腿的上界并求和，就得 \(T_0-\mathbb E T_H\le C\Lambda h_R^4 u_R\)。此处的充分小常数依赖几何。本次实测的 \(\gamma\) 由旧原格样本校准，数值上另行检验其损失。

## 不预设对数幂时的共同尺度

在所有原场子列都高斯的反设下，12.1 已给 \(B_{2R}/B_R\to1\) 及 \(u_R=R^{3/2+o(1)}\)。只用这两条，仍有一列二幂 \(R\) 和一份趋于无穷的预算 \(M_R\)，使式 (3) 的中间比值对该列上**全部** \(\Lambda u_R/|D|\le M_R\) 的多尺度模型一致趋于一。这个预算的增长速度由原格平方泡决定。

固定 \(0<a<3/2\)，取 \(u_R/R^a\) 在全部以往二幂上创纪录的尺度，它们无界。对二幂 \(s\le R\) 有 \(u_s/u_R\le(s/R)^a\)。固定 \(k\) 时由平方泡的慢变性，\(B_{2^{-k}R}/B_R\to1\)。故在记录列上可令整数 \(k=k_R\to\infty\) 足够慢，使 \(s=2^{-k_R}R\to\infty\) 且 \(B_s/B_R\to1\)。取 \(M_R=2^{a k_R/2}\)。Cauchy–Schwarz 给 \(h_R u_R\le C B_R\)，又 \(B_{CR}/B_R\to1\)，所以式 (1) 的误差除以 \(B_R\) 至多为 \(C(1+M_R)2^{-a k_R}\to0\)。这个选尺完全由原格给出，事后可以在同一列上逐档改变所有耦合。要在这些记录尺度抹掉固定比例的平均平方泡，所需预算 \(\Lambda u_R/|D|\) 必须发散。[原反泡图引理的全高斯推论](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

## 可以继续瞄准的量

在一般有限图中，12.1 还有比把全部回访计作 \(G^2\) 更细的式子。按 \(\prod_i F_i(w)\) 选共同站 \(w\)，分别按 \(f_i(a)G(w,a)/F_i(w)\) 取四端，并独立抽四份 \(wa_i\) 带源电流。三种配对各产生两个完整分量，记它们在 \(D\) 的共同站数的中位数为 \(N_{\rm med}\)。取 \(w_x=1\)，逐端积分给

\[
              \frac{K_H}{V_I^2}\ge
              \frac{T_H}{3V_I^2}E_{*,H}\!\left[\frac1{N_{\rm med}}\right]. \tag{4}
\]

式 (3) 管的是平方二点之和。式 (4) 关心的是同一份四臂样本的倒数回访数。一列模型若能同时使 \(T_H/V_I^2\gtrsim J_R^{\rm mag}\)，且以固定概率有 \(N_{\rm med}\lesssim J_R^{\rm mag}\)，就能直接把正常数下界送回原格。此条件容许少数样本有很大的回访数。本轮从四份真实带源电流直接抽样这个倒数，又用它选择两档物理键强，结果见[独立检验](measurement.md#直接读-121-的中位回访)。[共同标记处的中位回访下界，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/overlap-pivot-magnetic-block.md)

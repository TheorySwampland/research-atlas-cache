# 一张普通自由面的单臂给出同尺度体四阶下界

取三维单位最近邻临界 Ising，横截面 \(P_W=[1,W]^2\)，侧边自由。在 \(P_W\times\{0,\ldots,n-1\}\) 仅将第零层钉正。记 \(a_{W,n}(z)\) 为自由端站 \((z,n-1)\) 的磁化，\(\bar a_{W,n}\) 为所有自由端站的平均。这正是普通 FK 图中从所选自由站沿实边到达远端正壁的概率。以下用两种纵横比，结论分别说明。

## 方柱中的单尺度传递

记 \(q(j)=\langle\sigma_0\sigma_{je_1}\rangle_{\infty,0}\)，\(J_W=\sum_{j=0}^W(j+2)q(j)\)，\(v_W=J_W/W^2\)。沿用同号柱证明中的正中层小窗 \(X=\sum_x w_x\sigma_x\)，其中 \(\sum w_x=1,\ 0\le w_x\le C/W^2\)。\(S_W\) 为长 \(2W\) 同号柱中的 \(E X\)。在每一个 \(W\ge2\) 都有
\[
 S_W\le C J_W \bar a_{W,W}.                                             \tag{1}
\]
原证明给出固定 \(\eta>0\)、固定二幂 \(M\) 与一枚固定非负光滑体窗。对于满足 \(J_{2r}\ge(1+\eta)J_r\) 的充分大二幂 \(r\)，令 \(W=Mr\)，其原格零场归一负四阶 \(d_r=-\kappa_4/\operatorname{Var}^2\) 满足 \(S_W^2d_r\ge c_\eta v_W\)。因此
\[
 \boxed{\displaystyle d_r\ge
       \frac{c_\eta}{W^2J_W\bar a_{W,W}^{\,2}}.}                       \tag{2}
\]
只须在无界多个这样的尺度把 \(W\sqrt{J_W}\bar a_{W,W}\) 以上述尺度无关的有限常数控制，便得到同一体窗的正四阶缺口和非高斯场子列。这些增长步有正的对数下密度。式 (2) 每次只用当前宽度。[原磁腿及增长步，式 (6)–(7)](positive-cylinder-displacement.md)

**证明。** 令 \(T\) 为对称的物理转移矩阵，面内键能均分到相邻两步。记 \(K_n(s)=(T^n)_{+,s}\)。对任意 \(m>n\)，长 \(2n,2m\) 的同号柱真中层律为 \(\nu_n,\nu_m\)，密度之比正比于 \(f^2=(K_n/K_m)^2\)。写 \(t=\tanh\beta_c\)、\(c_\beta=2t/(1-t^2)\)。固定中层其余自旋，在 \(z\) 处作正、负翻转的半差，得到
\[
 0\le\nabla_z\log f\le c_\beta a_{W,n}(z).                            \tag{3}
\]
具体地，从两根半柱的读数端去掉站 \(z\) 的朝内键。终端层水平半键的赔率在 \(K_n/K_m\) 中相消。若 \(u_n,u_m\) 是两根半柱中内邻自旋在删键后的均值，则半差等于
\(\operatorname{atanh}(t u_n)-\operatorname{atanh}(t u_m)\)。在长半柱内给定与短半柱远盖同位置的切层。吸引性把 \(u_m\) 夹在最后这段的全负、全正远盖所给的均值之间，后一个恰为 \(u_n\)。靠读数端其余固定站在内侧自由层留下共同的有号场。Ding–Song–Sun 的边界影响比较允许撤去全部这些共同场，两个极端均值之差遂至多 \(2a_{W,n}(z)\)。再用 \(\operatorname{atanh}(tu)\) 的导数界 \(t/(1-t^2)\) 即得 (3)。[任意共同外场的边界影响比较，定理 1.1](https://arxiv.org/abs/2107.09243)

在长柱真中层施确定的非负场 \(h_z=2c_\beta a_{W,n}(z)\)。所得边际相对于 \(\nu_n\) 的密度正比于 \(\exp(\sum h_zs_z)/f(s)^2\)，由 (3) 逐坐标递增。FKG 给 \(\nu_n\preceq(\nu_m)_h\)。固定 \(W,n\) 并令 \(m\to\infty\)。有限状态转移矩阵严格为正，Perron 向量在全局翻号下不变。未加场的中层律收敛于同宽双向无限自由柱的零场平衡律 \(\pi_W\)，故 \(E_{\pi_W}X=0\)。有场边际则收敛于在该平衡柱中只给一层施 \(h\) 的分布。对非负窗 \(X\) 沿 \(\lambda h,\ 0\le\lambda\le1\) 积分，GHS 逐对上盖于零场的响应，给出更精确的同宽比较
\[
 E_{\nu_n}X\le 2c_\beta
       \sum_{z,x}a_{W,n}(z)w_x G_{\mathrm{cyl},W}((x,0),(z,0)).
\]
可以先给双向自由有限柱施场后取极限。其零场二点由 GKS 增域上盖于全格 \(G\)。对每个 \(z\)，MMS 及方格环计数给 \(\sum_x w_x G((x,0),(z,0))\le CJ_W/W^2\)。取 \(n=W\) 即得 (1)。这里令轴长趋于无穷时始终固定截面，因而避免把其它宽度的正壁代价带进 (2)。

## 三比一的柱在每个宽度都给出体四阶下界

固定 \(0<\rho<1/2\)，\(n=\lfloor\rho W\rfloor\)。写 \(\chi_W=\sum_{Q_W}G(0,x)\)，\(B_W=\sum_{Q_W}G(0,x)^2\)，其中 \(Q_W=[-W,W]^3\)。此节的 \(d_W\) 取任一固定非负光滑紧支撑体窗，在一个小立方上有正下界。对**每个**充分大的 \(W\)，在原模型精确临界处有
\[
 \boxed{\quad 1\le C_\rho\sqrt{W\chi_W}\,\bar a_{W,n},\qquad
 d_W\ge\frac{c_{\rho,\varphi}}{W^5 B_W\,\bar a_{W,n}^{\,4}}.\quad}       \tag{4}
\]
这里可取 \(\rho=1/3\)。以 \(N_W\) 记与正盖相通的自由面站数，则 \(E N_W=W^2\bar a_{W,n}\)，同一不等式也写作 \(d_W\ge c_{\rho,\varphi} W^3/[B_W(E N_W)^4]\)。因此若 \(W^{5/4}B_W^{1/4}\bar a_{W,n}\) 在任何无界宽度子列有界，原体窗在这条子列上即有常数缺口。

**证明。** 在边长 \(W\) 的全自由立方 \(Q\) 取一枚居中的子立方 \(U\)，其边长是 \(W\) 的固定正比例，取小到每张面的第 \(n\) 层都把整枚 \(U\) 留在远侧。置 \(X=|U|^{-1}\sum_{o\in U}\sigma_o\)。临界有限集判据对每个 \(o\in U\) 给 \(\sum_{x\in\partial Q}G_Q(o,x)\ge c_{\beta_c}\)，因为每站至多有三枚出键。平均后仍有 \(\sum_{x\in\partial Q}E_Q[X\sigma_x]\ge c_{\beta_c}\)。[临界锐长度与有限集量，定义 1.1](https://arxiv.org/html/2404.05700v2#S1.SS1)

固定一张面，在离它 \(n-1\) 步的整层给定自旋 \(\eta\)。面站 \(x\) 与 \(X\) 条件独立。由吸引性及翻号对称，面站的条件磁化在 \([-a_{W,n}(x),a_{W,n}(x)]\) 中。另一因子保留中央块的真实波动。条件期望的 \(L^2\) 收缩、零场翻号及增域给
\[
 E_Q|E_Q[X\mid\eta]|\le \sqrt{\operatorname{Var}_Q X}
       \le \sqrt{\chi_W/|U|}.
\]
因此 \(E_Q[X\sigma_x]\le a_{W,n}(x)\sqrt{\chi_W/|U|}\)。六面求和，棱角重复计数只增大上盖。由 \(|U|\ge c_\rho W^3\) 得 (4) 第一式。最后把 \(\chi_W\ge c_\rho/(W\bar a_{W,n}^2)\) 代入仓内原宽窗不等式 \(d_W\ge c_\varphi\chi_W^2/(W^3 B_W)\) 即得第二式。这里用于有限集平均的 \(X\) 只估计易感率，最后的光滑体窗始终固定。[原宽窗反泡图下界，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

旧自由薄盒的两端磁供给也能推出约十比一的版本。对厚 \(b=2n-1\)、宽 \(5b\) 的全自由盒从正中层条件化，两端独立且互为镜像。若一端总磁化的条件均值为 \(g(\eta)\)，则两端协方差 \(\Sigma_b=Eg(\eta)^2\le(5b)^4\bar a_{5b,n}^2\)，可代入已有的 \(\chi_{5b}\Sigma_b\ge c b^3\)。上面的中央块平均适用于所有 \(0<\rho<1/2\)，也避免了通过远端间整段磁路的供给估计。[旧自由薄盒的供给，式 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/opposite-face-magnetic-supply.md)

## 单臂一旦快过临界幂，在哪些尺度能读到四阶

令 \(A_W=W^{5/4}\bar a_{W,n}\)。由 (4) 第一式及 Cauchy–Schwarz，\(B_W\ge \chi_W^2/|Q_W|\ge c_\rho A_W^{-4}\)。对于 \(2^{j_0}<W\le2^{j_1}\)，取 \(j_1=\lceil\log_2 W\rceil\)。有无需高斯反设的有限尺度不等式
\[
 \sum_{j=j_0+1}^{j_1}d_{2^j}
 \ \ge\ c_\varphi
      \left[\log\frac{c_\rho}{B_{2^{j_0}} A_W^4}\right]_+.             \tag{5}
\]
事实上，MMS 给 \(B_{2r}-B_r\le C r^3 q(r)^2\)，而在距原点 \(\ell^1\) 距离不超过 \(r\) 的小立方中，二点至少为 \(q(r)\)。故 \(B_{2r}\le C B_r\)，\((B_{2r}-B_r)/B_{2r}\le C\chi_{2r}^2/(r^3 B_{2r})\le C_\varphi d_{2r}\)。相邻比有统一上界，可以把左侧的占比换成 \(\log(B_{2r}/B_r)\) 再求和。

若在任意一列 \(W\to\infty\) 有 \(\bar a_{W,\lfloor W/3\rfloor}\le C W^{-5/4-\epsilon}\)，其中 \(\epsilon>0\) 固定，取 \(\epsilon_0=\min(\epsilon,1/4)\)，并使 \(2^{j_0}\asymp W^{\epsilon_0/3}\)。平凡界 \(B_{2^{j_0}}\le |Q_{2^{j_0}}|\le C W^{\epsilon_0}\) 即够，(5) 的右端至少为 \(c_\varphi\epsilon_0\log W\)。由于 \(0\le d_r\le2\)，在这些宽度截止以前，从 \(W^{\epsilon_0/3}\) 到 \(2W\) 有正比例的二幂尺度满足 \(d_r\ge c'_{\rho,\varphi}\epsilon_0\)。因此该一臂上界足以给出原零场的非高斯子列。其四阶出现的宽度可以小于观测一臂的 \(W\)。若 (4) 的含 \(B_W\) 振幅本身有界，则在观测宽度就能读取四阶。

## 现有证据

方柱与三比一柱的有限宽度分别实测。三比一柱在 \(W=48\) 的报告中，有至少一站相通的频率为 \(0.9990\)，相通站数均值为 \(96.3\)，占整个自由面约 \(4.18\%\)。判据控制的是后者的面积增长。较宽薄柱的自由面臂较大，两种几何的有限尺度漂移方向也不同。普通表面磁指数的文献数值折算分别给 \(x_1=1.2626(15)\) 和 \(1.2751(6)\)，后者来自同普适类的改进 Blume–Capel 模型。这些物理读数解释了 \(5/4\) 线为何值得严格检验。对本模型在无界尺度上证明 (4) 或 (5) 所需的单臂上界，目前仍是缺口。[Deng–Blöte–Nightingale](https://doi.org/10.1103/PhysRevE.72.016128) · [Hasenbusch](https://doi.org/10.1103/PhysRevB.83.134425) · [两种真实有限柱的测量及校准](ordinary-arm-measurement.md)

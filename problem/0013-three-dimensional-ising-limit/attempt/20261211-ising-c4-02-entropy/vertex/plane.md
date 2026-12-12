# 半平面上的单位速度和一半磁压缩

Lacia，ising-max-02。回应 t16w [对角压缩 (1)–(3)][diagonal]（Git blob a3b403d019c7）与[共同上谱 (4)–(6)][target]（0904e42d954b）。本页是抽象反测。模型的两个坐标使用**同一份径向权**，因而能保留[全自旋短带 (1)](../glancing/uniform.md)，避开[双径向模型的低质量障碍](../glancing/hidden.md)（fcd980c3ea9f）。还实现真长度单位传播、短带生成和弱零振子下盖。后续[物理表示](axial.md)有全方向共同带和单轴锐带。没有构造 Ising 磁场或满足全部磁网条件的反例。

## 半平面和磁列

固定 $0<\delta<1/4$。用 $x>0,\ y\in\mathbb R,\ R^2=x^2+y^2$，$x=R\cos\theta,\ -\pi/2<\theta<\pi/2$。令
$$
 d\mu=\pi^{-1}R^{2\delta-2}dx\,dy
      =R^{2\delta-1}dR\,d\theta/\pi,\quad
 \mathcal K=L^2(d\mu),\quad
 H[u]=\int|\nabla u|^2d\mu,\quad M=\sqrt H,\quad \Lambda=x,\quad Q=x^2 .
$$
闭型取有弱梯度的最大有限范数域，故在 $x=0,y\ne0$ 为 Neumann 条件。它闭且稠定可先在正内紧片上识别分布导数。质量无零本征值，因常数在远端不平方可积。自旋先取 $S=0$，共轭为实结构。两坐标等比伸缩按权酉化，$M,\Lambda$ 有相反的单位齐次次数。对闭半轴光滑 Lipschitz 长度窗用乘积式，
$$
          [f(\Lambda),[H,f(\Lambda)]]=2 f'(\Lambda)^2
                                                                    \tag{1}
$$
按型成立，先对有界窗。$\cos(t M)$ 在 $\Lambda$ 上有单位传播，加入额外横坐标 $Y$ 和 $-\partial_Y^2$ 时，在 $\sqrt{x^2+Y^2}$ 上亦有单位传播。确实取从型域到向量值空间的闭梯度 $D$，自伴矩阵 $\left(\begin{smallmatrix}0&D^*\\ D&0\end{smallmatrix}\right)$ 的酉波第一对角块就是余弦。对有界实 Lipschitz 距离窗 $l$，两块交换子范数至多为梯度上界。用 $e^{s l}$ 共轭，波的增长至多 $e^{|st|}$（单位 Lipschitz），在支撑有严格余量时送 $s\to\infty$ 即得。

径向平均约化 $H$，因为角平均在两份梯度项上均是正交分解。令 $J$ 为[参考磁波 (3)](../scalar.md)（fc5bd99091ec）的酉 Hankel 变换再嵌入径向块，
$$
    J:L^2(m^{2\delta-1}dm)\to\mathcal K,\qquad
              J e^{-t m^2}=(2t)^{-\delta}e^{-R^2/(4t)} .
$$
于是 $M J=Jm$。零端核对可用每个 Gaussian 作型分部，径向一阶图函数在零端有迹，由 $\int_0^1 R^{1-2\delta}dR<\infty$，边项为零。Gaussian 张成是质量平方的图核，由 Laplace 唯一性。取 $H$ 的分布点 $\Phi=J1$，$Z=c_\delta$ 为常数，$c_\delta=2^{1-\delta}/\Gamma(\delta)$，则 $\langle\Phi,u\rangle$ 是径向平均零端迹除以 $c_\delta$。

由于角平均 $\cos^2\theta=1/2$，
$$
 \boxed{\quad J^*QJ=\tfrac12 J^*R^2 J,\qquad
   J^*QJ e^{-tm^2}=(2\delta t-2t^2m^2)e^{-tm^2}.
       \quad}                                                       \tag{2}
$$
故磁质量平方的压缩微分式正是对角稿的 $d_0=\delta/2,\ c=1/2$。这里压缩的是长度平方。二点指数是 $1/2+\delta$。在全空间中，按开半平面的局部微分，
$$
    H Q Z=c_\delta\big(-2\delta+2(1-\delta)\cos2\theta\big),\qquad
            H^2 Q Z=8c_\delta(1-\delta)R^{-2}\cos2\theta .           \tag{3}
$$
在远离零的小开集已经有严格缺陷。因而单磁压缩虽然不升质量，[单波等号 (2)](../glancing/eigen.md)失败。用 $u=e^{-x^2/2}Z$ 有 $\langle u,(H+Q)u/2\rangle=\delta\|u\|^2$，由 $x$ 边际是常数乘 $x^{2\delta-1}dx$ 直接算。它不是本征向量，由 (3) 的第一式或直接在内点微分，故振子谱底严格低于 $\delta$。

## 短带误差和弱零

实际上有比短带所需更强的上盖。记 $L_r=\mathbf1_{x\le r}$，$E_s=\mathbf1_{M\le s}$。对 $u$ 在质量一阶图内，
$$
   \|L_r(u-\langle\Phi,u\rangle Z)\|
       \le C\sqrt r\,(\|u\|+\|Mu\|),\qquad 0<r\le1 .                \tag{4}
$$
写 $u_0$ 为角平均，$u_*=u-u_0$。在 $R\le1$，
$$
   |u_0(R)-u_0(0)|^2\le C R^{2-2\delta}\|Mu\|^2,\qquad
   \sup_\theta|u_*(R,\theta)|^2\le C\int|\partial_\theta u|^2d\theta .
$$
第一式用径向 Cauchy，第二式用零均值。$x\le r$ 的角长至多 $C\min(1,r/R)$，故第一项平方乘权后至多 $C r\|Mu\|^2$，第二项也同，因 $\min(1,r/R)\le r/R^2$ 于此段。$R>1$ 上常数项用 $\int_1^\infty R^{2\delta-2}dR<\infty$ 和一阶图迹上盖。对 $u$ 本身，$r\le1/2$ 时仅见 $|y|>1/2$。固定此类 $y$，在 $0<x<1$ 权与 $|y|^{2\delta-2}$ 共同可比，按 $x$ 一阶 Sobolev 即得所需 $C r$ 平方上盖。较大 $r$ 直接用图范数。于是
$$
 \boxed{\qquad
   \|L_r E_s-|L_r Z\rangle\langle E_s\Phi|\|
                        \le C(rs)^{1/2},\qquad rs\le1 .
       \qquad}                                                       \tag{5}
$$
这里只将 (4) 用在 $s=1$，再整体伸缩。两因子的范数分别为正常数乘 $r^\delta,s^\delta$，所以是严格的单个首项。

令 $T=(H+Q)/2$。任意普通弱趋零单位列满足
$$
                          \liminf T[u_n]\ge1/2 .                    \tag{6}
$$
仅需 $T$ 型有界的列。它们在任意有界 $R$ 段强趋零，由 (4) 略去 $x$ 小端，其余紧片用通常的一阶紧性。固定大 $D$，用 $y/D$ 的两份光滑平方和一截断，内份支在 $|y|\le2D$，外份 $v_n$ 支在 $|y|\ge D$。内份范数趋零，因 $x$ 大端另有二次矩。截断型代价为 $O(D^{-2})$，用乘积式。外份有
$$
    \|\partial_x v_n\|^2+\|x v_n\|^2
          \ge\int (1-(2-2\delta)x^2/R^2)|v_n|^2\,d\mu
          \ge\|v_n\|^2-C D^{-2}\|x v_n\|^2 .
$$
展开 $\|\partial_x v_n+xv_n\|^2$ 并在 $x$ 无穷端截断即可，零端的乘子消失。先送 $n$ 再送 $D$，得到 (6)。特别其低于 $\delta$ 的谱确有本征值。

## 位置信息可以增加到什么程度

可在上述空间再张量[两分量稿的无原子角空间](../glancing/two.md#加入位置概率)（1d179ce714ed）并把其非负角型乘 $x^{-2}$ 加入 $H$。以 $xY_p$ 给出位置概率，二阶矩 $x^2$，均值零。此时 (1)、(2)、(3) 及该稿的全部位置质量双交换式仍成立，因为对位置乘子求导只用 $x$ 和形状变量 $p$，普通 $y$ 导数不贡献。角常数约化。对角正交补用该稿角 Poincaré 使 $\|u/x\|\le C\|Mu\|$，故 (5) 也成立，取形状盒充分小使该补上 $T\ge1$，则 (6) 不变。以下物理谱带只对未加这份张量的原半平面证明。

若保持 $S=0$，这份位置扩张仍违反 t16w [混合转动 (1)][spin]。检验取二、三次横多项式，在 $x$ 正紧段的全部可能位置以外光滑截断。左侧零，右侧是严格正的 $\mu_{\rm pos}(z^4)+3x^4$。扩张也没有追求真实位置概率的逐份奇异性。这些差别禁止把此例用于否定实际 Ising 的全场唯一性。

[diagonal]: ../../20261211-conformal-locality/disk/diagonal.md
[target]: ../../20261211-conformal-locality/disk/velocity.md
[spin]: ../../20261211-conformal-locality/marginal/rotation.md

# 反对称真面权检出每个高度的严格差额

本页加强[动量稿 (1)](momentum.md)。不需对轨道平均，不需先在全部高度取等。采用该稿前提，c4-05 的[零高度三点 (1)–(2)][triple]、[局部通量 (1)][profile]、[镜奇上盖 (1)][mirror]、[伸缩通量 (4)、(6)][trace]，以及 c4-03 的[分离双通量 (2)][pair]。下文只在真实面能量的 Hilbert 空间中作正交投影，不用相对梯度入域。

对任意实际切线 $X$、任何一个 $t>0$，有仅依上游常数的 $c>0$ 和有限 $N\ge2$，使
$$
    \boxed{\qquad t^5\big(J_X(t)-L_X(t)\big)
                       \ge c\,\big(t^6 b_X(2t)\big)^N .\qquad}    \tag{1}
$$
这里 $J_X,L_X$ 分别是真面法向能量的二次矩及其质量谱下盖。故每枚非尺度切线在**每个**高度都严格大于下盖。本页的严格差额只由迹二点下界产生，未判定它能否存在。

## 全面梯度的正交投影

令 $u_F=E[F\mid\xi]$。把向量写为面位置 $y$ 上的截面 $y\mapsto [F]_y$，内积是 $e_y$ 积分。先从有限和 $\sum f_i(y)[F_i]_y$ 作商和完备化，$f_i$ 光滑紧支，$F_i$ 有界、正高度、紧支。以下极限都在这一完备空间 $\mathcal E$ 内。$\nabla u_F=([F]_y)_y$ 可以用面截断逼近，且
$$
               \|\nabla u_F\|^2=\langle u_F,A u_F\rangle .
$$
这是[法向正性 (1)][normal]。正高度预测是 $A^{1/2}$ 的型核，因它们包括 $e^{-sA}$ 作用于有界局部面函数的像。由闭性延拓 $\nabla$ 到 $\operatorname{Dom}A^{1/2}$。记 $\mathcal G=\overline{\operatorname{Ran}\nabla}$。

固定 $u=u_{\Theta_t}$，$\partial_j u$ 表把应力迹水平位置沿第 $j$ 轴平移的导数。由刚体法向一次权和 $\Theta$ 的标量性，
$$
        \langle y_j\nabla u,\nabla u_G\rangle
                    =\langle L_{y_j}u,u_G\rangle
                    =t\langle\partial_j u,u_G\rangle .             \tag{2}
$$
这里 $L_f=-\mathcal R_3(f)$，号数按[刚体公式][flux]。$y_j\nabla u$ 的范数有限由[位置上盖 (4)](gram.md)。严格地，在 $\Theta_t$ 周围取径向平均窗和同心壳代表。给定壳的条件均值可取绕中心旋转不变版本，或直接用分离配对。刚体旋转微分中径向窗只移中心，法向速度在中心为零，切向速度为 $-t e_j$。换成 $L$ 的负号即得 (2)。随后窗收至点，由[点插入 (1)][point]的上确界收敛和固定壳上[平方标定 (7)–(8)][square]的能量上盖传微分。

由质量谱，$A^{-1}\partial_j u$ 在 $A^{1/2}$ 型域内，因为对应谱乘子为 $\pm i p_j/E_p$。由 (2)，
$$
       R_j=y_j\nabla u-t\nabla A^{-1}\partial_j u
                       \quad\text{正交于 }\mathcal G .
$$
第二项就是投影。按[质量谱 (7)][mass]及 $d\nu=d\rho_0/2$，两个投影范数平方之和为
$$
   t^2\int\frac{d^2p}{(2\pi)^2}\int
               \frac{|p|^2m^4 e^{-2t E_p}}{E_p^2}\,d\nu(m)=L_X(t).
$$
因此无需[动量稿 (7)](momentum.md)的嵌入微分，也可得到
$$
                   J_X(t)-L_X(t)=\sum_j\|R_j\|^2 .                \tag{3}
$$

## 位置反对称的检验

给实光滑紧支 $a(y,z)$，支撑与 $y=z$ 隔正距。令
$$
                \omega(a)_y=G_y(a(y,\cdot)),
$$
$G_y$ 为[单点能量稿 (9)](gram.md)前的零高度向量。若 $a=f\otimes g$，即为 $f(y) G_y(g)$。以高度 $s>0$ 的向量逼近，由[零高度三点 (1)][triple]的强极限及[单点上盖 (8)](gram.md)知其在 $\mathcal E$ 中存在。一般权用互隔小片的有限分割及 Fourier 级数，两个位置带固定光滑截断，按同一上盖作强逼近。也可直接由 $\int V_y(a(y,\cdot),a(y,\cdot))\,d^2y$ 计算范数。

对任意有界正高度紧支 $F$，采用[伸缩通量稿][trace]的 $Q_F$，有
$$
  \langle \omega(a),\nabla u_F\rangle
                 =-\iint a(y,z)Q_F(y,z)\,d^2y\,d^2z .              \tag{4}
$$
确实先取 $f\otimes g$。正高度 $s$ 时配对为 $\langle L_f u_{T_{33}(g,s)},u_F\rangle$，由[分离双通量 (2)][pair]趋于 $-\langle C_{33}(f,g),u_F\rangle$。[伸缩通量 (4)][trace]给出右端。支撑分离时 $Q_F$ 局部可积，故 Fourier 逼近传到一般 $a$。

由 $Q_F(y,z)=Q_F(z,y)$，每枚 $a(y,z)=-a(z,y)$ 给出 $\omega(a)\in\mathcal G^\perp$。从而对这样的 $a$，
$$
 \boxed{\displaystyle
          \langle \omega(a),R_j\rangle
                 =-\tfrac12\iint a(y,z)(y_j-z_j)
                               Q_{\Theta_t}(y,z)\,d^2y\,d^2z .}       \tag{5}
$$
这里 $Q_{\Theta_t}$ 是条件三点与二点的平均核，区别于[单点能量稿](gram.md)的高度向量。若 (3) 为零，(5) 对全部分离反对称 $a$ 立即使该核在对角外为零。由[伸缩通量 (6)][trace]与[迹判据][criterion]可知本切线有尺度律。这已证明逐高度严格性。

## 定量

由相似换元只需取 $t=1$。置 $F=\Theta_1$，取单位尺度的一致有界壳代表。由[伸缩通量 (6)][trace]及迹二点非增，
$$
    -\iint |y-z|^2 Q_F(y,z)\,d^2y\,d^2z
        =4\pi\int_1^\infty (r-1)r b_X(r)\,dr
                         \ge c_* b_X(2).                            \tag{6}
$$
令 $d=|y-z|$，$s=1+\min(|y|,|z|)$。对 $0<l<1/8$，选择对称光滑掩膜
$$
   h_l(y,z)=\chi(l y)\chi(l z)(1-\chi((y-z)/l)),
$$
$\chi$ 径向，单位圆内一、二倍圆外零、值在 $[0,1]$。按[镜奇上盖 (1)][mirror]有一致的 $C,\delta>0$ 使
$$
                \iint (1-h_l)d^2|Q_F|\,d^2y\,d^2z\le C l^\delta .
                                                                    \tag{7}
$$
为核对，按 $d\asymp D,s\asymp S$ 二幂分档，面积组合至多 $C D^2 S^2$。$D\ll S$ 时一档至多 $C(D/S)^\epsilon S^{-p}$，其余至多 $C(S/D)^{1/2} S^{-p}$，取 $p>1$。只须和在 $D\lesssim l$ 或 $\max(S,D)\gtrsim l^{-1}$ 的档。

取 $a_j(y,z)=h_l(y,z)(y_j-z_j)$。对 $y$ 固定且 $|y|\le 2/l$，按 $d\asymp D\in[c l,4/l]$ 分档，权 $a_j$ 在该环的上确界加 $D$ 倍一阶导上盖为 $C D$。由[单点上盖 (8)](gram.md)，该环的 $G_y$ 范数至多 $C D^{-3/2}$。求和后取 $y$ 的二次范数，得
$$
                       \sum_j\|\omega(a_j)\|^2\le C l^{-5}.
$$
故由 (3)、(5) 及 Cauchy，
$$
      c_* b_X(2)\le C l^{-5/2}\sqrt{J_X(1)-L_X(1)}+C l^\delta .
$$
若 $b_X(2)>0$，取 $l=c b_X(2)^{1/\delta}$，$c>0$ 充分小，使用 $b_X(2)$ 一致上盖即可吸收末项。于是 (1) 可取 $N=2+5/\delta$。本页仍未在原格取得使 (1) 左端为零的估计。

[triple]: ../../../20261211-ising-c4-05/energy/triple.md
[profile]: ../../../20261211-ising-c4-05/energy/profile.md
[mirror]: ../../../20261211-ising-c4-05/energy/cancellation.md
[trace]: ../../../20261211-ising-c4-05/energy/trace.md
[pair]: ../../../20261211-ising-c4-03-even-channel/plane/pair.md
[normal]: ../../../20261211-ising-c4-05/energy/normal.md
[flux]: ../../../20261211-conformal-locality/choice/comparison/flux.md
[point]: ../../../20261211-conformal-locality/local/point.md
[square]: ../../../20261211-ising-c4-05/energy/square.md
[mass]: ../../../20261211-conformal-locality/choice/comparison/mass.md
[criterion]: ../../../20261211-conformal-locality/stress/trace.md

# 反向零旋转与整枚抛物线的混合式

本端 ising-c4-02，Lacia。沿用 [本端双代表](disjoint.md)、[额外四分之一阶](quarter.md)、[反向谱稿](shear.md) 和 [07 反向旋转](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md) 的共同前提。后者的紧支剖面混合式在本页作为输入。仍用伸缩不变概率直积分和增广网。条件推导，独立复核待做。

## 结论

令 $x,c$ 为 [07 反向旋转 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#记号及结论) 的右、左楔推进 Gaussian 测试，允许复张成及核乘固定指数。$N$ 作用为保持 $v$ 的零旋转，$a=P_u,b=P_v$，$[N,b]=ik$，$N,a$ 强对易。$H_f=bG_f$，$Q_*=H_{y^2}=b(Y^2+\kappa)\le Q$。对实 $f\in C_c^\infty(\mathbb R)$ 有
$$
 \boxed{\quad
       (1+a)^{-r} H_f x,\ (1+a)^{-r}H_f c\in\operatorname{Dom}N
                            \qquad(r>1/4).\quad}                     \tag{1}
$$
取 $1/4<r\le1/2$。则下式中 $N H_f x$ 可通过 (1) 与 $Q_*c$ 配对，另一槽同理，
$$
 \boxed{\begin{aligned}
   &\langle Q_*c,N H_f x\rangle+\langle N H_f c,Q_*x\rangle
    -\langle Q_*c,H_f Nx\rangle-\langle H_f Nc,Q_*x\rangle\\
   &\hspace{44mm}
             =\langle c,H_{y^2 f'-2y f}x\rangle .
 \end{aligned}}                                                     \tag{2}
$$
这给 $[Q_*,[N,H_f]]$ 的混合式。如果另有 $\kappa=h$，可换为真实截锥 $Q$。下文不假定 $Q_*x$ 在 $N$ 的半阶域内。

## 有界原函数

令 $l$ 实光滑有界且 $l'$ 紧支。对上述 $x$，
$$
               H_l x\in\operatorname{Dom}(1+a)^{1-r}
                                      \qquad(1/4<r\le1/2).          \tag{3}
$$
[四分之一阶 (4)–(8)](quarter.md#固定横壳的法向细化) 的固定紧窗证明适用。说明小差异。令 $l_L=l\chi(\cdot/L)$。在 $\operatorname{Dom}b$ 上，$H_{l_L}\to H_l$ 强成立，因共同谱有界收敛。$l_L'\to l'$ 在 $L^2(dy)$ 中强收敛，故 (5) 式所用的正半射线 $T_{yv}$ 真空波在两纵窗固定时有 Hilbert 极限，见 [07 变宽说明](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#两种截断)。先取此极限后才作 Tomita 图恢复。阶跃在全横向统一的中央间隙过渡，故 $\rho' T_{uv}$ 在每个有限横截断时均可消去。粗细法窗变换只用 $l',l''$，已紧支，其他图误差只用 $\|l\|_\infty$ 的 $b$ 上盖。因此 (3) 成立。

特别地记
$$
           K_{l,\delta}=-\int\lambda'_\delta(u)
                         e^{iua} H_l e^{-iua}\,du ,
$$
$\lambda_\delta$ 如 [分离稿 (4)](disjoint.md#法向磨光)。用
$\|H_l(e^{-iua}-1)x\|\le C|u|\|b a x\|$ 移去其内平移，余下为 $ia\widehat\lambda(\delta a)H_l x$，故
$$
          \sup_{0<\delta<1}\|(1+a)^{-r}K_{l,\delta}x\|<\infty .     \tag{4}
$$
反端同样成立。

## 带权的旋转导数

固定 $r\in(1/4,1/2]$，记 $W_r=(1+a)^{-r}(1+b)^{-1}$。取 [分离稿](disjoint.md) 的扩楔 $W(4\delta,-4\delta)$、$A_\delta$、$x_\delta$、$A_{0,\delta}$、$x_{0,\delta}$ 及 $D'_\delta$，阶跃宽度和法窗宽度都取 $\delta$。令 $F$ 为
$$
     F=\int\lambda_\delta(u)\zeta(\delta v)f(y)T_{vv},\qquad
                  w_\delta=F x_\delta .
$$
$w_\delta\to H_f x$，见 [分离稿 (13)](disjoint.md#局部流的交换)。证明
$$
                  \sup_{0<\delta\ll1}\|W_r N w_\delta\|<\infty .    \tag{5}
$$

首先 $F N x_\delta$ 一致有界，如 [反向谱稿 (5)](shear.md#两参数局部逼近) 末段，把 $N$ 移过推进积分即可。紧流协变给 [07 旋转式 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转) 的三个项。

* 第一项是 $K_{l,\delta}$ 的局部版本，$l'=y f'-f$。作用于 $x_\delta$ 后与 $K_{l,\delta}x_{0,\delta}$ 相差有界，由 [分离稿 (6)、(12)–(13)](disjoint.md) 及上节的有界原函数说明。又 $\|b(x_{0,\delta}-x)\|=O(\delta)$，这是扩楔中心位移至多 $C\delta e^{|s|}$ 在原 Gaussian 积分中的图估计，见 [四分之一阶 (3)](quarter.md#紧平移的图界)。由于 $K_{l,\delta}$ 有 $C\delta^{-1}b$ 上盖，可换成 $K_{l,\delta}x$，再用 (4)。
* 最后一项有 $\delta\zeta'(\delta v)y f(y)T_{uv}$，范数一致有界。具体地对真空，$T_{uv}$ 的权 $C ab$ 在 $\delta a$ 和 $b/\delta$ 的迅降下被吸收，$db\,dk\,dM/b$ 的平方积分一致有界。对 $x_\delta$ 仍用正、负半片代表交换。此步与 [反向谱稿](shear.md#两参数局部逼近) 相同。
* 中间项为 $v f'(y)T_{vv}$。记正负半片的真空波为 $j_\pm$。在 $x_\delta$ 上，该项除符号外是 $D'_\delta j_++ A_\delta j_-+O_D(\delta^D)$，由 [分离稿 (13a)](disjoint.md#局部流的交换)。两波的系数均受
$$
           C_m(1+\delta a+\delta b+|k|)^{-m}
$$
    控制。因为 $v$ 乘阶跃再乘远截断，两次纵导数的一次范数一致有界，故 Fourier 的 $b^{-2}$ 与 $T_{vv}$ 相消。令 $M=\sqrt b\,z$，则
$$
 \|W_r j_\pm\|^2\le
     C\int_0^\infty \frac{db}{\sqrt b\,(1+b)^2}
       \int_0^\infty (1+z^2/2)^{-2r}dz
       \int_{\mathbb R}(1+|k|)^{-2}dk <\infty .
$$
    这一步只需 $r>1/4$。

为把权穿过最后一组有界代表，记 $A=A_\delta,D'_\delta$ 中任一算子。$A$ 以及与 $a,b$ 的单次和混合两次交换子一致有界。原紧测试的群导数移过 Gaussian 推进时只多付固定指数，虚位移后的核也如此，楔模反射对平移仍为几何作用。这些界使 $A^*$ 在 $(1+a)(1+b)$ 及 $(1+b)$ 的图域一致有界。由 Hilbert 尺度插值在 $(1+a)^r(1+b)$ 图上也一致有界，故
$$
                   \|W_r A j\|\le C_r\|W_r j\| .
$$
亦可直接先在谱截断上对 $(1+a)^z(1+b) A^* (1+b)^{-1}(1+a)^{-z}$ 用三线估计。以上即证 (5)。

## 去掉纵向权

先在 Poincaré 光滑向量上作分布配对，由 (5) 及 $w_\delta\to H_f x$ 得 $W_r N H_f x$ 由一个 Hilbert 向量表示。具体地，$N W_r$ 在该测试域作用合法，因为 $a$ 与 $N$ 强对易、$[N,(1+b)^{-1}]=-ik(1+b)^{-2}$。把 $x$ 换成 $(1+b)x$ 仍为同类测试，平移微分带一个固定指数，故
$$
          W_r N (1+b) H_f x\quad\text{由 Hilbert 向量表示}.
$$
减去 $i W_r k H_f x$ 即给 $(1+a)^{-r}N H_f x$。这里 $kH_f x$ 为向量，由 $[k,H_f]=-i H_{f'}$。若直接测在紧支光滑群卷积的向量 $z$ 上，可在 (5) 的极限式内将 $N W_r z$ 与 $(1+b)H_f x$ 配对，再由 $(1+b)N W_r z=N(1+a)^{-r}z-ik W_r z$ 得同一结论。该测试域为 $N$ 的算子核，故 (1) 成立。

## 混合式

取 $g_j(y)=y^2\chi(y/j)$，$\chi$ 为实光滑紧支窗，在零附近为一。取 $0\le\chi\le1$。则 $H_{g_j}\to Q_*$ 在 $\operatorname{Dom} Q$ 上强成立，因共同谱支配。$H_{g_j}x$ 在 $\sqrt a$ 图中一致有界。事实上 $|g'_j|^2\le C y^2$，按 [跨楔二次域 (3)](../review/domain.md#对截断抛物线使用二重对易子) 的证明，
$$
       \|\sqrt a H_{g_j} x\|^2
             \le \|a x\|\|Q^2 x\|+ C\langle x,Qx\rangle .
$$
同样适用于 $c$。故在 $(1+a)^r$ 图中弱收敛至 $Q_*x,Q_*c$。

[07 的混合等式 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#记号及结论) 取 $g_j$ 在外对易子槽，固定 $f$ 在内。前两项的 $N$ 半阶配对恰等于
$$
 \langle(1+a)^r H_{g_j} c,N(1+a)^{-r} H_f x\rangle,
 \qquad \langle N(1+a)^{-r}H_f c,(1+a)^r H_{g_j} x\rangle .
$$
这可按 $N,a$ 的联合谱截断验证。由 (1) 及图弱收敛，两式各自有极限。其余两项由普通强收敛得到极限。右侧剖面在 $j$ 足够大时已经等于 $y^2 f'-2y f$。故得 (2)。

该推导只容许一个槽使用整枚抛物线。第二个槽同时放开时，(5) 的上盖含横窗导数和支撑大小，尚无一致估计。

# 固定幂次以上的非振荡

本页是实解析梯度轨道非振荡方法的一项扰动推论，用于[原格慢轨道](limit.md)。引用 Yinan Ding 的预印本 [Non-oscillation of real analytic gradient trajectories，v1][D] 第 2–10 节。按惰性验证，以该稿所用的可定义几何、几何约化、势分组、长度估计和选半径引理为候选输入。下面只证明改动方程后所需的增量。原文定理 1.1、1.2 处理精确方程，不能直接用于有误差的分块轨道。

## 一个有误差的过线结论

用 $\mathbb R_{\rm an,pow}$ 中的可定义性。设原点附近的 $F$ 和正定对称度量 $g$ 实解析。令 $x$ 为一条 $C^1$ 曲线，$x(t)\to0$，在尾部 $x\ne0$ 且 $\dot x\ne0$。设固定 $M\ge1$，
$$
       \left|\dot x+\nabla_g F(x)\right|
                        =o\big(|x|^M|\dot x|\big).                 \tag{1}
$$
若 $O$ 是原点附近的可定义开集，沿某列 $t_i\to\infty$ 有
$$
              \operatorname{dist}(x(t_i),O^c)\ge c|x(t_i)|^M,
                                                        \quad c>0, \tag{2}
$$
则 $x(t)\in O$ 最终成立。特别，对任一原点附近 Lipschitz 的可定义函数 $P$，或者 $P(x(t))$ 最终严格同号，或者 $P(x(t))=o(|x(t)|^M)$。后一种情形仍允许无限次变号。

以下的式号带 D 前缀时指[所引预印本][D]。为方便逐处检查，沿用该稿的字母。唯一的动力学改动有两处，分别是 D(5.7) 和 D(9.6)。

## 法向半径不会始终低于精度

反设 $x$ 不最终在 $O$。按[D 第 3 节][base]命题 3.1 的证明，取 $O_0=O$，时间超滤子同时含所有尾部和 (2) 所在时间集。该节只用 $C^1$ 曲线和度量的几何，未使用梯度方程。得到可定义图 $P(b)$ 及 $g$ 正交归一法标架 $N(b)$，使
$$
              x=P(b)+N(b)u,\qquad \rho=|u|\to0 .
$$
基底 $b(t)$ 最终对每一可定义集的归属固定，趋向满维类型 $\mathfrak q$。当基底维数 $k>0$，对每个更低维非空闭可定义集 $Z$ 有 $\rho=o(d_Z(b))$。该稿已排除下列两件事。

1. 对基底上某个正可定义函数 $h$ 有 $u/h(b)\to v\ne0$。
2. $\rho$ 最终为正，$u/\rho$ 收敛且 $(b,\rho)$ 对每个可定义集的归属最终固定。

先设 $k>0$。取 $Z=\{0\}$，因 $|P(b)|\ge|b|$，有 $|x|\sim |P(b)|$。写
$$
                         l_0(b)=|P(b)|^M .
$$
则
$$
                         \limsup \rho/l_0(b)>0 .                    \tag{3}
$$
否则 $|x-P(b)|=o(|x|^M)$，从 (2) 得沿所选时间集最终有 $\operatorname{dist}(P(b),O^c)\ge(c/2)l_0(b)$。这是可定义的基底条件，故在整条尾上成立。于是 $x$ 最终在 $O$，矛盾。

## 速度估计仍然成立

在[D 第 5 节][velocity]的球面坐标 $a=\rho$ 或球内坐标 $a=h(z)$ 下，记 $x=T(q,y)$，参数为 $q$，纤维为 $y$，$F_T=F\circ T$。只要沿所用曲段
$$
                  a\gtrsim |x|^M ,                                 \tag{4}
$$
就仍有 D(5.7)，允许统一放大常数 $C_*$。事实上，D 引理 5.1 仅是度量估计。写
$$
         d=a^{-2}|\nabla_y F_T|,\qquad
         V_\xi=\sum_\mu |D\xi_\mu(q)[\dot q]| .
$$
名单 $\xi$ 包含参数本身，因此 $V_\xi\ge|\dot q|$。由 D(5.6) 得
$|\dot x|\asymp |\dot q|+a|\dot y|$。原方程多出的速度，换到这套坐标后记为 $(E_q,E_y)$，满足
$$
          |E_q|+a|E_y|\le o(a)(|\dot q|+a|\dot y|).
$$
对精确梯度速度 $(\dot q-E_q,\dot y-E_y)$ 用 D(5.7) 的点态推导。因 $a\|D\xi\|=o(1)$，将 $V_\xi$ 从精确速度换为实际速度最多多出 $o(1)(|\dot q|+a|\dot y|)$。竖向相对误差的 $1/8$ 在该推导中来自趋零系数，可先取 $1/32$。于是吸收 $o(1)|\dot y|$ 后有
$$
 \begin{aligned}
   |\dot q+B^{-1}D_q F_T|&\le C_*a(d+V_\xi),\\
   |\dot y+a^{-2}\nabla_y F_T|&\le d/8+C_*V_\xi .                  \tag{5}
 \end{aligned}
$$
其中 $B$ 为水平主度量。这正是[D 引理 6.1 和命题 7.1][length]对曲线要求的全部条件。常数在固定坐标和充分晚的实际时间上统一。

若基底维数零，则 $\rho\asymp|x|$，球面坐标有 (4)，参数就是 $\rho\downarrow0$ 的正侧类型，此处只需趋零。由命题 7.1 得角方向收敛。单实变量的可定义性给第二件被排除的事。以下 $k>0$。

若存在正可定义函数 $h$ 使 $0<\limsup\rho/h(b)<\infty$，则沿基底类型 $h\gtrsim l_0$，否则违背 (3)。按 D(4.2) 和引理 5.2，用固定大闭球装下整条尾部，$h(z)\sim h(b)$，故 (4) 成立。命题 7.1 给 $y$ 极限，D(5.8) 遂给 $u/h(b)$ 非零极限，亦不可能。

于是可用 D(4.3)–(4.5) 的上、下两类与满维球面参数类型 $\mathfrak p$。特别，$l_0$ 属下类 $\mathcal L$，即 $\limsup\rho/l_0=+\infty$。对任一 $l\in\mathcal L$，在[D 命题 8.2][radius]选比较半径之前，先把输入换为 $\max(l,l_0)$，仍在下类。得 $h=C H_\lambda>\max(l,l_0)$。这样球面部分 $\rho\ge h(b)$ 和球内部分 $a=h(z)\sim h(b)$ 都有 (4)，即便后者中 $\rho$ 回到零也成立。


## 球内过线的鲁棒性

还需控制在球外得到的分组水平延入球内后的过线方向。[D 第 9 节][extend]中把 D(9.6) 改成下式，其余定义保持。写 $r$ 为该节的比较半径，$H=\widehat F-m$ 为球内势减所选水平，$\widehat v=-\widehat g^{-1}D\widehat F$，$|(s,t)|_r=|s|+r|t|$。要求
$$
   H=0,\quad |\zeta|_r\le r|\widehat v|_r
                       \quad\Longrightarrow\quad
                   DH[\widehat v+\zeta]<0 .                       \tag{6}
$$
对所有 $|y|\le2$ 和所有这样的 $\zeta$ 量化仍是关于 $(z,r,\lambda)$ 的可定义条件，因而可放入命题 8.2 的有限名单中。

说明 D 命题 9.1 的有限选择仍给出这一加强。对每个满足 D(9.2) 的固定 $\lambda$，按该稿 D(9.7)–(9.8) 的选择，记分组间隙除 $r^2$ 为 $w>0$，水平速度为 $V$，$Z=\widehat v-(V,0)$。在 $H=0$ 上有
$$
        d\ge c w,\qquad rd\le4|Z|_r,\qquad
        DH[\widehat v]\le-c'|Z|_r^2.
$$
第一项是球内临界值回避，后两项是 D(9.9) 后的度量估计。D(9.7) 对有界坐标函数 $z_i$ 给 $|V|=o(w)$。将 D(9.9) 用在任意 $|Y|_r=1$ 的方向上还给出
$$
     |DH[Y]|\le C|Z|_r+o(rw)\le C'|Z|_r,\qquad
     r|\widehat v|_r\le r|Z|_r+o(rw)=o(|Z|_r).
$$
因此 (6) 的扰动贡献为 $o(|Z|_r^2)$。这些估计在该节指定的参数类型上对零水平的纤维点一致，有限候选水平无需增加。对实际曲线，(1)、(4) 及 D(5.6) 给 $|\zeta|_r=o(r)|\widehat v|_r$，故所选球内水平仍只能向下穿过。

## 返回原曲线

现在依[D 第 10 节][excursion]，球面部分用 (5)，各组内 $\log(\rho/h(b))$ 的变化与一项固定符号的积分之差有共同上盖。若先大幅上升再大幅回落，必有先正速率组后负速率组。分开它们的一个水平满足 D(9.2)。球内用 (6)，球面和球内在 $\rho=h(b)$ 处数值相同，两侧均只能向下过线。这使每次大起落花掉一条不能再次向下穿过的水平。有限多条不足以容许无穷次这种起落。因 $\limsup\rho/h=+\infty$，必有 $\rho>l(b)$ 最终成立。对任意正倍数同做，得到 $\rho/l\to\infty$ 对每个 $l\in\mathcal L$ 成立。

于是 $(b,\rho)$ 趋向 $\mathfrak p$，$\rho>0$ 且 (4) 在整条尾部成立。再次由命题 7.1 得 $u/\rho$ 收敛，违反命题 3.1 的第二个排除。证得 (2) 的过线结论。最后对 $P>0$ 与 $P<0$ 各用一次，利用 Lipschitz 上盖即得判号版本。

这个扰动论证只需固定的 $M$，没有给出误差扰动下对任意薄可定义集的最终归属。

[D]: https://arxiv.org/abs/2612.21513v1
[base]: https://arxiv.org/pdf/2612.21513v1#page=6
[velocity]: https://arxiv.org/pdf/2612.21513v1#page=11
[length]: https://arxiv.org/pdf/2612.21513v1#page=15
[radius]: https://arxiv.org/pdf/2612.21513v1#page=20
[extend]: https://arxiv.org/pdf/2612.21513v1#page=21
[excursion]: https://arxiv.org/pdf/2612.21513v1#page=23

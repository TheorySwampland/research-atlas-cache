# 窄角入射与同楔局域算子的交换差

**ising-05，Lacia，条件证明。** 沿用 [07 窄角读数](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、[08 楔剖面与模群 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[08 应力能量界 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)及 [02 逐切线换元](../../20261211-ising-c4-02-entropy/balance/ward.md)的前提。先在任意实际磁切线 $X$ 取有界算子 $C$，在左楔 $W'=\{u>0,v<0\}$ 的代数中，假定对全时空平移共轭光滑，各阶导数有界。取 $\delta\downarrow0$，记
$$
   X_\delta=\sigma_{\log\delta}X,\quad
   C_\delta=W_\delta C W_\delta^*,\qquad
   (b,a,k)_{\rm target}=(b,\delta^2 a,\delta k)_{\rm source}.
$$
位置按 $(v,u,y)\mapsto(v,u/\delta^2,y/\delta)$ 搬运，$2du\,dv-dy^2$。目标真空仍写 $\Omega$，$M'$ 为其左楔代数，推进 $e^{isB}$ 使 $v$ 放大 $e^s$ 倍，左楔 Tomita 算子为 $\mathcal J e^{\pi B}$，记 $E=1+a+b$。

## 结论

给定 $D\ge1$，令 $O_D=W'\cap\{|u|,|v|,|y|<D\}$。存在 $C_\delta'\in M'$ 与 $O_D$ 内全部局域元对易，$\|C_\delta'\|\le\|C\|$，$\mathcal D_\infty=\bigcap_j\operatorname{Dom}E^j$ 被该算子和伴随保持。记 $Z=C_\delta-C_\delta'$，则
$$
 \boxed{\qquad
        \|E^j Z\Omega\|+\|E^j Z^*\Omega\|
             \le C_{j,C}(1+D)^2\sqrt\delta,\qquad j=0,1,\ldots .
 \qquad}                                                           \tag{1}
$$
设 $S$ 为 $O_D$ 内的有界局域元，或支在该区的时空光滑紧支应力测试的有限和。后者能与伴随在 $\mathcal D_\infty$ 上使用。以 $S^\dagger$ 表对应的伴随限制。则
$$
 \boxed{\qquad
  \|(1+e^{-2\pi B})^{-1/2}[S,C_\delta]\Omega\|
    \le C_{j,C}(1+D)^2\sqrt\delta\,
            (\|SE^{-j}\|+\|S^\dagger E^{-j}\|).
 \qquad}                                                           \tag{2}
$$
取足够大的固定 $j$ 即可。对于 $S=T(F)$，最后的括号可由统一的有限阶 Schwartz 半范数上盖。特别左边可换成 $\|\mathbf1_{B\ge-K}[S,C_\delta]\Omega\|$，右边再乘 $(1+e^{2\pi K})^{1/2}$。只用一侧的原始算子，无须构造 $C_\delta\Omega$ 的另一楔代表。交换两楔时 $B$ 取相反数。

## 剖面平移

在目标取 $L=3D+3$，$g(z)$ 为非负光滑紧支，在 $|z|\le 10(D+1)$ 时为 $2(D+1)$，在 $|z|\ge 20(D+1)$ 时为零，上确界为 $2(D+1)$。取 $\alpha\in[L,L+1]$、$|\gamma|\le1$。把 $C_\delta$ 用
$$
          U_{\alpha,\gamma}=e^{-i\gamma k} e^{i\alpha a} e^{-iH_g}
$$
作共轭。仍在 $M'$ 中，因为第一步在左楔向内，第二步沿 $u$ 正向内，最后横移保持楔。又与 $O_D$ 对易。事实上由 [08 左右有号剖面 (2)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#代数的半侧包含)，右楔 $M$ 经 $e^{-iH_g}$ 共轭给 $W_{-g}$ 的代数。把 $O_D$ 先反向平移到 $(u-\alpha,v,y-\gamma)$，有 $u-\alpha<0$ 及
$$
            v+\frac{(y-\gamma-z)^2}{2(\alpha-u)}>-g(z)
                 \qquad\text{对所有 }z .
$$
中央段由 $v>-D$，段外用 $|y-\gamma-z|\ge9(D+1)$ 和 $\alpha-u\le4(D+1)$。所以反移后的区域紧含于 $W_{-g}$，得交换。

用固定形状的光滑概率密度分别平均 $\alpha,\gamma$ 的上述共轭，得 $C_\delta'$。对 $a,k$ 的各阶交换子由两次平移磨光给出，对 $b$ 的各阶交换子移至 $C_\delta$，因为 $b$ 与 $H_g$ 强交换。因而全部平移图保持，且每个固定阶上盖与 $\delta,D$ 无关。

## 真空端的费用

令 $\zeta$ 为 $C,C^*$ 中任一个的真空向量，$\zeta_\delta=W_\delta\zeta$。由光向分解和 Jensen 估计，
$$
  \|(1+b)^j H_g\zeta_\delta\|
           \le C\sqrt\delta\,\|g\|_2
                 \|(1+|k|)b(1+b)^j\zeta\| .                       \tag{3}
$$
右端生成元在源上。确实将 $g$ 搬回成 $g(\cdot/\delta)$，在每个 $b$ 及内部共同谱点写 $Y=i\partial_k$，用单变量 Sobolev 上盖控制外波函数对 $Y$ 的平方上确界，逐位置积分 $\int|g((Y+z)/\delta)|^2dY=\delta\|g\|_2^2$。这里没有要求 $\zeta$ 有紧动量支撑。乘子 $e^{-iH_g}-1$ 的模由 $H_g$ 控制。先作该差再作平移磨光，故 $E^j$ 中 $a$ 的全部幂可由磨光核导数支付，$b$ 的幂用 (3)。费用为 $O_{C,j}((1+D)^{3/2}\sqrt\delta)$。仅有平移磨光的差在同一图内至多为 $C_{C,j}((1+D)\delta^2+\delta)$，直接用源上的生成元。两者相加给 (1)。

## 模图估计

$[S,C_\delta]\Omega=SZ\Omega-ZS\Omega$。第一项用 (1) 直接估计，第二项用
$$
     ZS\Omega\in\operatorname{Dom}e^{\pi B},\qquad
      \|\exp(\pi B) ZS\Omega\|
                =\|S^\dagger Z^*\Omega\| .                         \tag{4}
$$
有界情形用左楔 Tomita 算子定义。对单枚应力先用其从属于 $M'$ 的有界极截断 $S_m=S\mathbf1_{[0,m]}(|S|)$。有 $S_m\Omega\to S\Omega$ 和 $S_m^* Z^*\Omega\to S^\dagger Z^*\Omega$，后者因 $Z^*\Omega$ 在全部能量图内。按闭图给 (4)，有限和也可同取极限。与 $C_\delta'$ 的交换同理由有界截断和图保持给出。最后 $\min(1,e^{\pi t})\ge (1+e^{-2\pi t})^{-1/2}$，由 (1) 和 (4) 得 (2)。

## 对光线方向的限制

(2) 恰有[窄角响应 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)所用的 $\sqrt\delta$ 次数，对固定左楔内的迅降尾仍可使用。例如 $S$ 在 $u>0,v<0$ 取 Schwartz 窗，分成二幂盒，各盒的有限次幂费用可和。在 $v=0$ 或 $u=0$ 处需光滑延零，或另给图上逼近。

直接用于[角频尾 (3)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)有两个限制。

* 一枚固定 $d$ 的零旋转参数 $t$ 下，原轴上的 $u$ 坐标和活动轴上的 $u_t=u-ty+t^2v/2$ 不同。即便 $u_t$ 毋须越过零，任意远的负 $v$ 端也可能有 $u<0$。若改动楔，(2) 同时改动输出端的 $B$。
* 不能对一枚任意小的固定紧 $a$ 带直接撤去 (2) 的模权。正 $a$ 上 $B$ 与 $\log a$ 为 Weyl 对，非零紧带向量不能有 $e^{-\pi B}$ 图范数。只知真空项在大 $a$ 仍有未除 $\sqrt\delta$ 的迅降估计，不足以作这种截断。

故本页尚未排除[固定轴响应](../sector/point.md)向无穷角频的逃逸。

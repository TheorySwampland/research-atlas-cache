# 二次剖面的反向零旋转正则性

本端 ising-c4-02，Lacia。引用 [四分之一阶](quarter.md) 全部条件及 [07 反向旋转 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转) 的紧流协变计算。取 $a,b,k,B,G=bY,N$ 如 07 该页，$N$ 保持 $v$，$Q_*=b(Y^2+\kappa)\le Q$。以下为候选推导。尚未达到 [07 角增量 (5)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md#剩下的是转动) 的排除门槛。

## 结果

对 [四分之一阶](quarter.md#结论) 中的推进 Gaussian 测试 $x$，
$$
             Q_*x\in\operatorname{Dom}|N|^r
                   \qquad(0<r<3/16).                               \tag{1}
$$
若 $g_R(y)=R^2g(y/R)$，其中 $g$ 固定、实光滑、紧支于 $1\le|y|\le4$，$R\ge1$，则
$$
 \|\mathbf1_{|N|\ge L}H_{g_R}x\|
       \le C_\epsilon \min\{R^{-1/4+\epsilon},
                                 (R/L)^{3/4-\epsilon}\}
                              \qquad(L\ge R^{4/3}).                \tag{2}
$$
第二项的区间可放宽，本文只需所列区间。首个 $R=1$ 的横窗可取任意光滑紧支函数。若再在正质量的偶扇区使用 [07 自旋 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计)，$J=MS=bN+kB-aG$，则
$$
         \frac{b}{1+b} Q_*x\in\operatorname{Dom}|J|^r
                  \qquad(0<r<3/16).                                \tag{3}
$$
这里可把 Gaussian 核乘固定指数，亦可取复线性组合。单角测试和紧窗的常数依赖没有作全域闭图延拓。

## 大横壳

首先将 [四分之一阶 (7)](quarter.md#大横壳的强尾) 加强。$g$ 非负时，
$$
         \langle x,H_{g_R}x\rangle\le C_\epsilon R^{-1/2+\epsilon},
         \qquad \|H_{g_R}x\|\le C'_\epsilon R^{-1/4+\epsilon}.        \tag{4}
$$
原来的证明中 $b>R^{-2+2\gamma}$ 可任意幂小。对余下的真空面波 $j_R$ 及外端 $Z_R$，在 $a\asymp L_0$ 的二幂带，质量长度给
$$
   \|\mathbf1_{a\asymp L_0}E^{-m}j_R\|
       \le C R^{5\gamma/4} L_0^{1/4}(1+L_0)^{-m} .
$$
$L_0\le C_0R^{-2+2\gamma}$ 时直接求和。其余带取 $C_0$ 足够大，方向宽至多 $C R^{-1+\gamma}L_0^{-1/2}$，故 $E^m Z_R$ 落到该带的范数至多 $C R^{-1/2+\gamma/2}L_0^{-1/4}$，见该稿的转动 Sobolev 估计。乘积在中间带每项至多 $C R^{-1/2+7\gamma/4}$，带数至多对数增长，大带另有 $(1+L_0)^{-m}$。任取小 $\gamma$ 即得第一式。

$x$ 在每个固定整数 $l$ 下属于 $\operatorname{Dom}Q^l$。为说明这点，先取紧局域平滑 $v=A_*\Omega$。选一枚足够大的截锥，其归一模生成元 $K=B-cQ$，见 [跨楔二次域](../review/domain.md#跨楔的二次域)。该页的模尾论证对 $B^j v$ 适用，给 $B^jv\in\operatorname{Dom}K^m$，任意 $j,m$。在 $B,K$ 公共域上，
$$
       B e^{itK}w=e^{itK}\big(e^{-t}B+(1-e^{-t})K\big)w .
$$
这由 $e^{itK}=e^{ic(1-e^t)Q} e^{itB}$ 的仿射群关系得到。代入 $w=B^jv$，右侧对 $t$ 有任意阶强导数，用闭图取导数得 $K^m B^jv\in\operatorname{Dom}B$，且 $B$ 将这些向量送回它们的有限张成。故此张成对 $B,K,Q$ 均稳定。再用 $Q e^{isB}=e^{-s}e^{isB}Q$ 积分，得到 $x$ 的结论。由 $0\le H_{g_R}\le C Q$ 及共同谱 Hölder，
$$
   \|H_{g_R}x\|^2
     \le \langle x,H_{g_R}x\rangle^{(l-2)/(l-1)}
             \langle x,H_{g_R}^l x\rangle^{1/(l-1)}
                       \qquad(l>2).
$$
以任意大 $l$ 得 (4)。有号窗用固定非负光滑稍大窗逐点支配即可。

## 两参数局部逼近

任取 $0<\gamma<1/20$，继续用 [四分之一阶 (3)–(6)](quarter.md#固定横壳的法向细化) 的扩楔、$x_{0,\delta}$、$x_\delta=A_\delta\Omega$、$D'_\delta\Omega=x_\delta$，以及 $s=\delta^{2\gamma}$、$l_R=c_0sR^2$。取 $1\le R\le\delta^{-3}$，$U=R^2/\delta$。令
$$
       F=\int\lambda_\delta(u)\zeta(v/U)g_R(y)T_{vv},
                     \qquad w_\delta=F x_\delta .
$$
则
$$
  \|w_\delta-H_{g_R}x\|\le C_\gamma\delta^{3/4-\gamma/2},\qquad
        \|Nw_\delta\|\le C_\gamma R\delta^{-1/4-\gamma/2}.            \tag{5}
$$

先证第一式。正负片交换给 [分离横窗 (13a)](disjoint.md#局部流的交换) 的变宽版本，阶跃取 $\rho_R(v)=\rho(v/l_R)$。正半片在扩楔内，负半片在该横窗上与 $A_{0,\delta}$ 严格类空。换阶跃的几何和 Gevrey 条件与 [四分之一阶 (5)](quarter.md#固定横壳的法向细化) 完全相同。$|v|\gtrsim U$ 的真空尾范数至多 $C U^{-1}(\delta U)^{-1/4}\|g_R\|_2\le C\delta$，见 [07 变宽 (4)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#两种截断)。因此 $w_\delta$ 距 $\int\lambda_\delta(u)H_{g_R}(u)x_{0,\delta}du$ 为 $O(\delta)$。该式中的 $e^{-iua}x_{0,\delta}$ 可换成 $x$，误差同阶，由 [四分之一阶 (3)](quarter.md#紧平移的图界)。对 $a\le\delta^{-1/8}$ 用平凡差商界 $C\delta^{7/8}\|H_{g_R}x\|$。对 $a\asymp L_0\ge\delta^{-1/8}$，因 $R\le L_0^{24}$，可在 [四分之一阶 (8)](quarter.md#合并) 的壳估计中固定 $m=32$，把那里的法窗宽取 $c/L_0$。得该带的 $H_{g_R}x$ 范数至多 $C L_0^{-3/4+\gamma/2}$。乘 $\min(2,C\delta L_0)$ 求和，得 (5) 第一式。这里按二幂带直接求和，没有取临界指数的全图范数。

由 [07 反向旋转 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转)，$i[N,F]$ 的三项分别涂抹
$$
   -\lambda_\delta\zeta(v/U)(y g_R'-g_R)T_{yv},\qquad
   -\lambda_\delta\zeta(v/U)v g_R' T_{vv},\qquad
    \lambda_\delta U^{-1}\zeta'(v/U)y g_R T_{uv} .
$$
只有第一项需要再用守恒。它的真空纵向尾至多 $C(\delta U)^{-3/4}\|y g_R'-g_R\|_2\le C R$。故第一项作用在 $x_\delta$ 上等于正半射线真空波经 $D_\delta'-A_\delta$ 后加 $O(R)$。在该波中按 [四分之一阶 (6)](quarter.md#固定横壳的法向细化) 把细法窗换粗法窗，余项是 $T_{yy}$ 体积和类空 $T_{yu}$ 项。横窗 $y g_R'-g_R$ 在尺度 $R$ 的形状为 $R^2$ 乘固定紧支形状，正比该稿 $g'_R$ 多一个 $R$。故首项上界为 $C R(\delta s)^{-1/4}$。这个步骤只用真空波的守恒及半片交换，不需要为 $y g_R'-g_R$ 选择紧支原函数。

第二项直接分两半，真空 Fourier 纵窗由两次分部给 $C_m b^{-2}(1+l_R b)^{-m}$。与 $T_{vv}$ 抵消，余下质量有效长度 $O(\sqrt{b/\delta})$，范数界为 $C(\delta l_R)^{-1/4}\|g_R'\|_2\le C R(\delta s)^{-1/4}$。第三项两端都在远尾，纵窗变换为 $C_m(1+U b)^{-m}$ 上盖。$T_{uv}$ 权为 $C ab$，范数至多 $C(\delta U)^{-5/4}\|y g_R\|_2\le C R$。这些有限阶误差的涂抹半范数对 $R\le\delta^{-3}$ 仅有固定幂损失。

最后 $F N x_\delta$ 一致有界。因 $N$ 可移入推进卷积，移过扩楔推进后是原测试的 Poincaré 导数乘若干固定指数，系数一致有界。逐项应用第一式及 $|H_{g_R}|\le C Q$ 的上盖即可。用群导数与局部应力协变的乘积式，得到 (5) 第二式。

## 取反向谱带

对 $L\ge R^{4/3}$，取 $\delta=R/L$，使 $R\le\delta^{-3}$。由 (5)，
$$
   \|\mathbf1_{|N|\ge L}H_{g_R}x\|
       \le \|w_\delta-H_{g_R}x\|+L^{-1}\|Nw_\delta\|
       \le C_\gamma (R/L)^{3/4-\gamma/2}.
$$
有限尺度以 (4) 放大常数，得到 (2)。将 $y^2$ 按 [四分之一阶](quarter.md#合并) 作二幂分割。$R\le L^{3/4}$ 时用第二项，较大时用 (4)，两个几何级数合给
$$
         \|\mathbf1_{|N|\ge L}Q_*x\|
                    \le C_\epsilon L^{-3/16+\epsilon}.
$$
因此有 (1)。

## 加权自旋

以下在正质量扇区。写 $\psi=Q_*x$，$w=b/(1+b)$。$b\psi=Q_* bx$ 也满足 (1)。$B\psi,k\psi,G\psi$ 存在，$\psi,G\psi\in\operatorname{Dom}\sqrt a$，由推进权、横向共轭及 [跨楔半阶](../review/domain.md) 对 Gaussian 积分可得。这里 $G$ 与 $Q_*$ 强对易。

取 $P=\mathbf1_{L\le|J|<2L}$，$\chi_L=\chi(a/L)$，$\chi$ 为零附近取一、值于 $[0,1]$ 的光滑紧支实窗。令
$$
      \eta=\operatorname{sgn}(J)P w^2\chi_L^2\psi,\qquad
                         d=\|P w\chi_L\psi\| .
$$
则 $\|\eta\|\le d$，且
$$
      \|N\eta\|\le C(Ld+\sqrt L+1).
$$
事实上 $bN=J-kB+aG$ 于紧正质量带、有限自旋的光滑波上成立。$N$ 与 $a$ 强对易，故不需对 $\chi_L$ 求导，作用于 $w^2$ 给 $ik(w^2)'$。余项的 $w^2/b\le w$ 消去低 $b$ 的逆幂，$kB$ 项用 $k B\psi$ 有限，$a G$ 项用 $\|a\chi_L G\psi\|\le C\sqrt L\|\sqrt a G\psi\|$。$kB\psi$ 的存在由 $B\psi=Q_*(B-i)x$ 及横向共轭得到。在 $M$ 远离零、$|J|\le 2L$ 的带上先作分布演算，再放开 $M$，上述平方可积右端即给 $N$ 的算子域。具体地，在每一质量自旋纤维用保持 $a$ 的坐标，$N$ 是 $k$ 方向的一阶平移及实光滑相位，紧支光滑波为核。故弱导数给出上述强域陈述。

按该式的伴随次序在 $\eta,\psi$ 配对，
$$
  Ld^2\le |\langle N\eta,b\psi\rangle|+C
           \le C_r\|\eta\|^r\|N\eta\|^{1-r}+C
               \qquad(0<r<3/16).
$$
这里 $kB$ 项受 $\|kB\psi\|$ 控制，$aG$ 用两端各半阶，$[N,b]$ 与 $[G,a]$ 的 $ik$ 项也可单独用 $k\psi$ 控制。若 $d\ge L^{-1/2}$，上式给 $d\le C_r L^{-r}$，否则同一上界显然。去掉 $\chi_L$ 的尾由 $\sqrt a\psi$ 给 $O(L^{-1/2})$。取稍小的指数求和即得 (3)。

## 余项

(1) 的 $3/16$ 只是由 (4) 和局部旋转损失的一次优化。该方法尚未证明高自旋增量的平方为 $o(|t|)$，也没有把所列图域传至非平方可积的 $Z_p$。

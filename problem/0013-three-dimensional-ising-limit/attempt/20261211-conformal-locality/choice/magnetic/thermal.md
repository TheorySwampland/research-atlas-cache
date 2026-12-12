# 弱齐次场下偶响应的热首项与严格幂余量

固定三维最近邻临界原格。采用[全格热秩一](../../../20261211-tangent-uniqueness/thermal/rank.md)、[热臂下界](../../../20261211-tangent-uniqueness/scale/boundary.md)、[正场比较 (3)](../../../20261211-tangent-uniqueness/scale/spectrum.md)与[有缓冲图样比较](../../../20261211-tangent-uniqueness/fk/mixing.md)。记 $H>0$ 为真实均匀场，$m=m(H)$，$s=(Hm)^{-1/3}$，$g_r=\sqrt{G(re_1)}$，$q_r=g_r^2$，$v_r=r^3g_r$，$p_r=P(1,r)$，$\varepsilon=\sigma_0\sigma_{e_1}$，$L$ 为原格热泛函，$L(\varepsilon)=1$。半径可取整。记

$$
                e(H)=E_H\varepsilon-E_0\varepsilon .
$$

则 $e(H)\asymp p_s$。对任意支在 $Q_r$ 的翻号偶实函数 $F$，$1\le r\le s/C_0$，有某个统一的 $\eta>0$ 使

$$
 \boxed{\quad
  |E_H F-E_0 F-e(H)L(F)|
        \le C P(r,s)(r/s)^\eta \|F\|_{L^2(E_0)} .
       \quad}                                                        \tag{1}
$$

若 $F=\prod_{i=1}^n\sigma_{x_i}$，$n$ 偶，点对距离均至少为 $c_0 r$，则 (1) 右侧的二次范数可以换为 $g_r^n$，常数另依赖 $n,c_0$。于是由[分离磁积的热系数下界](../comparison/heat.md)，有相对误差

$$
 \boxed{\quad
           E_H F-E_0 F=e(H)L(F)[1+O_{n,c_0}((r/s)^\eta)] .
       \quad}                                                        \tag{2}
$$

特别地 $1\le |x|_\infty=r\ll s$ 时有

$$
   E_H(\sigma_0\sigma_x)-G(x)
       \asymp q_r P(r,s),\qquad
   E_H(\sigma_0\sigma_x)-G(x)
       =e(H)L(\sigma_0\sigma_x)[1+O((r/s)^\eta)] .                  \tag{3}
$$

常数倍上下界在全部 $1\le r\le s$ 成立，见下文。单独的二点热系数使用[热荷稿 (4)](../../../20261211-tangent-uniqueness/thermal/charge.md)，不依赖一般 $n$ 点下界。

## 由外向内逐壳加场

用下面的全宽界，取 $d<3/4,\ D<2$，

$$
      H v_l\le C(l/s)^{3-d},\qquad
       \frac{p_l}{p_s}\le C(s/l)^D
                      \qquad(1\le l\le s).
$$

第一式由 $H\asymp1/v_s$ 与滑动幂，第二式用热臂下界及准乘。关键是 $3-d>D$。

先将 $Q_s$ 以外加到 $H$，内部保留零场。外场先有限截断，以下所有估计对截断一致。之后把内半径由 $s$ 逐次减半，每次只在 $l<|i|_\infty\le 2l$ 上将原先的零场加到 $H$。每一步加场前后的全局密度相对 $E_0$ 之差记为 $W_l$，则它只读 $Q_l$ 外，均值零，且

$$
               E_0|W_l|\le C H v_l .                               \tag{4}
$$

事实上，沿本壳强度微分归一密度，导数的一次范数至多为该壳总磁化在当前场下的标准差。GHS 逐项上盖于原零场二点，故这一标准差至多 $C v_l$。对最初外部开场直接用两倍概率质量上盖，约定其为 $l=s$ 的一步，(4) 仍成立。

设热秩一余项的指数为 $\zeta$。对每一步在 $l\ge C_1 r$ 时用该稿 (1)，

$$
          |E_0[(F-L(F)\varepsilon)W_l]|
           \le C\,E_0|F|\,P(r,l)(r/l)^\zeta H v_l .
$$

对分离磁积，可先把每个站条件到以它为心、半径 $c_0r/8$ 的小盒边界，固定有界 $r$ 时直接略过。给出所有小盒外围后条件独立，乘积投影 $F_*$ 的上确界至多 $C g_r^n$，并且它与 $W_l$ 的配对及热系数不变，后者由热泛函的远窗定义。支撑扩大至 $2r$ 只需调整 $C_1$。将 $\zeta$ 缩到 $0<\zeta<3-d-D$。按准乘 $P(r,l)\lesssim P(r,s)p_l/p_s$，所以

$$
 \sum_{l\ge C_1r} P(r,l)(r/l)^\zeta H v_l
       \le C P(r,s)(r/s)^\zeta
                       \sum_{l\le s}(l/s)^{3-d-D-\zeta}
       \le C' P(r,s)(r/s)^\zeta .                                 \tag{5}
$$

右边是二幂求和。不能将从 $s$ 到 $r$ 的每一层都按两倍概率质量计算。

## 最近的场与单键的费用

先只看 $F=\varepsilon$。从 $Q_s$ 外至固定大半径为止，每次由热秩一稿 (2) 和 (4) 有

$$
                 |E_0[\varepsilon W_l]|\le C p_l H v_l .
$$

更近的有限个站有 $O(H)$ 费用，可归入首个固定壳。故 $e(H)\le C p_s$。更一般地，对余下半径 $l\le C_2r$ 的全部步骤，单键总变化至多

$$
             C\sum_{l\le C_2r}p_l H v_l
                     \le C p_r H v_r .                              \tag{6}
$$

这只用各壳在原格的零场密度，不假定中间有场模型也已满足热秩一。

对一般 $F$，最后一次把剩余半径 $l_0\asymp C_1 r$ 的球内场全部打开，开前的律记为 $\nu$。其在 $Q_r$ 内的密度相对原格由[有缓冲密度比较](../../../20261211-tangent-uniqueness/fk/mixing.md)一致上盖。令 $M$ 是剩余球内总磁化。非负背景下对 $u\ge0$，$\log E_\nu\exp(u(M-E_\nu M))\le C u^2 v_r^2$，因为沿该线的二阶导数由 GHS 上盖。因此

$$
       \left\|\frac{\exp(HM)}{E_\nu\exp(HM)}-1\right\|_{L^2(\nu)}
                                                  \le C H v_r .
$$

由 Cauchy，开最后一球对 $F$ 的费用至多为 $C H v_r\|F\|_2$，此处右边按零场。又 $|L(F)|\lesssim E_0|F|/p_r$，由 (6) 处理单键项。因为

$$
              H v_r\lesssim (r/s)^{3-d}
                  \lesssim P(r,s)(r/s)^{3-d-D},
$$

与 (5) 合并即得 (1)。

对于分离磁积，给每枚点保留前面同样的小盒。将最后一球改场分成两步。先改小盒以外，此时 $F$ 仍可用 $F_*$ 代替，代价至多 $C g_r^n H v_r$，热系数也有 $|L(F)|\lesssim g_r^n/p_r$。接着改小盒内场，**不能只固定外部记录便忽略外部边际的改动**。为此把新旧期望分别写成相应外边际乘相应条件磁化乘积。外边际总变差按 (4) 至多 $C H v_r$，旧条件乘积至多 $C g_r^n$。在共同给定的外部记录下，每站条件磁化改变至多 $C H\chi_r\le C g_r H v_r$，由[任意实场的二点上盖](../../../20261211-tangent-uniqueness/box/posterior.md)和小盒自由图增域得到。故新旧各腿都至多 $C g_r$，条件乘积之差为 $O(g_r^n H v_r)$。这完成 (1) 的分离版本。

## 真正的热振幅下界

取 $Q_s$ 内的两枚互隔、离原点均有固定比例距离的小立方，记其并为 $B$，总磁化为 $M_B$。由 GKS 只在 $B$ 加场并展开指数的非负协方差项，得到

$$
   e(H)\ge \frac{H^2}{2 E_0 e^{H M_B}}
                           \operatorname{Cov}_0(\varepsilon,M_B^2)
            \ge c H^2 s^6 q_s p_s\ge c' p_s .
$$

分母由 Wick 与 $H v_s\asymp1$ 一致上盖。两体窗逐点配对用[双臂分离](../../../20261211-tangent-uniqueness/thermal/separation.md)，固定短键对两枚宏观点的协方差至低为 $c q_s p_s$。于是有 (2) 及 $r/s$ 足够小时的 (3)。对余下 $c s\le r\le s$，把场下调至 $H'=c_*/v_r$，$c_*>0$ 固定充分小，使新长度为 $r$ 的足够大固定倍。由 GKS 下界至少为该较小场的二点变化，即 $c' q_r$。反向由 $E_H(\sigma_0\sigma_x)-G(x)\le m(H)^2$ 即得。

这里的严格幂消去是同一真实原格的两个不同磁场尺度与固定局部读数之间的比较，尚未给出 $L(F)$ 在两种测量半径间的极限。

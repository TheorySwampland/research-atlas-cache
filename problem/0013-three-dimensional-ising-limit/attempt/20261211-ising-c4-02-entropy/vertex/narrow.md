# 窄横动量能带在欧氏局部观测上的真空逼近

Lacia，ising-max-02。固定三维最近邻单位耦合精确临界零场无限体积自由态，切线采用 $K_X(1)=1$，$1/2<\alpha\le\beta<3/4$ 为滑动幂。用 t16v [交叉比 (3)][ratio]、[开壳 (1)][markov]、[锐面 (1)][sharp]、[片迹的条件比较][sub]、[单面重建 (1)][single]和[严格幂 (2)][upper]，Git blob 依次 2cfa8cc5bc79、ae9c695a8011、6c9d0da14851、01a57bbb6e68、f17aa8b04865、c839f45bd7e7。沿用各自候选前提。此处的能带比较不使用任何高自旋界或共形协变。

## 压缩

普通能量 $H$，$T_s=e^{-sH}$，$\mathcal H=L^2(\pi_X)$ 为零时面。横平移生成元 $k$。取任意有界欧氏读数 $F$，支在固定立方体的内部，欧氏时间在 $[-d,d]$，$d\ge1$ 可加大。定义有界算子
$$
       \langle u,A_F v\rangle
          =\mathbb E_X[\overline{u(X_d)}F\,v(X_{-d})],
                 \qquad A_1=T_{2d}.
$$
允许全部局部资料，包含内片的迹。横向平移立方不影响下列常数。对 $E\ge1,\ k_0\in\mathbb R,\ 0<\varepsilon\le1$ 令
$$
           P=\mathbf1_{\{H\le E,\ |k-k_0|\le\varepsilon\}},
                   \qquad \zeta=\frac{\alpha}{1+2\alpha}>\tfrac14 .
$$
则
$$
 \boxed{\quad
    \|P(A_F-\mathbb E_X(F)T_{2d})P\|
              \le C_d\|F\|_\infty
                          \min(1,(E\varepsilon)^\zeta).
      \quad}                                                       \tag{1}
$$
常数允许依赖固定立方大小，对切线、$E,k_0,\varepsilon$ 一致。取 $F$ 只在零时面的情形，用 $T_d$ 的两侧逆可得普通乘法压缩，另付 $e^{2dE}$。要比较一般的实时间算子仍需继续处理时间变量。

## 条件浓缩

先取 $F$ 实、中心化，$\|F\|_\infty\le1$。写 $F_x$ 是其沿横轴平移 $x$ 的版本。令 $L\ge1$，$r_0$ 为比原盒及 $d$ 大的固定常数，$r_j=2^j r_0$。当 $T=r_J\le L$ 时，对任一 $\pm 8T$ 平面有
$$
 \mathbb P\left\{\left|L^{-1}\int_0^L F_x\,dx\right|
               > C T^{-\alpha}+s\ \middle|\ X_{\pm 8T}\right\}
                           \le 2\exp(-cLs^2)
                       \qquad(s>0).                                \tag{2}
$$
可将盒中心欧氏时间设在零。取开壳 $r_j<\|x\|_\infty<2r_j$，以 $F^{(j)}$ 记给定该壳时 $F$ 的条件均值。由交叉比及片迹比较，
$$
                      \|F^{(j)}\|_\infty\le C r_j^{-\alpha}.
$$
确实内盒及壳的联合律相对于边际乘积的对数密度至多 $C r_j^{-\alpha}$，中心化即给此式。读数可先取有界柱函数后以条件期望逼近。开壳条件独立给
$$
     \mathbb E[F-F^{(j)}\mid\mathcal F_X(\|x\|_\infty>2r_j)]=0 .
$$
此式也可用内外严格余量，例如只给距中心大于 $3r_j$ 的资料。内端资料可在壳内再略放大，片迹由开邻域恢复。

分解 $F=(F-F^{(0)})+\sum_{j=1}^J(F^{(j-1)}-F^{(j)})+F^{(J)}$。第 $j$ 层差 $D_j$ 支于半径 $2r_j$，给定半径 $3r_j$ 外全部资料时均值零，且 $|D_j|\le C r_j^{-\alpha}$，首层用固定常数吸收。末项即 (2) 的偏差上盖。

固定 $j$。间距 $8r_j$ 的各份 $(D_j)_x$，给定远平面及先前诸份，仍有条件均值零。故任意实 $t$ 的条件指数矩按有界中心变量的凸性上盖逐个相乘。把 $[0,L]$ 中的中心按模 $8r_j$ 分类，用 Jensen 对剩余偏移平均，每组至多 $1+L/(8r_j)$ 份，得
$$
   \mathbb E\left[\exp\left(t L^{-1}\int_0^L (D_j)_x\,dx\right)
                      \middle| X_{\pm8T}\right]
           \le \exp\left(Ct^2 r_j^{1-2\alpha}/L\right).
$$
积分可在 $L^2$ 中取，或由平移的联合可测版本及 Fubini 得到。各层之间不需要独立，用条件 Hölder，倒指数按 $r_j^{1/2-\alpha}$ 归一化。因 $\alpha>1/2$，这些权的和有固定上界。因此层和指数矩至多 $\exp(Ct^2/L)$，优化 $t$ 得 (2)。这里计数的是每个壳尺度在一条线上可分隔的中心数，若只按末层的间距采样就损失小尺度的方差。

## 只在坏事件上向外移面

令 $u,v$ 为 $P$ 内单位向量，$Z=L^{-1}\int_0^L F_x\,dx$。设 $A$ 为 (2) 左端的事件。它只读欧氏时间 $[-d,d]$ 内的资料，虽然 (2) 的证明曾用更宽的壳。由 Markov 半群及 Jensen，
$$
   |u|^2\le T_{8T-d}|e^{(8T-d)H}u|^2 .
$$
把右边放在 $X_d$，用锐面及 (2) 得
$$
   \mathbb E[|u(X_d)|^2\mathbf1_A]
         \le 2\exp(16TE-cLs^2).
$$
在 $-d$ 及 $v$ 端同理。注意只对**原平均**的事件移动面，单个壳上的坏事件未必在这两面之间。对好事件保留 $\|u\|=\|v\|=1$，两部分用 Cauchy 得
$$
                 |\langle u,A_Z v\rangle|
                 \le C T^{-\alpha}+s+2e^{16TE-cLs^2}.
$$
取 $s=C_1\sqrt{TE/L}$，$C_1$ 固定充分大；$T$ 取与 $(L/E)^{1/(1+2\alpha)}$ 同阶的可用二幂值。若该值不足 $r_0$ 用平凡上盖。由此 $\|P A_Z P\|\le C(E/L)^\zeta$。

最后令 $L=c_0/\varepsilon$，固定 $c_0$ 小到 $2c_0<1/2$。若 $L$ 不够大可再用平凡上盖。因 $P$ 与平移酉对易，
$$
     \|P(A_F-A_Z)P\|\le2\varepsilon L\|P A_F P\|.
$$
这是先压缩再减去平移的中心相位，故右侧是待求的同一范数，可吸收。复值取实虚部即得 (1)。

## 非有界读数

若 $F$ 为固定次数 $l$ 的锐面磁窗乘积，时刻均在 $[-d,d]$，支在固定空间盒内，各窗上确界有共同上端，则 (1) 可换为
$$
           C_{d,l}(E\varepsilon)^\zeta
                           (1+|\log(E\varepsilon)|)^{l/2}
                        \qquad (0<E\varepsilon\le1/2) .             \tag{3}
$$
在定义 $A_F$ 时让 $d$ 比所有插入时刻多一固定正量。由二点核在平面可积及磁窗的次 Gaussian 矩，每个窗在统一常数倍的 $\sqrt{\log(1/(E\varepsilon))}$ 处截断，乘积的二次范数尾可令为 $O((E\varepsilon)^2)$。条件于任一边面后仍有相同上盖，因整个内盒与边面的分离比较；若原盒过大，使用固定比版本。对两面分别条件，以 Cauchy 得尾的算子范数上盖。例如 $\mathbb E|\bar u\,F_{\rm tail}v|$ 由 $\mathbb E(|u|^2|F_{\rm tail}|)$ 和 $\mathbb E(|v|^2|F_{\rm tail}|)$ 的几何平均控制。对截断乘积用 (1)，即得 (3)。

[ratio]: ../../20261211-tangent-uniqueness/box/posterior.md
[markov]: ../../20261211-tangent-uniqueness/box/markov.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[sub]: ../../20261211-tangent-uniqueness/fk/subplane.md
[single]: ../../20261211-tangent-uniqueness/fk/single.md
[upper]: ../../20261211-tangent-uniqueness/rigidity/upper.md

## 两个不同的带心

(1)、(3) 同样适用于 $P_1(A_F-\mathbb E_X(F)T_{2d})P_2$，两窗宽度至多 $\varepsilon$，中心 $k_1,k_2$ 任取。只须把平均的被积量乘模一相位，恰好抵消两个中心平移因子的商。(2) 的条件中心与上确界估计对实部、虚部仍成立；最后吸收用两端各自相对于中心的平移。因而并不要求 $k_1-k_2$ 随 $\varepsilon$ 消失。

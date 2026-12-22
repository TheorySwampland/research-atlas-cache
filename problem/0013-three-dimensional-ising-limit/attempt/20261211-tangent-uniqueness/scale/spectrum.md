# 正场磁化平方与原格动量之间的正测度

在临界最近邻原格上记
$$
  m=m(h),\quad \chi=m'(h),\quad z=m^2,\quad R=(hm)^{-1/3},\qquad
  Q_h(x)=\langle\sigma_0\sigma_x\rangle_h,\quad \Gamma_h(x)=Q_h(x)-m^2 .
$$
$h$ 为直接进入指数的均匀磁场。Fourier 变换取 $\widehat f(k)=\sum_x e^{-\mathrm i k\cdot x} f(x)$，动量空间为 $[-\pi,\pi]^3$，测度 $dk_*=(2\pi)^{-3}dk$。本页采用[全尺度平方泡及臂比较](../paper/statement.tex)，其证明状态随主稿。

令
$$
 p_h(x)=-\frac{\partial_h\Gamma_h(x)}{2m\chi},\qquad
                  \Pi_h(k)=\widehat p_h(k).
$$
则 $0\le p_h\le1$，$p_h(0)=1$，$\Pi_h$ 在动量空间是**概率密度**。存在 $\alpha>0$ 和有限 $A>3$ 使充分小的全部场、全部动量同时有
$$
 \boxed{\qquad
     c(1+R|k|)^{-A}\le R^{-3}\Pi_h(k)
                                \le C(1+R|k|)^{-3-\alpha}.
 \qquad}                                                           \tag{1}
$$
并且 $R^{-3}\Pi_h(v/R)$ 对 $v$ 一致 Lipschitz。高动量上界来自短距离融合与反射转移，所有固定放大频率上的严格下界来自一次非均匀场的半正定估计。静态临界谱密度 $g=\widehat G$ 的精确分解为
$$
                         g(k)=\int_0^1 \Pi_{h(z)}(k)\,dz               \tag{2}
$$
几乎处处成立，$h(z)$ 是 $m(h)^2=z$ 的唯一解。因而在一份联合概率中，$z$ 均匀，$k$ 服从原磁谱。条件于 $z$ 的典型频率为 $(h\sqrt z)^{1/3}$，其分布在每个固定相对频带具有一致正下界。

## 预备估计

沿用[正场估计](../field/positive-field.md)的 $\chi_r=\sum_{|x|_\infty\le r}G(x)$（该稿记作 $u_r$）和 $b_r=(r^3\chi_r)^{-1/2}$。由全尺度 $w_r$ 有界及 $\chi_r\asymp r^3 q(r)$，
$$
        h\asymp b_R,\qquad m^2\asymp q(R),\qquad \chi\asymp \chi_R . \tag{3}
$$
前两项先在 $h=b_s$ 应用 $m(b_s)\asymp\sqrt{q(s)}$，再用 $b_{2s}/b_s$ 有固定下界和单调性补齐。此时 $R\asymp s$。末项上盖用 $\chi\le m/h$，下盖在半径 $cR$ 中求和 $\Gamma_h\ge G-m^2$，取 $c$ 小。以下 $q,\chi_r$ 的半径取整，小于一时按一计。

对任意 $\ell\ge1$、$|x|_\infty\le\ell$，
$$
       0\le 1-p_h(x)=\frac{\partial_h Q_h(x)}{2m\chi}
                       \le C\min\{1,(\ell/R)^\gamma\}               \tag{4}
$$
其中 $0<\gamma<1$ 可取固定。确实，由 GHS 和 GKS 有 $0\le p_h\le1$。均匀场下 $\partial_h Q_h(x)/h$ 非负且非增，所以它不超过 $2[Q_h(x)-G(x)]/h^2$。由[混合电流融合 (1)](field.md)和全尺度平方泡，$Q_h-G\le C m^2(\ell/R)^\gamma$。再用 (3)。

还需要
$$
 \sum_x |x| p_h(x)\le C R^4,\qquad
       |\partial_h^j\Gamma_h(x)|\le C_j h^{-j}G(x)\quad(j=0,1,2).   \tag{5}
$$
按[删簇的正 Laplace 表示][deletion]，$\Gamma_{\sqrt s}(x)$ 关于 $s>0$ 完全单调，表示测度的总质量为 $G(x)$。这也可由有限图的表示和逐点耗尽得到，临界零场连续性排除质量丢失。于是 $-\partial_h\Gamma_h(x)\le C\Gamma_{h/2}(x)/h$ 且二阶导有同样的 $Ch^{-2}$ 上盖。结合[切面一阶矩](../core/surface.md)和 $R(h/2)\asymp R$ 得 (5)。这些界也允许逐项微分正场截断相关的可和行。行和等于 $\chi$ 可直接取大环面极限，该稿切面估计在大环面上同样控制第一矩，对紧正场区间一致。单站磁化的场导数由积分行和及局部极限得到。

## 非均匀场的矩阵正性

有限铁磁图、非负背景场下，对任意非负线性组合 $F=\sum_i a_i\sigma_i$，矩阵
$$
             T(F)_{ij}=-\kappa_{3,h}(\sigma_i,\sigma_j,F)
$$
逐项非负且半正定。前者用 GHS，后者用[绝对场的 Loewner 比较][loewner]。为完整起见，以下简述后者的推导。任意零场图、固定两站 $a,b$，矩阵 $D_{ij}=-\kappa_4(\sigma_a,\sigma_b,\sigma_i,\sigma_j)$ 半正定，因为任意实场方向上 $\operatorname{Cov}(\sigma_a,\sigma_b)$ 均在零场取最大值，见 [Ding–Song–Sun][DSS]。记 $d=G(a,b)>0$，则 $D$ 在 $a,b$ 上的主块为 $2d\left(\begin{smallmatrix}1&d\\ d&1\end{smallmatrix}\right)$。用 $(1+\sigma_a)(1\pm\sigma_b)/(1\pm d)$ 计算两种条件协方差 $C^\pm$，可得此主块的 Schur 补恰为 $(1-d^2)(C^- - C^+)/2$。加两枚辅助站 $a,b$ 及一条正的 $ab$ 键，让它们对原图的键强分别为 $(H+J)/2,(H-J)/2$，$H\ge |J|$ 逐项成立。这给 $\Gamma_J\succeq\Gamma_H$。现在令 $J$ 为原背景场，$H=J+t(a_i)_i$，取右导数。有限个站点及有限支撑 $F$ 的结论直接耗尽。

在齐次正背景下，对所有平移 $F_z$ 取总和，若 $\sum_i a_i=1$ 则
$$
              \sum_z T(F_z)_{ij}=-\partial_h\Gamma_h(i-j).
$$
逐项求和可由正场的可和性得到。例如 $0\le-\kappa_3(\sigma_i,\sigma_j,\sigma_x)\le m[\Gamma_h(x-i)+\Gamma_h(x-j)]$，这是从右侧减去 $\operatorname{Cov}_h(\sigma_i\sigma_j,\sigma_x)\ge0$ 的恒等式。环面尾由切面一阶矩控制。故 $p_h$ 为正定函数，(5) 给连续谱密度 $\Pi_h\ge0$，积分为 $p_h(0)=1$。在所有 $h>0$ 导数可和，上述结论对大场同样成立，只需在 (5) 中对每个固定场取有限常数。由零场连续性、强场 $\Gamma_h(0)\to0$，对每个 $x$ 积分 $-\partial_h\Gamma_h(x)$ 再用 Fourier 唯一性得 (2)。(5) 同时给出所述 Lipschitz 估计。

## 从短距离的实空间损失到逐频上盖

先记录一个离散消去估计。对 $w=\pm e_i$ 或 $\pm e_i\pm e_j$、$|x|\asymp r$、$w\cdot x\ge c r$，令 $\Delta_{l w}=T_{l w}-I$。对任意固定整数 $j\ge1$、$l\ge1$，有
$$
              |\Delta_{l w}^{j}\Gamma_h(x)|
                        \le C_j q(r)(l/r)^j .                       \tag{6}
$$
正场不破坏镜面正性。用中心化自旋在[转移估计 (4)](plane.md)中取 $w$ 向，保留 $\asymp r$ 次转移，利用 $\sup_{0\le t\le1} t^{c'r}(1-t^l)^j\le C_j(l/r)^j$。两向量的范数乘积由 $\Gamma_h\le G$ 上盖。小半径可直接扩大常数。对一阶正向场差商取增量 $h(l/r)^{j/2}$，用 (5) 估计余项。在 $1\le l\le r$ 下得到
$$
            |\Delta_{l w}^{j}p_h(x)|
                \le C_j\frac{q(r)}{q(R)} (l/r)^{j/2}.              \tag{7}
$$
零阶 $p_h$ 有同样的不带末因子的上盖，直接用 (5)。这里只需二阶场导数。

取光滑 $\rho$，在单位球上等于一，支于二倍球。扣除 $\rho(x/R)$，把 $p_h(x)-\rho(x/R)$ 按二幂空间环 $|x|\asymp r$ 光滑分割。原点差为零。每环分成有限个锥，在各锥上某个带符号坐标 $x_i\ge c r$ 且每个其余坐标都有固定符号选择使 $\pm x_j\ge -c r/4$。所有截断在阶数 $j$ 的差分上有 $C_j (l/r)^j$ 界。对 $r\le R$，由 (4) 每环的 Fourier 贡献绝对值至多
$$
                         C r^3 (r/R)^\gamma .                       \tag{8}
$$
对所有 $r$ 另有任意固定阶 $N$ 的上盖
$$
           C_N r^3\frac{q(r)}{q(R)} (1+r|k|)^{-N}.                 \tag{9}
$$
为验证，$r|k|$ 有界时直接用零阶估计和 $\rho$ 的支撑。否则可在锥上选一条上述 $w$，使 $w\cdot x\ge c' r$ 且 $w\cdot k$ 到 $2\pi\mathbb Z$ 的距离至少 $c'|k|$。若 $|k_i|$ 是最大坐标绝对值的至少三分之一，取相应坐标方向。否则把最大动量坐标与第 $i$ 坐标按锥的符号相加，即使模 $2\pi$ 也保留该界。取整数 $l\asymp1/|k|$ 使 $|1-e^{\mathrm i l w\cdot k}|\ge c''$，将 $2N$ 阶差分移到被求和函数上。$r|k|$ 足够大时全部差分移位仍在稍宽的锥环上，按 (7) 和乘积法则得 (9)。截断函数 $\rho(x/R)$ 自身在该环上的局部差分同样可用，因为其支撑所及 $r\le C R$。其整份 Fourier 变换由 $C_N R^3(1+R|k|)^{-N}$ 上盖。

当 $R|k|\ge1$，对 $r\le R$ 的环，利用 $q(r)/q(R)\le C(R/r)^2$，把 (8) 与 (9) 按足够小的固定权重插值，可得
$$
               C r^3 (r/R)^{\gamma/2} (1+r|k|)^{-5},
$$
先选权重、再取足够大 $N$。对所有 $r\le R$ 求和得 $C R^3(R|k|)^{-3-\gamma/2}$。$r>R$ 直接用 (9) 求和。对 $R|k|\le1$ 用 (5) 及 $p_h\le1$。这证明 (1) 上盖。

特别地，积分正场损失得
$$
 0\le g(k)-\widehat\Gamma_h(k)
      \le C m^2 |k|^{-3}(R|k|)^{-\alpha}\qquad(R|k|\ge1).             \tag{10}
$$
右端可从 $z'=0$ 到 $m^2$ 用 $R(h(z'))\ge R(h)$ 逐点上盖。$g$ 取 (2) 的连续代表于 $k\ne0$。由[原格谱比较][scale]，在 $r_k=\max(1,\min(R,1/|k|))$ 有
$$
               \widehat\Gamma_h(k)\asymp \chi_{r_k}.                \tag{11}
$$
确实，$R|k|$ 足够大时，(10) 相对 $g(k)\asymp\chi_{r_k}$ 的费用为 $O((R|k|)^{-1-\alpha})$。在其余固定放大动量区间，上界用 $\chi$，下界用逐坐标动量绝对值的非增性，将三坐标同时提高到 $C/R$。单坐标非增性由正场截断自旋的平面转移得到。具体地，固定其余两动量，用横向有限平面波并除以横向边长，二点转移序列为正测度在 $[0,1]$ 上的矩。放大横截面时因 $\Gamma_h$ 可和，系数收敛且极限序列绝对可和。表示测度在 $t=1$ 无原子，每个 $0\le t<1$ 的贡献 $(1-t^2)/(1-2t\cos k_i+t^2)$ 均有相同单调性。以上推导没有预设极限已旋转不变。

## 所有放大频带上的正下界

固定有限支撑概率权 $a$ 和相应 $F$。定义
$$
 B_F(i)=-\kappa_{3,h}(\sigma_i,F,F)
    =2m(\Gamma_h a)_i-\operatorname{Cov}_h(\sigma_i,F^2),\qquad
       b_F=-\kappa_{3,h}(F,F,F).
$$
$B_F$ 可和且非负。对 $T(F_z)$ 分别与有限支撑向量 $v$、平移权 $a(\cdot-z)$ 作 Cauchy，再对 $z$ 求和，得到
$$
   \sum_z \left|\sum_i\overline v_i B_F(i-z)\right|^2
                       \le b_F\langle v,(-\partial_h \Gamma_h)v\rangle .
$$
故对每个动量
$$
           |\widehat B_F(k)|^2 \le 2m\chi b_F\Pi_h(k),              \tag{12}
$$
由 Fourier 变换和连续性可去掉几乎处处限制。该式使用非均匀场方向的半正定性。只知道 $\Pi_h$ 自身非负不会给出 (12)。

置 $L=1+R|k|$，取 $\ell=\lfloor c_0 R L^{-2/\gamma}\rfloor$。用 $Q_\ell$ 的均匀概率权，$\ell=0$ 时取单站。由 (11) 及 $\chi_R/\chi_{r_k}\le C L^2$ 有 $\widehat\Gamma_h(k)\ge c\chi L^{-2}$。取 $c_0$ 小使 $\widehat a(k)\ge1/2$。对 $\ell\ge1$，由 (4)
$$
  \sum_i\operatorname{Cov}_h(\sigma_i,F^2)
      =\partial_h\langle F^2\rangle_h
      \le C m\chi (\ell/R)^\gamma\le C c_0^\gamma m\chi L^{-2}.
$$
对单站该项恰为零。再缩小 $c_0$，即有 $|\widehat B_F(k)|\ge c' m\chi L^{-2}$。分母中
$$
       b_F\le 2m\langle a,\Gamma_h a\rangle
             \le C m q(\max(1,\ell))
             \le C_{c_0}m q(R)L^{4/\gamma}.
$$
最后一步对 $\ell=0$ 也用 $R\le c_0^{-1} L^{2/\gamma}$。代入 (12) 得
$$
              \Pi_h(k)\ge c\frac{\chi}{q(R)} L^{-4-4/\gamma},
$$
由 (3) 结束 (1) 的证明。

## 对尺度选择的含义

设 $\pi_h(v)=R^{-3}\Pi_h(v/R)$，定义域外补零。由 (1)、(5)，随 $h\downarrow0$ 的任意序列都能抽出局部一致及 $L^1$ 收敛子列，极限在每个有界集有正下界，积分按 $dv_*=(2\pi)^{-3}dv$ 为一。每一原格场还有
$$
                 \pi_h(0)=-\frac{h\chi'(h)}{2\chi(h)} .            \tag{13}
$$
这是对原场的热力学响应直接求和，使用 $R^{-3}=hm$。若 $\pi_h$ 有唯一极限 $\pi$，则 $m$ 在零点正则变化，指数为 $a=1-2\pi(0)$。确实由 (13) 先积分得 $\chi$ 正则变化。又 (3) 和 (1) 的正下界给 $m\asymp h\chi$。若 $2\pi(0)\ge1$，在 $m(h)=\int_0^h\chi$ 中只保留 $[h/L,h]$，先送 $h\downarrow0$ 再令 $L\to\infty$，便与该比较矛盾。于是 $a>0$，用 $\chi(hu)/\chi(h)\le C u^{-1+a/2}$ 于 $0<u\le1$（直接积分 (13)）即可得到 $m(h)\sim h\chi(h)/a$。

此时 $q$ 在无穷处正则变化，指数为 $-6a/(1+a)$。不用逐点反演 (2)，直接取 $h$ 对应的半径 $R$，$x\ne0$，有
$$
   \frac{G(\lfloor Rx\rfloor)}{m(h)^2}
    =\int_0^\infty p_{h(z m(h)^2)}(\lfloor Rx\rfloor)\,
                                \mathbf1_{\{z m(h)^2<1\}}\,dz .      \tag{14}
$$
约定被截去的区间上被积函数为零。固定 $z>0$，相应半径与 $R$ 的比值趋于 $z^{-(1+a)/(6a)}$，(1) 及 Fourier 反演使被积函数趋于 $\check\pi(z^{(1+a)/(6a)}x)$。大 $z$ 尾从 $L$ 起的积分恰为 $\Gamma_{h(Lm(h)^2)}(\lfloor Rx\rfloor)/m(h)^2$，其中 $Lm(h)^2\ge1$ 时取零。对 (14) 先用任意支在远离零点紧集上的非负光滑权平均，行和直接把尾积分上盖成 $C\chi_{h(Lm(h)^2)}/\chi_R$。先送 $h\downarrow0$，此上界至多 $C' L^{(a-1)/(2a)}$，趋零。对小 $z$ 尾直接用 $p_h\le1$。因此分布极限唯一，密度为
$$
          \int_0^\infty \check\pi(z^{(1+a)/(6a)} x)\,dz .
$$
由[格上梯度估计](plane.md)，轴上取值也收敛，且在 $e_1$ 的值由 (3) 一致离开零。换元得其齐次次数为 $-6a/(1+a)$，半径 $R(h)$ 连续覆盖全部充分大的实数。故若要选定二点极限，一种充分条件是选定这份磁化平方所分出的单一动量概率轮廓。本文证明了其严格正性及上下控制，未证明该轮廓收敛。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[loewner]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md
[deletion]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-thermal-crossover/work/current-deletion.md
[DSS]: https://arxiv.org/abs/2107.09243

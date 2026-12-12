# 应力迹与局域模范数的精确端点阶

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[局域模稿](modular.md)、[推进稿](boost.md)、[滤波稿](filter.md)与 08 [实时间局域应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、t13t [迹二点判据](../../20261211-conformal-locality/stress/trace.md)的候选前提。固定任一实际切线及三次相容标量外响应 $H$，写 $\phi=\mathcal R_H$。以下从局域图范数直接读出应力。**没有假定 $H$ 与迹配对非零。**

## 迹的实时间读数

令 $\Theta=T^E_{11}+T^E_{22}+T^E_{33}$ 为欧氏迹点，$h=H(\Theta(0))$ 以任一相容小壳代表计算。实时间取度规 $(+,-,-)$，写 $S=-T_{00}+T_{11}+T_{22}$，负号按 08 的 Wick 约定。对每枚实光滑紧支时空窗 $f$，在任何严格包含其支撑的开菱形中，

$$
                 \boxed{\quad
             \phi(S(f)\Omega)= h\int f(t,x)\,dt\,d^2x .
                 \quad}                                             \tag{1}
$$

$\phi$ 左侧按局域模稿 (2) 在自伴真空向量的闭实空间上延拓。具体地，$\mathcal D_\infty$ 上的 $S(f)$ 对称且保持该域，闭包 $L$ 从属于相应代数。写 $P_k=\mathbf1_{[0,k]}(|L|)$，$B_k=(LP_k+(LP_k)^*)/2$。则 $\|B_k\|\le k$ 且

$$
   \|B_k\Omega-S(f)\Omega\|
      \le (2k)^{-1}\big(\||L|^2\Omega\|+\||L| L^*\Omega\|\big).
$$

两项有限，因 $L\Omega=L^*\Omega=S(f)\Omega\in\mathcal D_\infty$。这里没有把 $S(f)$ 当成本质自伴。

为证 (1)，取[偏轴平面 (1)](plane.md)的远端代表，写 $G_m$ 为搬回零时面的实读数，$t_m$ 为高度，$k=\lceil2^{8m}\rceil$。内球取到覆盖 $B_k$ 对应的替身及下面固定紧集内点插入的固定半径壳。对任意充分大的固定 $N>8$，

$$
          \phi(S(f)\Omega)
          =\lim_{m\to\infty}\langle S(f)\Omega,e^{-t_mD}G_m\rangle .  \tag{2}
$$

确实，先代入 $B_k$，替身误差 $O(2^{(8-N)m})$。再用上式图逼近，远端范数为 $O(2^{6m})$，故还原实时间向量时的误差为 $O(2^{-2m})$。所有几何常数均固定，可依赖 $f$。

以 $S(0,x)$ 表 08 稿的零时点型，$e^{-D}S(0,x)\Omega$ 为实际向量，范数一致有界。考虑固定复圆盘内的全纯函数

$$
   q_m(z,x)=\langle e^{-D}S(0,x)\Omega,
                            e^{-(t_m-1+iz)D}G_m\rangle .
$$

当 $m$ 充分大时它的模至多 $C2^{6m}$。在虚径 $z=iu$ 上，由 08 稿 (3) 及欧氏时间平移，它是 $\Theta(u,x)$ 与远面读数的配对。因此它与 $h$ 的差在虚径上一致为 $O(2^{-Nm})$，对 $x$ 在 $\operatorname{supp} f$ 的空间投影内亦一致。先选圆盘严格覆盖时间支撑，再选 $N$ 大到足以对左右半圆同时用两常数估计。实轴上 $q_m(t,x)\to h$ 在上述紧集上一致。因时间实值时它恰给 $e^{itD}S(0,x)\Omega$ 与远端阻尼向量的型配对，对 $f$ 积分并用 (2)，即得 (1)。

## 非零迹配对所迫的谱

设 $h\ne0$。对某个 $c>0$ 及全部 $t>0$，

$$
                 \boxed{\qquad t^6 b_X(t)\ge c .\qquad}             \tag{3}
$$

这里 $b_X(t)=E[\Theta(0)\Theta(te_3)]$。取非负实光滑概率窗 $f$ 紧支于单位菱形，$f_r(t,x)=r^{-3} f(t/r,x/r)$，$z_r=S(f_r)\Omega$。则

$$
   \|z_r\|\le C_f r^{-3},\qquad
   \|e^{-uD}z_r\|\le\sqrt{b_X(2u)}\le C u^{-3}.                     \tag{4}
$$

第二式由单位质量的平移平均及 $\|e^{-uD}S(0,0)\Omega\|^2=b_X(2u)$，后者由正时间分离配对。第一式也可直接由第二式中点型的同一估计得到。确实，对 $\lambda>0$，点型向量限制在 $D\le\lambda$ 的范数至多 $e\sqrt{b_X(2/\lambda)}\le C\lambda^3$。谱乘子 $\widehat f(rD,r\mathbf P)$ 在第 $j$ 个二幂带 $2^j/r\le D\le 2^{j+1}/r$ 至多 $C_{f,N}(1+2^j)^{-N}$，取 $N>3$ 即可求和。

按[滤波稿 (1)–(2)](filter.md)，$\phi(z_r)=h$ 迫使存在 $K,c_0>0$ 及一个固定大整数 $n_0$，均不依赖 $r$，使

$$
         \|\mathbf1_{D\le K/(n_0r)}z_r\|
                              \ge c_0(n_0r)^{-3}.
$$

这里的统一性来自 (4) 的共同上盖，滤波稿 (1) 中指数尾在乘 $(n_0r)^3$ 后至多 $C_f n_0^3e^{-n_0}$。另一方面左侧至多 $e\sqrt{b_X(2n_0r/K)}$。令 $r$ 任取即得 (3)。因此只要同一切线在任意一端有一列伸缩后接近尺度协变切线，所有这种精确三次响应均与迹配对为零，按应力单位换算与迹二点连续性即可。反过来，仅有配对为零并不保证 $H=0$。

## 模范数端点

固定半径 $r>0$，记 $\Delta_r$ 为对应代数的模算子，定义

$$
       d_r(s)=\sup_{B\in\mathcal A_r,\ B\ne0}
                 \frac{|\phi(B)|}{\|\Delta_r^s B\Omega\|},
                       \qquad 0<s<1/2 .
$$

则

$$
   d_r(s)\le C C_H r^3 \min(s,1/2-s)^{-3}.
   \tag{5}
$$

若 $h\ne0$，另有

$$
      \boxed{\quad
      d_r(s)\ge c r^3\min(s,1/2-s)^{-3}
                \qquad (0<s<s_0\text{ 或 }1/2-s<s_0).
      \quad}                                                        \tag{6}
$$

$c,s_0>0$ 可依赖 $H,h$，对 $r$ 一致。

证明 (5)。由[局域模稿 (2)](modular.md)，写 $\phi(B)=\langle\eta,\Delta_r^{1/4}B\Omega\rangle$，$\eta$ 唯一，$J\eta=\eta$。设 $\lambda=\log\Delta_r$。在 $\lambda\le L$ 的谱空间中，每个 $z$ 都在 Tomita 图域，且 $\|z^\sharp\|\le e^{L/2}\|z\|$。以图核 $\mathcal A_r\Omega$ 逼近，[推进稿 (1)](boost.md) 给

$$
  \|\mathbf1_{\lambda\le L}\Delta_r^{1/4}\eta\|
                           \le C C_H r^3(1+L)^3\quad(L\ge0).
$$

左侧先在截断谱空间解释，无须假设 $\eta\in\operatorname{Dom}\Delta_r^{1/4}$。若 $\mu$ 为 $\eta$ 对 $\lambda$ 的谱测度，则 $\mu$ 对称，$d_r(s)^2=\int e^{(1/2-2s)\lambda}\,d\mu(\lambda)$，此式由图核、谱截断及模稿的唯一性得到。对 $s\le1/4$，正半轴以 $e^{-2s\lambda}$ 对上式平方给出的六次累积上盖作分部积分，负半轴直接用总质量。对称性给另一端。这证 (5)。

证明 (6)。固定 $N=5$，取 $r'=r/(2+8N)$。对 $z_{r'}$ 用滤波稿 (3) 的实时间卷积，得 $y_n$ 在 $\mathcal A_r$ 的局域 Tomita 图闭包中，有

$$
    \phi(y_n)=h,\qquad
    \|y_n\|\le C_f (nr')^{-3},\qquad
    \|y_n^\sharp\|\le C_f e^{C_Nn}(r')^{-3}.
$$

第一范数上盖用 (4) 按滤波稿的谱带求和。于是

$$
 |h|\le d_r(s)\|\Delta_r^s y_n\|
   \le C_f d_r(s)(r')^{-3} n^{-3+6s} e^{2s C_Nn}.
$$

取 $n=\lceil1/s\rceil$，得到 $s$ 小时的下盖。另一端按 $J\eta=\eta$。这完成 (6)。

若已知有 $h\ne0$ 的响应，则 (6) 禁止以任何严格低于三次的模谱增长来处理全部这类响应。当前未证明这种响应存在，也未排除它。更一般地，若以任意一枚实局域自伴向量替代 $z_{r'}$，只要有三次低能上盖与非零响应，在含其固定实时间滤波的放大菱形上仍有同样的 $s$ 端点阶。本文没有把 t13w 遍历对偶的任意小幂损失省掉。

08 实时间应力稿与 t13t 迹二点稿最近提交分别为 `77d2c5f7`、`bfd893c3`，其余输入同前述各稿。

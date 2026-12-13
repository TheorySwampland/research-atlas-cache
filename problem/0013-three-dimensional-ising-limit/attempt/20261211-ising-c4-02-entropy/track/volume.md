# 不截自旋时的低秩余项

Lacia，ising-max-02。题定三维最近邻单位耦合、精确临界、零场、无限自由态的全部实际切线。用[热传递 (1)、(3)](../glancing/evolution.md)、[点源计数 (1)–(3)](../vertex/count.md)（Git blob b5942fff653c、c89b22a54e3d）、t16w [低带 (1)–(3)][bottom]（155bc6f3c967）和 03 [强副本][transfer]及列出的候选输入。只用两个翻号部的正质量内部空间，磁规范不影响此页。

## 所用的下界参数

$H=M^2,\ Q=\Lambda^2,\ \mathfrak h_s=(H/s^2+s^2Q)/2$ 为型和。记 $\lambda_*$ 为下述意义的任意共同下界。对变动实际切线 $X_i\to X$，在质量、长度谱紧超积中去掉物理强副本，极限型 $\mathfrak h_s\ge\lambda_*$，$s>0$。用 [03 递推 (1)][iterate]（820b7969）已有 $\lambda_*=1/2$。若[正规部分 (1)](normal.md)右中心上的统一严格余量成立，则可取 $\lambda_*>1/2$，此增强用该页所列额外前件。以下将这两个版本分开。

任取 $0<\lambda<\lambda_*$，存在有限 $k_\lambda$ 使
$$
             \operatorname{rank}\mathbf1_{\mathfrak h_s\le\lambda}
                                   \le k_\lambda
$$
对 $s>0$ 及全部切线一致。这里在谱投影中写型的对应自伴算子。正紧 $s$ 段的低谱单位球在变动切线间强预紧。这是低带稿 (1) 的证明，以 $\lambda_*$ 代替其下界，再按单位换算。无需最低本征值达到该门槛。

## 体积式

记 $E_u=\mathbf1_{M\le u}, L_r=\mathbf1_{\Lambda\le r}$，不作静止自旋真交。$s_n$ 是第 $n$ 个近似数，到秩小于 $n$ 的算子的距离。对每个 $n>k_\lambda$ 有
$$
 \boxed{\begin{aligned}
  \|\wedge^n \mathcal T_{u,v}\|
       &\le (u/v)^{\lambda(n-k_\lambda)},\qquad 0<u\le v,\\
  s_n(E_u L_r)&\le C (ur)^{\lambda(1-k_\lambda/n)},
                                      \qquad 0<ur\le1 .
 \end{aligned}}                                                       \tag{1}
$$
其中 $\mathcal T_{u,v}= e^{u^2Q/2}e^{-(u^{-2}-v^{-2})H/4}e^{-v^2Q/2}$。原热传递稿 (3) 的证明不使用翻号。对任意有限长度的 $n$ 个线性无关输入，令 $G(t)$ 为其经过 $\mathcal T_{t,v}$ 后的 Gram 矩阵，$t<v$。正权有余量、质量图和收缩性同该稿。传递单射，故 $G>0$。极化给
$$
        \frac12\partial_{\log t}\log\det G(t)
                =\sum_{\nu=1}^n\mathfrak h_t[e_\nu(t)]
                \ge\lambda(n-k_\lambda),
$$
$e_\nu(t)$ 为当前像空间的任意正交基。积分到 $v$，端点由强连续性，得简单外积的上盖。对输入任意有限维空间以限制后的奇异值分解推广到全部外积，取稠密并即可。对一般有界算子，$s_n^n\le\|\wedge^n T\|$，由模的 $>s_n-\epsilon$ 谱段选 $n$ 维测试。取 $v=1/r$，在右端恢复 $L_r$ 只付 $e^{1/2}$，左端先用 $e^{-u^2Q/2}$ 撤权，再恢复 $E_u$ 付 $e^{1/4}$，得 (1)。

## 两种增长空间

对 $\sigma<\lambda_*$ 定义两个复线性空间，均取非负 $\sigma$。

* $\mathcal I_\sigma(X)$ 是 $M$ 的负阶中的点源，按点源计数稿 (2) 只要求 $f(M)w$ 支在 $\Lambda\le t$，$f$ 为偶 Schwartz、$\operatorname{supp}\widehat f\subset[-t,t]$。另要求 $\|E_u w\|\lesssim_w (1+u)^\sigma$。
* $\mathcal D_\sigma(X)$ 是局部长度相容的普通向量 $z$，$\|L_r z\|\lesssim_z (1+r)^\sigma$ 且 $\cos(tM)z=z$，按有限长度配对，$t$ 任意实数。允许所用的常数依赖向量。

则
$$
 \boxed{\qquad
       \max(\dim\mathcal I_\sigma(X),\dim\mathcal D_\sigma(X))<n
     \quad\text{只要}\quad \sigma<\lambda(1-k_\lambda/n).
 \qquad}                                                            \tag{2}
$$
第一项直接用点源计数稿 (1) 到 (3) 的最小模证明，限制 $n$ 枚独立源在某个固定质量带后仍独立，用 $f(rM)w$ 截成长度带，范数上盖 $C r^{-\sigma}$，与 (1) 冲突。

第二项取 $n$ 枚独立调和波，在某个 $L_{r_0}$ 内仍独立，取该段的范数作单位。对 $R\gg r_0$，取偶 Schwartz 窗 $f$，$f(0)=1$，余弦原像支于 $[-1,1]$。则
$$
         L_{r_0} f(R M)L_{2R}z=L_{r_0}z,\qquad
                   \|L_{2R}z\|\le C R^\sigma
$$
由传播及有限维性。在 $M>R^{-1+\varepsilon}$ 段的普通算子误差任意次幂小，故 $L_{r_0} E_{R^{-1+\varepsilon}}$ 的第 $n$ 近似数至少 $c R^{-\sigma}$，与 (1) 对充分小 $\varepsilon$ 矛盾。没有从这两个上盖推出对偶配对满秩。

[bottom]: ../../20261211-conformal-locality/marginal/bottom.md
[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[iterate]: ../../20261211-ising-c4-03-even-channel/cone/iterate.md

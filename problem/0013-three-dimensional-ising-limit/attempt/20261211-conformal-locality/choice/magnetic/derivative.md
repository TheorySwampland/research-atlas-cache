# 对真实磁场求导后仍有相对幂余量

沿用[热首项](thermal.md)的原格记号。令 $x\ne0$，$r=|x|_\infty$，$Q_H(x)=E_H(\sigma_0\sigma_x)$，$\Gamma_H=Q_H-m^2$。记 $\chi=m'(H)$，$A(x)=L(\sigma_0\sigma_x)$，$A(0)=0$。$A(x)\asymp q_r/p_r$。则有某一 $\eta>0$，

$$
 \boxed{\quad
   H e'(H)\asymp p_s,\qquad
   \partial_H Q_H(x)=e'(H) A(x)
                             [1+O((r/s)^\eta)] \quad (1\le r\le s).
       \quad}                                                        \tag{1}
$$

在 $r/s$ 足够小时右边括号有正下界。因此[正场谱 (4)](../../../20261211-tangent-uniqueness/scale/spectrum.md)中的小距离损失有精确首项。为免和热臂 $p_s$ 混淆，记该稿的正定函数为 $B_H(x)$，

$$
 \begin{aligned}
      B_H(x)&=-\frac{\partial_H\Gamma_H(x)}{2m\chi},\qquad
      k_H=\frac{e'(H)}{2m\chi}\asymp p_s/q_s ,\\
      1-B_H(x)&=k_H A(x)[1+O((r/s)^\eta)] .                         \tag{2}
 \end{aligned}
$$

特别地，$B_H(0)=1$ 且 $1-B_H(e_1)=k_H$ 是精确等式。对任何 $H,H'$ 及 $r\ll\min(s,s')$，将各自的 $1-B$ 除以单步损失得到的两个值相差至多 $C A(x)(r/\min(s,s'))^\eta$。这是两个真实齐次场之间的定量比较。

## 有限图的二阶磁场导数

在任意有限零场铁磁图 $\Lambda$ 上加齐次 $H>0$，固定两枚不同站 $i,j$，暂记 $Q(H)=E_H(\sigma_i\sigma_j)$。有绝对常数使

$$
 \frac{Q'(H)}{H}\ \text{非负非增},\qquad
         H Q'(H)+H^2|Q''(H)|\le C[Q(H)-Q(0)] .                      \tag{3}
$$

第一项亦见[混合电流稿](../../../20261211-tangent-uniqueness/scale/field.md)的逐键估计。下面把二阶所需的余量一同证明。

以 $P_D(H)=\log E_{0,D}\exp(H\sum_{i\in D}\sigma_i)$ 记自由诱导图的对数矩母函数，$m_D(v,H)$ 为其中站点 $v$ 的磁化，缺站时取零。给定站集 $K$ 记 $D=\Lambda\setminus K$，$a_K(H)=P_\Lambda(H)-P_D(H)$。则

$$
 \frac{Q'(H)}H=\sum_{z\in\Lambda}\,
      \sum_{(u,v)=(i,j),(j,i)}
          G_\Lambda(z,u)\ E_{0,\Lambda}^{zu,\varnothing}
              \left[e^{-2a_K(H)}\,\frac{m_D(v,H)}H\right].           \tag{4}
$$

$G_\Lambda$ 是无场二点，$K$ 是无场双流中含 $z$ 的完整分量，$z=u$ 时用两色无源流，仍取含 $z$ 的分量。不可达时整项为零。

为证，导数逐项为 $\operatorname{Cov}_H(\sigma_i\sigma_j,\sigma_z)$。加一枚鬼点 $o$ 后用第一色 $i,j,z,o$、第二色无源。凡 $z$ 连到 $o$ 的质量，通过沿总图中一条固定路径换色，正好消去两个均值之积。否则 $z$ 分量含有 $i,j$ 中恰一枚标签 $u$，且没有鬼边。先揭该分量及所有出边，上面正是无场 $zu,\varnothing$ 的完整分量。余图在第一色有 $v,o$，第二色无源，给出 $m_D(v,H)$。有场与无场的余图、全图配分之比给出 $e^{-2a_K(H)}$。重合的源先按标签计，$v$ 落在 $K$ 时该项为零。即得 (4)。

GKS 增域给 $a_K'(H)\ge0$，GHS 给 $m_D(v,H)/H$ 非增。于是在全部有限图上先有 (3) 第一项。再把 $K$ 中孤点逐一加回，随后逐键恢复全部关联键，得到

$$
 a_K(H)=|K|\log\cosh H+
     \sum_{e}\int_0^{J_e}
                     [Q_{e,\lambda}(H)-Q_{e,\lambda}(0)]\,d\lambda .
$$

$Q_{e,\lambda}$ 指当前图上被加键两端的自旋积。上一段已对每张这样的图成立，故 $a_K'(H)/H$ 亦非增。于是

$$
               H a_K'(H)\le \tfrac83[a_K(H)-a_K(H/2)] .
$$

写 $b(H)=e^{-2a_K(H)}m_D(v,H)/H$。由 $m_D'\ge0$，

$$
       0\le-H b'(H)\le (1+2H a_K'(H))b(H)\le C b(H/2).
$$

最后一步用 $(1+u)e^{-2u}$ 在 $u\ge0$ 有界。对 (4) 求导并相加得到
$H^2|Q''(H)|\le C H Q'(H/2)$。由 $Q'(H)/H$ 非增，从零至 $H/2$ 的积分至少为 $H Q'(H/2)/4$，即证 (3)。在任意正场紧区间 (3) 给一阶导数的共同有界及 Lipschitz 界，随有限图自由耗尽传到原格。下文只用二阶导数的割线余项，所以一阶导数的局部 Lipschitz 界即足够。

## 导数下界和消去

由 $e(H)\asymp p_s$ 及[热臂上界](../../../20261211-tangent-uniqueness/thermal/wedge.md)，可固定充分大的 $K$，使充分小的全部 $H$ 都满足 $e(KH)\ge2 e(H)$。确实 $s(KH)\le K^{-1/3}s(H)$，且 $p_s/p_{s(KH)}\lesssim(s(KH)/s)^{2a}$，$a>1/2$ 为滑动指数。由 (3)，

$$
           e(H)\le e(KH)-e(H)
                            \le \tfrac12(K^2-1)H e'(H).
$$

这证明 (1) 第一项。特别是在 $s(H)$ 充分大时，均匀改变逆温的磁化导数若按每站三条边计数，有 $\partial_\beta m_\beta(H)|_{\beta_c}=3e'(H)\asymp p_s/H$，这里使用[热导数稿](../../../20261211-tangent-uniqueness/scale/field.md)中同一无限图导数换序。

设[热首项 (3)](thermal.md)中的误差指数为 $\xi$，记 $y=r/s(H)$，$y$ 足够小。对 $H\le u\le2H$，$s(u)\asymp s(H)$，由 $m(2H)\le 2m(H)$。记 $J(u)=Q_u(x)-G(x)-A(x)e(u)$。整个区间有

$$
    |J(u)|\le C A(x)p_s y^\xi,\qquad
    |J'(u)-J'(v)|\le C A(x)p_s |u-v|/H^2 .
$$

第二式用 (3) 及[热首项](thermal.md)对两项分别估计。取步长 $H y^{\xi/2}$ 的前向割线，有 $|H J'(H)|\le C A(x)p_s y^{\xi/2}$。除以 $H e'(H)\asymp p_s$ 得到 (1)，$\eta=\xi/2$。余下固定比例 $r\asymp s$ 直接用 (3) 及 $A(x)p_s\asymp q_s$。最后 $H\chi\asymp m\asymp g_s$ 给 (2)。

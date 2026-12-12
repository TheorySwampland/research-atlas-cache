# 速度退化时的饱和曲线

沿用[逐剂量稿 (1)–(4)](dose.md)的记号、模型、单位和输入，另用[一阶响应的指数矩 (1)](carleson.md)、[有界平方势下盖 (1)](odd-dose.md)、[分配稿 (3)–(4)](supply.md)、[逐阶稿 (2)–(3)](../wedge/hierarchy.md)。均为候选。这里 $Dq$ 表磁荷微分，$s_f$ 表其密度，$H=q-Dq[f]$，$B$ 为面的保质量伸缩速度。

## 同向二阶响应

有与切线、窗、强度和单位无关的 $\gamma\in(0,1)$ 使
$$
  \boxed{\quad
        -D^2q(f)[f,f]+\int f s_f(1-s_f)
                \le C H(f)^{1-\gamma} B(f)^\gamma .
       \quad}                                                       \tag{1}
$$
注意第一项是 $t\mapsto H(tf)$ 在一处对数剂量的导数。因而只要它保有 $H$ 的固定份额，真实几何速度也保有固定份额。

先估第二项 $I$。对 $L\ge1$，取 $a=f\mathbf1_{\{U_f\le L\}}$。任取[一份分配](supply.md#给各个部分分配磁荷) $\mu$，则由 $f s_f\le\mu\le f$、$1-s_f\le C V_\mu$ 和混合能量估计，
$$
     \int a\,s_f(1-s_f)
         \le C E_3(a,\mu,\mu)
         \le C e^{C L} B(f)^{1/3}H(f)^{2/3}.
$$
最后用[有界平方势下盖](odd-dose.md)及[分配稿 (4)](supply.md#振幅损失)。其余 $U_f>L$ 上用[指数矩](carleson.md)得 $C e^{-\epsilon L}H(f)$。取 $L=1+c_0\log^+(H(f)/B(f))$，$c_0>0$ 充分小，得 $I\le C H(f)^{1-\gamma_0} B(f)^{\gamma_0}$，某个统一 $\gamma_0>0$。

按[正射线微分 (2)](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md#对实窗的变分)，对每个非负测试 $a\le f$，有
$$
       Dq(\sqrt v f)[a]=\int e^{-v u}\,d\Gamma_f[a](u),\qquad
                          \Gamma_f[a]([0,\infty))=|a| .
$$
对 $0<\alpha<1$，有 $u e^{-u}\le C_\alpha\min(1-e^{-u},e^{-(1-\alpha)u})$。积分后第一项给 $|a|-Dq(f)[a]$，第二项由 Jensen 给 $|a|^\alpha Dq(f)[a]^{1-\alpha}$。先取 $a$ 为 $f$ 限在各格盒的部分，由第二项或第一项可知 $-D^2q(f)[a,f]$ 对 $a$ 有有界密度。由 Lebesgue 微分及 $0\le s_f\le1$，
$$
        -D^2q(f)[f,f]
          \le C_\alpha \int f\,\min(1-s_f,s_f^{1-\alpha})
          \le 2 C_\alpha\int f\,s_f^{1-\alpha}(1-s_f).
$$
取 $\alpha=\eta/2$，$\eta$ 用[指数矩 (1)](carleson.md)的常数，必要时先缩小到小于一。由 Cauchy，右侧至多 $C I^{1/2}H(f)^{1/2}$。再用 $B(f)\le C H(f)$，即得 (1)。

## 惟一可退化的射线形状

沿任意一列切线与非零正窗，若 $B(f)/H(f)\to0$，则对 $0<t<\infty$ 的紧子区间一致有
$$
  \boxed{\quad
     \frac{H(tf)}{H(f)}\to1,\qquad
     \frac{q(tf)-t Dq(f)[f]}{H(f)}\to1 .
     \quad}                                                         \tag{2}
$$
[逐剂量稿 (3)](dose.md#若比值趋零)给 $B(tf)=o(H(f))$，在紧正区间上一致，由 $B(tf)/t^3$ 非增。$H(tf)\le C H(f)$ 在这些区间上亦一致，由射线表示或单调性和该稿 (3)。对 (1) 从一到 $t$ 积分得首式，因为 $\partial_{\log t}H(tf)=-D^2q(tf)[tf,tf]$。次式用
$$
           \frac d{dt}\frac{q(tf)}t=-\frac{H(tf)}{t^2}
$$
再作一次积分。扣除线性项允许质量很大的弱源与强屏相隔很远，不能在 (2) 中直接要求 $q(tf)/q(f)\to1$。

取射线表示 $q(\sqrt v f)/\sqrt v=\int(1+v x)^{-1}\,d\rho_f(x)$，定义概率
$$
       \pi_f=\left(\frac{x}{1+x}\right)_{\!\#}
               \left(\frac{2x\,d\rho_f(x)}{H(f)(1+x)^2}\right).
$$
则沿同一退化列，
$$
   \boxed{\quad
       \pi_f\ \Longrightarrow\
                 \frac2\pi\,p^{1/2}(1-p)^{-1/2}
                              \mathbf1_{(0,1)}(p)\,dp .
        \quad}                                                      \tag{3}
$$
事实上 $H(tf)/H(f)=t^3\int [1+(t^2-1)p]^{-2}d\pi_f(p)$。任一弱聚点在 $t^2=1$ 附近给 $(1+(t^2-1))^{-3/2}$ 的核积分。故第 $k$ 阶矩为 $(3/2)_k/(2)_k$，其中 $(b)_k=b(b+1)\cdots(b+k-1)$。这正是 (3) 右边的矩，由一次分部或 Beta 积分可见。在 $[0,1]$ 上逐矩确定测度。

## 全部固定阶

对[逐阶稿 (2)–(3)](../wedge/hierarchy.md)的每个固定整数 $n\ge1$，
$$
      \boxed{\quad
       \frac{H_{2n+1}(f)}{H(f)}
              \to n\frac{(3/2)_{n-1}}{(2)_{n-1}},\qquad
       \frac{\partial_s|_0 T_n(f_s)}{H(f)}\to0 .
             \quad}                                                 \tag{4}
$$
首式即 (3) 的第 $n-1$ 阶矩乘 $n$。次式对正速度密度 $b_f(u)$，用 $e^{-u}u^{n-1}/(n-1)!\le C_n e^{-u/2}$，故该几何速度至多为 $C'_n B(f/\sqrt2)$，再用 (2) 证明中的退化。结论只给逐个固定阶。

此稿未证明 (2) 所示形状与真硬屏的几何速度相矛盾。全强度的统一正下盖和尚需的共同速度均未证。

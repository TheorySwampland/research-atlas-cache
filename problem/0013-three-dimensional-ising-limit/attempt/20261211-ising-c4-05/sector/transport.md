# 用横动量平方之差重新参数化

**ising-05，Lacia，候选证明。** 用[楔边界 (1)–(6)](boundary.md)、t16w [移动定宽窗 (2)](../../20261211-conformal-locality/horizon/carrier.md#移动谱窗)、[一次对数 (2)](../../20261211-conformal-locality/horizon/threshold.md)、07 [模型动量 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)，连同各自前提。全篇固定一条实际切线作为源。以下各式在翻号偶、奇两部分中只对具备全部上游输入的部分使用。

## 一条能检测原子的频带

沿用[楔边界](boundary.md)的双代表及 $D_\delta,Z_g,z_\delta$。取 $\widehat g$ 光滑紧支于正半轴。目标上用 $d$ 适配的动量标架，外测度 $da\,dk/(2a)$，去掉真空，内部空间的质量为 $m$。则
$$
     b=\frac{k^2+m^2}{2a},\qquad B=i a\partial_a,\qquad
             N=i a\partial_k,\qquad
                   (U_t z)(a,k)=z(a,k-ta) .
$$
此为 [07 换轴](../../20261211-ising-c4-07-radial-comparison/commutator/frame.md#单腿换轴)用的诱导标架，参见 t16w [高自旋和换轴](../../20261211-conformal-locality/horizon/spin.md#高自旋和换轴)。不要求质量谱绝对连续。

取非零 $p\in C_c^\infty(\mathbb R)$、$\chi\in C_c^\infty((0,\infty))$，定义
$$
 \lambda=e^\ell,\quad q=\sqrt{k^2+2\lambda},\qquad
 t=t(a,k,\ell)=\frac{k-q}{a},\qquad
      H=\chi(k)e^{-\log^2 a-\log^2 b},\qquad f(B)=e^{-\epsilon B^2}
$$
其中 $\epsilon>0$ 固定。置
$$
           Y_\delta(\ell)
              =p(\ell) f(B) H\,z_\delta(a,q) .                      \tag{1}
$$
右边的 $f(B),H$ 作用于已换元的外波，$H$ 中 $b$ 仍由 $k$ 定义。$q$ 不依赖 $a$，故换元后 $B$ 仍是原来的生成元。若改取 $b_t-b$ 为固定正数，便没有这项性质。

若源上有位置原子的非零谱部分，则可选上一段全部测试及源代表，使某个 $K<\infty$、$c>0$ 给出
$$
    \boxed{\quad
        \liminf_{\delta\downarrow0}
            \int_{R<|\nu|<K\log(1/\delta)}
                      \|\widehat Y_\delta(\nu)\|^2d\nu \ge c
                                    \qquad (R<\infty) .
      \quad}                                                        \tag{2}
$$
Fourier 变换用 $e^{-i\nu\ell}$，不带归一化系数。

首先取能量紧带源使 07 [重复读数 (2)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#单点重复读数)严格正。由横变量的完整二次空间可用正横频的窗。再用双楔源在任意固定阶能量图的稠密性，以及 t16w [固定形状估计 (2)](../../20261211-conformal-locality/horizon/logarithm.md#固定形状的近似)的同一单轴界
$$
         \|z_\delta\|\le C_g\|(1+A)^2\psi\|,
$$
换成固定的双楔源，$A$ 为源物理能量。这里单轴界也可直接用[同楔稿 (3)](../boost/notch.md#真空端的费用)。图稠密性先作局域源的时间磨光，继以 Poincaré 小卷积和同一原点的楔推进 Gaussian 收窄，后者在每阶图上强连续且大参数只付固定指数。选源时可取一枚内小菱形，局域循环和正能管给所需稠密性。于是 $z_\delta$ 在 $a,k,b$ 的某个正紧盒中有统一正范数下盖。对原紧带源这由模型 $a=q^2/(2l)$、$b>0$ 和横频离零给出，带界可放宽再作源逼近。移动谱窗消去和一次对数上盖亦由同一误差延至此源。

取 $\chi$ 支在上述横频下限以下的正紧段，$p$ 在对应全部 $\log((q^2-k^2)/2)$ 上为一。变量 $\ell\mapsto q$ 在所用紧段上 Jacobian 有正的上下界，故去掉 $f(B)$ 的 (1) 有一致正范数下盖。同时 $B z_\delta$ 一致有界，由 $W_\delta$ 与 $B$ 交织、$H_{n,g}$ 的推进权一及同一单轴界作用于 $B\psi$ 得到。$H$ 的推进导数有界，故取 $\epsilon$ 充分小可保持该下盖。

给固定紧 $\nu$ 段，先把 $a$ 限在正紧盒。换 $\ell$ 为 $q$，对每个 $k$，所用 $q$ 核为共同紧支光滑族。$N$ 在 $q$ 空间给 $i a\partial_q$，故对高 $|N|$ 端该族的测试范数一致小，低 $|N|$ 端则由移动定宽窗消去。积分 $k$ 后去掉 $a$ 的紧盒用 $H$ 的上盖。因 $f(B)$ 在最外仍为收缩，得固定紧频带内的消去。高端先把 $z_\delta$ 限到 $|N|\le K_0\log(1/\delta)$，所损失的整体二次范数可按一次对数上盖任取小。限制后的 (1) 关于 $\ell$ 的一阶导数二次范数至多 $C(1+K_0\log(1/\delta))$，因 $\partial_\ell q$ 有界且 $H/a$ 有界。由 Plancherel，取 $K$ 充分大即得 (2)。

## 真空波的换元

展开
$$
    T(n_t,n_t)=\sum_{j=0}^4 t^j T_j,\qquad n_t=n+t e+t^2d/2 ,
                 \qquad P_j=T_j(0)\Omega .
$$
取实横窗 $\vartheta$ 为 Schwartz 函数，$\widehat\vartheta=1$ 于 $\operatorname{supp}\chi$ 的邻域。记
$$
     S_j(v)=\int\vartheta(y) T_j(0,v,y)\,dy .
$$
只作为两面图的型使用。对任意 $v,\nu$ 定义联合物理动量乘子
$$
     K_{j,\nu,v}
      = H\int e^{-i\nu\ell}p(\ell)\widehat g(q)
                \left(\frac{k-q}{a}\right)^j
                      \exp(i v e^\ell/a)\,d\ell .                   \tag{3}
$$
则任选 $\sigma\in\{-1,+1\}$ 均有
$$
   \boxed{\quad
       \widehat Y_\delta(\nu)=
          \sigma\delta^{-1/2}\sum_j
                 \int_{\sigma v>0} f(B)K_{j,\nu,v}
                                   D_\delta S_j(v)\Omega\,dv
                +O\big(\sqrt\delta(1+|\nu|)^m\big) ,
   \quad}                                                          \tag{4}
$$
某个固定整数 $m$ 即可。右边先作用 $S_j$，再作 $D_\delta$，最后乘 $K_{j,\nu,v}$。不把 $D_\delta$ 与 $b$ 交换。

先说明将活动角送入[边界稿 (5)](boundary.md#与原始角导数的接口)。对每条紧 $a$ 段用 $\ell$ 到 $t$ 的换元，其 Jacobian $e^\ell/(a q)$ 有正的上下界，因而可在按 $t$ 取二次后用 Fubini。右侧各项也可在 $t$ 的光滑图版本中逐谱取值。具体按 $a\asymp 2^r$ 作平滑分割，$r\in\mathbb Z$。对应 $|t|\le C 2^{-r}$，在加宽段用固定光滑截断，伸到单位段后取 Fourier 级数。任意所需有限阶 $t$ 导数在固定高阶对偶图中的费用最多为 $C(1+2^{|r|})^m$。对 (4) 所引的边界稿，因 $b_t^{-1}\le C_g a$，其它因子为有限次多项式。对其 (5)，任意 $U_t$ 搬运物理能量的增长也只有 $t$ 的固定幂，源上的零旋转差用一阶导数积分，仍有同样的多项式乘 $\delta$。这给出 Fourier 系数关于序号 $n$ 的任意固定次衰减，相应增加图阶及 $m$。展开在所有需要的项上可先对各 $a$ 段单独使用。

将 $e^{in c_r t(a,k,\ell)}$ 连同 $\chi(k)$、$a$ 分割及 $e^{-\log^2 a}$ 送过 $D_\delta$，其中 $c_r=O(2^r)$ 是单位段换元系数，常数相位略去。对任一光滑紧支的 $a,k$ 乘子 $L$，有
$$
  \|[L,D_\delta]\|_{-d\to-d}\le C_d\delta
      \int (|x|+|y|)|\widehat L(x,y)|\,dx\,dy ,                    \tag{5}
$$
图阶 $-d$ 用 $E^{-d}$ 的范数。直接将平移积分，$[a,D_\delta]$、$[k,D_\delta]$ 的同一图上盖分别为 $O_d(\delta^2),O_d(\delta)$。积分费用由固定阶光滑范数和支撑大小的固定幂控制，所用乘子的费用因此至多 $C(1+|n|)^m e^{-c r^2}$。$n$ 的幂次只取决于二维平移的次数，先取足够多的 $t$ 导数即可求和。$E^d$ 在最终误差上仍需支付，为此先只移入半份 $e^{-\log^2 a}$，保留另一半与 $e^{-\log^2 b}$ 在外。于是总误差为 $O(\sqrt\delta)$。这样可在真空一边作活动角替换，得
$$
          k_t=q,\qquad b_t=b+e^\ell/a .
$$

现在在真空一边用
$$
        \frac{i}{b+e^\ell/a}
               =\sigma\int_{\sigma v>0}e^{iv(b+e^\ell/a)}\,dv
                                                 \quad\text{按 Abel 极限}.
$$
成立因 $b\ge0,\ e^\ell/a>0$。先作 $\ell$ 的积分，再取 $v$ 极限。对 (3) 中 $e^{iv e^\ell/a}$ 任意次分部，所得负幂 $(1+|v|)^{-L}$ 只多付 $C_L(1+|\nu|)^L$ 和 $a$ 的固定幂。对任意固定阶 $a,k$ 导数同样，额外的 $v$ 幂可多分部支付。对数高斯支付 $a$ 两端的幂，$\chi$ 保证 $k$ 紧，故 (5) 所需的 Fourier 费用也有可积的 $v$ 尾。乘入 $\widehat\vartheta(k)$ 不改变输入，$e^{ivb}\widehat\vartheta(k)P_j=S_j(v)\Omega$。将各 $a,k$ 乘子按 (5) 换回输出，即得 (4)。Abel 系数可在这些上盖下先保留再去掉。所有乘子过槽均在全谱的图对偶完成，没有对零测横动量片取向量点值。

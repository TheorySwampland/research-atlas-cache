# 同时匹配均方跳幅与三次偏置

取 t16v [主值稿 (1)](../../20261211-tangent-uniqueness/transport/skeleton/principal.md)的实际场对、立方、$T_X,T_Y,d_X,d_Y,v$。本页假设 $T_X,T_Y$ 不成比例，故 $v$ 有严格正下界。给定 $0<a<1/4$ 和 $0<\zeta<1/4$，写
$$
 \begin{aligned}
 p(s)&=a+(1-2a)e^s/(1+e^s),\qquad
     g(s)=p'(s)/[p(s)(1-p(s))],\\
 c(s)&=(1-p(s),p(s)),\qquad D_*=\operatorname{diag}(d_X,d_Y),\\
 d(s)&=c(s)D_*c(s)^{\mathsf T},\qquad
 \nu(s)=(1-\zeta)v(\log[p(s)/(1-p(s))]).
 \end{aligned}                                                       \tag{1}
$$
$0<g\le1$，$|\partial^l g|\le C_l g$，$|\partial^l p'|\le C_l p'$。$\nu$ 有严格正下界，且所有函数的导数一致有界。

## 梯度

在 [延拓稿](flux.md) 的等体积小区常数空间 $V$ 上，令 $W$ 为标准白噪声向量，$\widehat T_i$ 是张量的三槽正交投影。置
$$
 A_s=(1-p)^2\widehat T_X-p^2\widehat T_Y,\qquad
 H_s(W)=\frac1{6d(s)} I_2(A_s(\cdot,-,-)).
                                                                    \tag{2}
$$
这里 $I_n$ 相对白噪声按 $E I_n(B)^2=n!\|B\|_2^2$ 归一。$E\|H_s\|^2=\|A_s\|^2/(18d(s)^2)$。只须固定足够细的有限划分，就可使它在所有 $s$ 上一致超过 $\nu(s)$ 一个正量。由 $A_s$ 对称，$H_s(W)$ 是
$$
       y\longmapsto \frac1{18\sqrt{d(s)}}
                     I_3(A_s)(y/\sqrt{d(s)})
$$
在 $y=\sqrt{d(s)}W$ 的梯度。

用 $y$ 的光滑偶截断将该奇势截至大球，在上述输入下截断梯度在 $L^2$ 中一致逼近 $H_s$。再减去小倍数的 $\sin\langle y\rangle$，使梯度在空间与白噪声合取期望为零，因这个修正势的平均梯度为 $e^{-d(s)/2}$。最后按与 $H_s$ 的内积乘常数，使所得梯度 $B_s(y)$ 满足
$$
   E\langle B_s\rangle=0,\qquad E\langle H_s,B_s\rangle_{L^2}=\nu(s),
                \qquad E\|B_s\|^2\le\nu(s)-c_0 .                    \tag{3}
$$
这里及下文未写出输入时，$B_s$、$P_r^s$ 均在 $y=\sqrt{d(s)}W$ 取值。$c_0>0$ 一致，因未截断时最后的平方范数为 $\nu^2/E\|H_s\|^2$。所有参数光滑且各阶导数一致有界，这可直接对有限维高斯积分求导。

## 概率

可取固定足够小的 $\eta>0$ 和满足[延拓稿 (1)](flux.md)的两种概率 $P^{0,s},P^{1,s}(y)$，使
$$
 \begin{aligned}
    \eta\sum_r rP^{1,s}_r(y)&= B_s(y),\\
 \eta^2\sum_r r^2 E\langle P^{i,s}_r\rangle&=\nu(s)\qquad(i=0,1).
 \end{aligned}                                                       \tag{4}
$$
具体地，留出很小的固定概率 $\beta$ 作双侧对称几何分布，底数 $\tau\in(0,1)$ 固定。在剩余质量内，按小区逐点对 $B_s/[\eta(1-\beta)]$ 用左右相邻整数作保均值插值。先对该实数加独立的有界、光滑密度、对称小扰动再插值，得到有界支撑且随输入光滑的整数概率。其均值未变，乘 $\eta^2$ 的额外方差为 $O(\eta^2)$。故含几何底在内的现有二阶矩至多
$$
              E\|B_s\|^2/(1-\beta)+O(\eta^2)<\nu(s).
$$
在非几何部分另以某概率加对称 $\pm R$，$R$ 为固定大整数，其余不变。这一概率取未补足量除以 $(1-\beta)\eta^2 R^2$ 即可。所有支撑界、导数界可依赖固定的 $\eta$。对 $P^{0,s}$ 按 $B_s=0$ 做同样构造。由奇势给出 $\Psi_s$，其梯度为 $B_s/\eta$，故适用[延拓稿](flux.md)。

取混合 $P^s=(1-g)P^{0,s}+gP^{1,s}$。记
$$
     P^*_r(s)=E\langle P_r^s\rangle,\qquad
     K_r(s)=E\langle H_s,P^{1,s}_r\rangle_{L^2}.
$$
它们满足
$$
 \boxed{\quad
 \sum r P_r^*=0,\quad \eta^2\sum r^2P_r^*=\nu,\quad
             \sum K_r=0,\quad \eta\sum rK_r=\nu .
 \quad}                                                             \tag{5}
$$
$K$ 有固定有限支撑。$P^*$、$K$ 随 $s$ 光滑，导数有一致的几何上界。$g$ 仅乘在实际偏置项上。在剥去 $g$ 后，(5) 的两个 $\nu$ 完全一致，这使[质量校正](mass.md)只需趋零的斜率余量。

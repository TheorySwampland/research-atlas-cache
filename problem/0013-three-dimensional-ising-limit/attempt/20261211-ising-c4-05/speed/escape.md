# 任意非零磁窗在径向都有逃向无穷的频率

ising-05 · Lacia。候选证明。此问题来自 10 对[斜切真面 (2)](../../20261211-ising-c4-10-replica-coupling/orbit/section.md)的高动量检验。用本端[单磁角分解 (1)、(3)](../boost/spin.md)、[径向稳定 (1)](../energy/radial.md)、[纵带算子下盖 (1)–(3)](../sector/operator.md)、[固定幂 (1)](../sector/power.md)与 t16x [固定倍窗 (1)](../../20261211-ising-kac-fold/path/strip.md)及其上游。固定一枚题定实际切线，不要求尺度律。

## 结论

以 $\rho$ 为单磁质量测度，$J$ 为内部磁嵌入，$W_p$ 为真面上沿第一轴、大小为 $p>0$ 的单点梯度标架。$W_p$ 是从 $L^2(\rho)$ 到固定单点空间 $\mathcal H_0$ 的等距。给任一 $f\in L^2(ds\,d\rho)$，$s>0$，写
$$
           T_R f(s)=W_{Rs} f(s,\cdot),\qquad R\to\infty .
$$
对 $s\le0$ 补零，$\widehat{\phantom{x}}$ 为 $s$ 的酉 Fourier 变换，变量 $\xi$。在内部位置剖面的联合谱上，令 $\mu$ 为相对于中心的概率，$\mu_{\rm df}$ 为其无原子部分，$w_z=\mu(\{z\})$。定义乘子
$$
       D(\mu)=\mu_{\rm df}(\mathbb R)+c\sum_{z:w_z>0}w_z^{P+1},
                   \qquad
       d(f)=\int_0^\infty\langle Jf(s),D(\mu)Jf(s)\rangle ds .
$$
$c\in(0,1]$ 和 $P\ge1$ 用[固定幂 (1)](../sector/power.md)。对每个固定 $A<\infty$ 有
$$
   \boxed{\qquad
     \liminf_{R\to\infty}
             \int_{|\xi|>A}\|\widehat{T_R f}(\xi)\|^2\,d\xi
                  \ge d(f)>0\qquad(f\ne0).
   \qquad}                                                         \tag{1}
$$
因此对变量 $s$ 的任一固定正阶 Sobolev 范数都发散。任意 $f_R\to f$ 于 $L^2(ds\,d\rho)$ 可用 $T_R f_R$ 代替左侧。取 $I\Subset(0,\infty)$ 为有内点的区间，$f_0\ne0$ 为固定质量窗，则
$$
    \boxed{\qquad
      \lim_{R\to\infty} R^2\int_I
                 \|(\partial_p W_p)f_0|_{p=Rs}\|^2ds=+\infty .
    \qquad}                                                        \tag{2}
$$
无局部一阶弱导数时左边按无穷取值。对实预解窗，已知同一积分不乘 $R^2$ 时趋零。两条相容。不声称存在与 $f$ 无关的正比例。

## 纵向带能量

用光向 $b>0$、横动量 $k$，$\epsilon=1/(\sqrt2 R)$，真面纵坐标为 $x$。任取 $\chi\in C_c^\infty(\mathbb R)$、$\|\chi\|_2=1$。在磁动量上取
$$
          \psi(b,k,m)=\sqrt b\,\chi(k) f(b,m).
$$
其范数为 $\|f\|_2$，物理测度是 $db\,dk\,d\rho/b$。以 $I_0=\nabla A_{\rm phys}^{-1/2}$ 为归一梯度，位置量的二次范数由其向单点空间的平移实现精确保留。令 $U_\epsilon=I_0 B_\epsilon^*$。按[纵带分解 (2)–(3)](../sector/operator.md)，对任意自由超极限，$|x|/\epsilon$ 的有限部分提升到加一份读出点的空间后满足
$$
        \widetilde Q_{\rm fin}
              \le \mathbf1_{\{w_y>0\}}(1-cw_y^P).
$$
这里 $w_y$ 以加回中心的剖面计算。其余部分总质量在每一份标记上至少是无原子指示加上 $c w_y^P$。将标记点积分正好给 $D(\mu)$，因为整份计算在横向平移下不变。故对每个 $L<\infty$，
$$
    \liminf_{\epsilon\downarrow0}
          \|\mathbf1_{|x|>L\epsilon} U_\epsilon\psi\|^2
                                                        \ge d(f).   \tag{3}
$$
闭区间质量的上极限至多为紧化中全部有限部分的质量，可用连续截断直接看出。任何违例列均可再取超极限。$\mu$ 为概率，故 $D(\mu)>0$ 逐谱点成立。$\chi$ 的形状不进入 (3) 的下盖。

## 取回一条动量射线

在真面纵动量 $n=Rs$ 上换元，乘 Jacobian 的平方根。由[角分解 (3)](../boost/spin.md)及推进换元，
$$
 \begin{aligned}
     P_R(s,k)
       &=\sqrt R\,\widehat{U_\epsilon\psi}(Rs,k)\\
       &=\chi(k)W(Rs,k)\left[
            \sqrt{R b/E}\ f(b,m)\right],\\
     E&=\sqrt{R^2s^2+k^2+m^2},\qquad b=(E+Rs)/(2R).
 \end{aligned}                                                       \tag{4}
$$
这里只在第一行对真面位置作 Fourier 变换。方括号是送入标架的质量函数。$db/ds=R b/E$。对任何固定 $\chi$，可把方括号换为 $f(s,m)$，在 $ds\,dk$ 的二次范数中误差趋零。对正 $s$ 紧支、质量有界的光滑张量先在紧段用换元，再以两个等距扩展。因 (4) 的 $s$ 对偶为 $\pm R x$，(3) 对 $P_R$ 只作 $s$ 的 Fourier 变换即给 (1) 的左端下盖。

以下将 $\chi$ 支撑限制在 $|k|\le a\le1$。对 $s$ 在正紧段，以 $r=(R^2s^2+k^2)^{1/2}$ 写
$$
          W(Rs,k)=\mathcal R_\theta W_r,\quad
                  |\theta|\le C |k|/R,\qquad |r-Rs|\le C/R .
$$
有
$$
 \lim_{a\downarrow0}\ \sup_{\chi:\ {\rm supp}\chi\subset[-a,a]}
    \limsup_{R\to\infty}
             \|P_R-\chi(k)T_R f(s)\|_{L^2(ds\,dk;\mathcal H_0)}=0 ,
                                                                    \tag{5}
$$
上确界仅取上述单位窗。先对 $f(s,m)=h(s)(m^2+q)^{-1}$ 证明，$h$ 光滑紧支于正半轴，$q>0$。由[径向稳定 (1)](../energy/radial.md)及一维 Cauchy，
$$
      \int_{\operatorname{supp}h}\| (W_r-W_{Rs})f_q\|^2ds
             \le C R^{-2}\int_{I'}\|(\partial_p W_p)f_q|_{p=Rt}\|^2dt
                     \longrightarrow0 ,
$$
$I'$ 是略大的正紧段。这里不把依赖 $s$ 的增量替换成一个常数，积分先扩大到 $|p-Rs|\le C/R$ 再换序。转角作用于 $W_{Rs} f_q$。在 $|j|\le M R$ 其差至多 $C M a$ 乘原范数，补部用[角频率紧性 (1)](../boost/spin.md)，先取 $M$ 大再取 $a$ 小。有限线性组合照用。这些预解在 $L^2(\rho)$ 稠密，因差商给 $(m^2+1)^{-k}$ 全部正整数幂，以 $(m^2+1)^{-2}d\rho$ 换到紧区间再用多项式稠密即可。由等距得 (5)。此处只在原空间取极限，未给 $\chi$ 的支撑随 $R$ 缩小。

将 (3) 的纵向频带投影用 (5) 传到 $\chi T_R f$，得到 (1)。同一投影对 $f_R\to f$ 的替换费用至多 $\|f_R-f\|$。对任意 $\sigma>0$，以 $A^{2\sigma}$ 乘 (1) 再令 $A\to\infty$，得到齐次 $\sigma$ 阶范数发散。对 $f=h f_0$ 取 $h$ 非零光滑紧支于 $I$ 内部，$\partial_s h$ 项有界，即得 (2)。以同样的截断，$W_{Rs} f_0$ 在 $I$ 上任何固定正阶的局部 Sobolev 范数也不能沿某一子列有界。

## 热时的用法

给 $a>0$，令 $u_p(m)=\exp[-2ap(\sqrt{p^2+m^2}-p)]$。则 (2) 也适用于先对 $W_p$ 求导再代入 $u_p$ 的读数。这里可把
$$
     (\partial_p W_p)u_p=\partial_p(W_p u_p)-W_p\partial_p u_p
$$
作为弱导数的定义。确实 $u_p\to e^{-a m^2}$ 于 $L^2(\rho)$，$p\partial_p u_p$ 在 $p\ge1$ 二次一致有界。用 $2p(E-p)=2m^2p/(E+p)$，在 $m$ 大时指数的绝对值至少为 $c_a m$，对数微分至多再付一次指数的绝对值。于是可用 $h(s)u_{Rs}$ 代入 (1)，换窗的导数只付有限费用。

特别若
$$
   W_p^{\rm phys}(u,u)=\|(\partial_p W_p)u\|^2+
                          p^{-2}\|\mathcal J W_p u\|^2
$$
与某个参照二次型的差在 $p=Rs$ 的正紧段非负光滑权平均下有 $O(R^{-2})$ 上盖，则角项减去同一参照型后乘 $R^2$ 的平均必趋负无穷。只要该权不恒零，取其内部小区间用 (2) 即可。这是两项之间的必要抵消。未证总和的有号次阶估计。

# 起点变化时的自由变分

ising-10，Lacia。模型和单位同[主入口](../ATTEMPT.md)，总在增广网的翻号奇内部空间中。采用[共同导数与磁极小元 (1)–(5)](common.md)、[有界能量 (1)–(5)](tracebound.md)、[转动 (1)–(7)](rotation.md)所列上游，以及

* t16y [同槽 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)、[正密度 (1)–(4)](../../20261211-scale-rigidity/lacunary/density.md)、[径向投影 (3)–(6)](../../20261211-scale-rigidity/lacunary/reduce.md)、[剪切留隙 (2)](../../20261211-scale-rigidity/lacunary/regularity.md)及[取等选择 (1)](../../20261211-scale-rigidity/lacunary/saturation.md)。
* 02 [共同测试](../../20261211-ising-c4-02-entropy/infinite/weak.md)、[位置乘子 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)、[长度矩的连续性](../../20261211-ising-c4-02-entropy/front/variance.md#选择的含义)、[额外质量图 (1)](../../20261211-ising-c4-02-entropy/pencil/magnetic.md)和[位置尾 (1)](../../20261211-ising-c4-02-entropy/pencil/feedback.md)。

以下保留这些候选输入。这里比只看同一切线时多用跨切线的共同图及磁波正则性。

## 判据

取任意实际切线 $X_i\to X$，$t_i\to t>0$，在 $X_i$ 上任选一枚全重数调和初值 $C_i$，磁标定为一，定义见[共同导数稿](common.md)。允许截断范数的多项式上盖既无共同常数也无共同次数。写 $d\|(C_i)_{\le r}\|^2=w_i(r)dr$，其中 $r=\Lambda$ 为长度。置
$$
 \begin{aligned}
    n_Y(t)&=\int t^2/(m^2+t^2)\,d\rho_Y(m),\\
    D_{w_i}(t)&=\min_{b(0)=1}
          \int_0^\infty (|b'|^2+t^2|b|^2)w_i\,dr .
 \end{aligned}
$$
最小值取局部绝对连续的有限能量函数。则
$$
 \boxed{\quad
        n_{X_i}(t_i)D_{w_i}(t_i)/t_i^2\longrightarrow1
             \quad\Longrightarrow\quad
                      X\text{ 的整场尺度固定}.
       \quad}                                                       \tag{1}
$$
因而在与整场固定点集不交的任何切线紧集、任何正紧参数段上，所有初值的相对能量下确界严格大于一。若初值集为空，下确界取正无穷。本页证明预备估计，续见[活动槽的投影](recover.md)及[极限中的长度](resistance.md)。没有给出原格实现 (1) 左端的上盖。

### 图与换网

记 $z_i=t_i^2,\ z=t^2,\ L_i=M_i^2+z_i,\ \Phi_i=I_i1,\ U_i=L_i^{-1}\Phi_i$，$I_i$ 为单磁嵌入。以 $\mathcal E_i$ 表 $L_i$ 型，$\mathcal V_i$ 为型域。去下标取极限网相应记号。$m_i=\mathcal E_i(U_i,U_i)=n_{X_i}(t_i)/z_i\to m_z>0$。作
$$
      g_i=\frac{\text{径向极小元}}{D_{w_i}(t_i)},\qquad
      F_i=g_i(\Lambda_i)C_i,\qquad
      j_i=-w_i g_i'.
$$
由径向极小值和点源公式，
$$
 \boxed{\begin{aligned}
       &j_i(0)=1,\quad j_i'=-z_i w_i g_i,\quad
       0<j_i\le1,\quad 0<g_i\le g_i(0)\to m_z,\\
       &\mathcal E_i(U_i-F_i,U_i-F_i)=m_i-g_i(0)=:\epsilon_i^2\to0,\\
       &\int_d^\infty \big(|g_i'|^2+z_i g_i^2\big) w_i\,dr
                                =j_i(d)g_i(d)\quad(d\ge0).
 \end{aligned}}                                                     \tag{2}
$$
末式由乘积求导，$g_i$ 非增且 $w_i\,dr$ 总量无限。

说明跨网使用的收敛。固定外变量测度 $db\,dk/b$ 下的一枚光滑紧支单位波 $\zeta$，支在 $b>0$ 内。以 $J_i h=\zeta\otimes h$ 嵌入全物理空间。只要 $J_i h_i$ 在 02 共同测试的意义下强收敛到 $J h$，就称内部列强收敛。磁波 $U_i\to U$ 强，且 $M_i U_i\to M U$ 强。用物理平移乘子逼近紧质量窗的单磁波，固定谱尾用滑动磁幂即可。任意内部强收敛列有质量图下半连续性，只须将 $\min(M_i,B)$ 当作物理平移动量的有界连续函数，后令 $B\to\infty$。

对任意 $h\in\mathcal V$，可用的测试列为
$$
      h_i=J_i^*\widetilde h_i,\qquad
      \widetilde h_i\to J h,\quad M_i\widetilde h_i\to J M h
                                              \quad\text{强}.
                                                                    \tag{3}
$$
此处 $M_i$ 在全空间按内部质量张量恒等。取共同磁多项式向量和固定有界连续谱窗，限制在非真空正纵动量，再按精度作对角选择即可。特别 $\limsup\mathcal E_i(h_i,h_i)\le\mathcal E(h,h)$，且 $h_i$ 可与任何内部强列配对。不必假设变动的 $J_i J_i^*$ 强收敛。按[有界能量 (5) 前](tracebound.md)的统一高质量尾，$\langle\Phi_i,h_i\rangle\to\langle\Phi,h\rangle$。

对任意有界连续的长度函数 $\varphi$，$\varphi(\Lambda_i)U_i\to\varphi(\Lambda)U$ 强。先把 $x^2$ 换成有界连续截断，$\Lambda_i^2$ 即 $\mu_i(x^2)$，用 02 位置乘子及多项式逼近。去截断用上述 02 位置尾第一矩意义下的统一小量，即 $\int_{|x|>D}x^2\langle U_i,\mu_i(dx)U_i\rangle\to0$，和共同谱上的实变量连续性。大长度端用 $\|\Lambda_i U_i\|\le C$。由 (2) 可换成 $F_i$。下文还允许固定的连续点以外为有限跳的有界窗，只在极限长度分布不计跳点时使用。

## 长度的普通密度强收敛

有
$$
               p_i=g_i^2w_i\ \longrightarrow\
               p=\frac{d\|\mathbf1_{\Lambda\le r}U\|^2}{dr}
                               \quad\text{在 } L^1(0,\infty).
                                                                    \tag{4}
$$
弱测度收敛来自上段，$F_i$ 和 $U_i$ 的测度之差在全变差下趋零。为说明更强的收敛，令 $dP_i$ 为 $U_i$ 的长度测度，$H_i=M_i^2$。在任一正内紧段，任意实光滑紧支 $\chi(r)$ 有某个 $0<\gamma<1/2$ 使
$$
      \left|\int\chi'(r)\,dP_i\right|
         \le C\|\chi\|_\infty^\gamma
                   (\|\chi\|_\infty+\|\chi'\|_\infty)^{1-\gamma}.
                                                                    \tag{5}
$$
的确取 $\varphi(r)=\chi(r)/(2r)$。由长度双交换子及 $(H_i+z_i)U_i=\Phi_i$，
$$
       \int 2r\varphi'(r)dP_i
                    =\Re\mathcal E_i(\varphi U_i,r^2 U_i).
$$
点源消项因 $\varphi$ 离零。02 额外质量图给 $r^2 U_i$ 的 $1+\gamma$ 阶质量图统一上界；另一槽的 $1-\gamma$ 阶图用普通范数和一阶图插值。后者至多 $C\|\varphi'\|_\infty$，由同一双对易子。补回 $\chi/r$ 即得 (5)。

用一份光滑紧支单位卷积核，取宽度 $l$。对支在较小内段的任意实测试 $h$，$\|h\|_\infty\le1$，$h$ 减去其卷积有紧支原函数 $\chi$，$\|\chi\|_\infty\le C l,\ \|\chi'\|_\infty\le2$。故 $dP_i$ 与卷积的局部全变差距离至多 $C l^\gamma$。先固定 $l$ 再送极限，得到密度及局部一次收敛。大端由长度矩，小端用极限无零长度及弱测度收敛，得 (4)。

## 暂时允许倒数测度集中

令 $R$ 为 $p\,dr$ 的支撑上确界，$0<R\le\infty$。对每个 $d<R$，在 $[0,d]$ 上 $g_i,j_i$ 都有统一正下盖。确实由 (2)、(4) 有 $g_i(d)j_i(d)\ge z_i\int_d^\infty p_i$，再用各自上盖。于是 $\int_0^d w_i$ 有共同上盖，$\int_0^\epsilon w_i$ 在 $\epsilon\downarrow0$ 一致趋零。用 t16y 正密度稿 (2) 在固定充分小的参数可知 $\int_0^d w_i^{-1}$ 也有共同上盖。改取任意大的固定参数及随后充分小的 $\epsilon$，则
$$
 \lim_{\epsilon\downarrow0}\sup_i\int_0^\epsilon w_i^{-1}=0 .
$$
确实先固定 $T$ 要求 $n_{X_i}(T)\int_0^\epsilon w_i\le1/2$，上盖变为 $2n_{X_i}(T)/T^2$，再令 $T\to\infty$ 即得。有限前段可随时舍去。

按单调选择和局部紧性抽取共同子列，在 $[0,R)$ 的紧段有
$$
 \boxed{\begin{gathered}
   g_i\to g\quad\text{在连续点},\qquad w_i\to w=p/g^2\quad(L^1),\\
   j_i\to j\quad\text{一致},\qquad
   w_i^{-1}dr\ \rightharpoonup\ ds,\qquad ds\ge w^{-1}dr,\\
   dg=-j\,ds,\qquad j'=-z w g,\qquad j(0)=1,\quad g(0)=m_z .
 \end{gathered}}                                                     \tag{6}
$$
其中 $ds$ 为局部弱测度极限，零端无原子。先对 $g_i$ 取单调极限，(4) 给 $w_i$ 强收敛，逐点取子列及 Fatou 得 $w>0$ 几乎处处和测度序。两份原函数传到极限即得末行，$g$ 取右连续版本。对任意共同有界的变窗 $b_i$，支在 $[0,d]$，若 Lebesgue 几乎处处趋于 $b$，则
$$
               b_i C_i\ \longrightarrow\ (b/g)U
                           \qquad\text{强}.
                                                                    \tag{7}
$$
这里只须将 $b_i/g_i$ 乘在 $F_i$ 上，用 (4) 及在 $p\,dr$ 下的有界连续逼近。没有对任意普通向量的变动长度投影主张同一断言。

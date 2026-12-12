# 由固定动量盘到增大的质量窗

沿用[零质量磁标定 (1)–(7)](source-charge.md)及其候选前提，另用 05 [径向导数 (1)–(5)][radial]、[角向导数 (1)–(4)][angular]、[三类磁波远尾 (2)][border]和[全纯质量窗 (1)–(5)][hol]。以下固定任一实际切线 $X$。$I(\mathbf p)$ 为磁质量空间到单点能量空间的等距，$\theta=2\beta-1<1/2$，$N_X(a)=1/(aK_X(a))$。对 $b_{a,t}$ 用[零质量稿](source-charge.md)相位约定。下文保留 $a\ge2$，$a^{-2}\le t\le1$，不用对这一段的任何范数另加假设。

## 磁核

令 $f$ 为 05 [全纯窗][hol]中的 $d(m^2)$ 或 $f(m)=(1+m^2)^{-1}$；可取这些窗的固定有限线性组合，其中全纯窗类已在偶 Schwartz 空间稠密。记
$$
 b_{a,t}(\mathbf p; f)
       =\langle I(\mathbf p)f,\widehat W_{a,t}(\mathbf p)\rangle,
     \qquad G_t(x)=(4\pi t)^{-1}e^{-|x|^2/(4t)} .
$$
有一致估计
$$
 \boxed{\quad
     \| b_{a,t}(\cdot;f)-\overline{f(0)}G_t(\cdot-2at e_1)\|_1
        \le C_f\sqrt{N_X(a)}\left[\sqrt t+
                          \frac{\log(2+a)}{\sqrt a}\right] .
          \quad}                                                    \tag{1}
$$
特别允许 $2at\to\infty$，在 $t N_X(a)\to0$ 时这个磁标定仍有绝对消失误差。动量中心可达 $o(a^{2-2\beta})$。并可取 $f_L(m)=L^2/(m^2+L^2)$，$L\ge1$，这时右端可用
$$
         C L^{-3/2}g_X(1/L)
           \sqrt{N_X(a)}
              \left[\sqrt t+\sqrt{L/a}\log(2+a L)\right].
                                                                    \tag{2}
$$

## 动量环的导数上盖

置 $v(\mathbf p)=I(\mathbf p) f$。在固定动量盘内，$f=(1+m^2)^{-1}$ 时[零质量稿 (2)](source-charge.md)仍成立。只需将实时间波的远尾输入换为[三类磁波远尾 (2)][border]中固定紧动量包络乘实预解的情形。推进算子在这类波上仍为 $-iE\partial_{p_i}$，因为可先截断质量，去截断用 $\int(1+m)|f(m)|^2d\rho_X<\infty$。因此同稿 (3)–(7) 可用。对全纯窗直接用原结果。

关键是下列按每一水平大动量环平均的上盖。写 $p=|\mathbf p|$，$\|\nabla v(\mathbf p)\|^2=H(p)$ 取旋转不变版本，这是由单点等距的旋转协变得到的。则
$$
                \int_R^{2R} H(p)\,dp\le C_f R
                                     \qquad (R\ge1).
                                                                    \tag{3}
$$
用极坐标即分为两项。径向导数平方由[径向导数 (1) 及 (5) 后][radial]，角导数除以 $p$ 的平方由[角向导数 (1)][angular]和[全纯窗 (1)][hol]。这里只取共同上盖，不需任何极限。角权可取在 $[1,2]$ 上有正下盖的固定紧支光滑权。$p\le1$ 用固定盘上的 $H(p)p$ 可积，且 (3) 可扩到 $R$ 有任意固定正下盖的范围。

对 $a l\ge1$，$0<l\le1$，有
$$
      \int_l^{2l}\int_{\mathbb R^2}
               e^{-|\mathbf p-2as e_1|^2/(4s)}
                   H(p)\,d^2\mathbf p\,ds
                                   \le C_f l^2.                    \tag{4}
$$
事实上取 $R=a l$，在 $R\le p\le8R$ 上，角积分与时间积分分别至多
$$
        C\sqrt l/R,\qquad C\sqrt l/a .
$$
将指数按 $(p-2as)^2+4asp(1-\cos\varphi)$ 分开即得。再乘 $p\,dp$ 下 (3) 给的 $C_f R^2$。在 $p<R$ 及 $p>8R$ 处保留 $e^{-c(R+p)^2/l}$，按 (3) 及固定盘上盖求和即可。若 $a l<1$，则 (4) 右端可换成 $C_f l^2(1+|\log l|)^2$，来自[固定盘 (2)](source-charge.md)，盘外仍用二幂求和。

## 热方程的源

在[零质量稿 (5)](source-charge.md)直接用全动量方程。在 $s\in[l,2l]$，$X_s=\mathbf p-2as e_1$，设
$$
          Z_s=\| e^{|X_s|^2/(8s)} \nabla_{\mathbf p}\widehat W_{a,s}\| .
$$
由 (4) 和 Cauchy，源在一次时间和一次空间的费用至多
$$
      C_f l\,(1+\mathbf1_{a l<1}|\log l|)
                                    \left(\int_l^{2l} Z_s^2ds\right)^{1/2}.
                                                                    \tag{5}
$$
取至 $t$ 的所有二幂档。按[零质量稿 (6)](source-charge.md)，$l\ge a^{-2}$ 时根号至多 $C\sqrt{N_X(a)/l}$。小于 $a^{-2}$ 的各档保持真实 $K_X$，总费用至多 $C_f a^{-1}\sqrt{N_X(a)}(1+\log a)$，如原证明。故 $l\ge1/a$ 的各档贡献至多 $C_f\sqrt{t N_X(a)}$，其余各档至多 $C_f\sqrt{N_X(a)/a}\log(2+a)$。在 $a$ 固定时，$b,\nabla b$ 由等距和[零质量稿 (3)](source-charge.md)受 $W,\nabla W$ 上盖，故可先在扩大的动量盘上积分再送半径到无穷，所有截断误差由同一高斯尾消失。时间零端仍是 (4) 后所证的初值。由普通热半群的一次收缩得 (1)。

对 (2)，取长度单位 $r=1/L$，$Y=X_{[r]}$，则 $a'=a/r,\ t'=t r^2$，$\mathbf p'=r\mathbf p$。由[实预解窗换元 (3) 前][angular]，$I^X(\mathbf p) f_L$ 对应 $I^Y(\mathbf p') f_1$ 乘 $\sqrt r\,g_X(r)$。$W$ 的二次空间范数因子为 $\sqrt r/g_X(r)$，表示在 $d^2\mathbf p$ 下时再付 $r$。故 $b^X_{a,t}(\mathbf p;f_L)=r^2 b^Y_{a',t'}(\mathbf p';f_1)$，高斯核同样，整个一次误差不变。代入 (1) 并用 $N_Y(a')=rK_X(r)N_X(a)$，即得 (2)。

## 一份不读历史的下盖

令 $M_X(t,a)=\|W_{a,t}\|^2$。由 (2)，对 $a$ 充分大及全段 $a^{-2}\le t\le1$，
$$
 \boxed{\quad
       t M_X(t,a)\ge c(1+t N_X(a))^{-\theta/(2-\theta)} .
        \quad}                                                      \tag{6}
$$
取 $L=C_0(1+t N_X(a))^{1/(2-\theta)}$。$g_X(1/L)\le C L^\beta$，故 (2) 首项至多 $C C_0^{\beta-3/2}$，次项至多 $C L^{\beta-1}\sqrt{N_X(a)/a}\log(2+a L)$。这里 $N_X(a)\le C a^\theta$，所以先取 $C_0$ 充分大，再取 $a$ 充分大，整份误差小于单位高斯在单位圆内质量的一半。于是 $b(\cdot;f_L)$ 在中心 $2at e_1$、半径 $\sqrt t$ 的圆盘上的积分模有固定正下盖。用 Cauchy，
$$
              c\le C\sqrt{t M_X(t,a)}\,\|f_L\|_{L^2(\rho_X)},\qquad
              \|f_L\|_{L^2(\rho_X)}^2\le C K_X(1/L)/L\le C L^\theta .
$$
得 (6)。特别固定任意 $0<t_0<t_1<\infty$，可由[高斯窗 (2)](source-window.md)及非增性推得
$$
                \inf_{t_0\le t\le t_1}m_X(a,2at)
                              \ge c_{t_0,t_1} a^{-\theta^2/(2-\theta)}.
                                                                    \tag{7}
$$
确实在 $t=t_1$ 的较大固定倍数上用 (6)，允许先固定倍数换单位。高斯平均在 $2at_1$ 以下的尾至多 $C N_X(a)e^{-c a^2}$，高斯窗的绝对误差幂为 $\theta-1$，严格小于 $-\theta^2/(2-\theta)$。故中心向左的全部这些频率有共同下盖。这里允许幂损失，不能由此替代 10 [径向判据 (2)][green]在有界历史下的常数。

[radial]: ../../../20261211-ising-c4-05/energy/radial.md
[angular]: ../../../20261211-ising-c4-05/energy/resolvent.md
[hol]: ../../../20261211-ising-c4-05/energy/holomorphic.md
[border]: ../../../20261211-ising-c4-05/energy/border.md
[green]: ../../../20261211-ising-c4-10-replica-coupling/orbit/green.md

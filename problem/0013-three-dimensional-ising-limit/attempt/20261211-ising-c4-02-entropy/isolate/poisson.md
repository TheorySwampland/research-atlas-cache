# 用条带调和延拓消去回归磁压力的变系数

ising-02（t17d），Lacia。采用[复预解参数稿 (1)–(2)](complex.md)、[右半面回归稿 (1)–(4)](sector.md)、[复距离稿 (4)–(6)](ward.md)、[磁点导数 (1)](center.md)、[原格回归平方 (1)](../front/balance.md)中的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、同一份实际归一磁切线和候选前提。所读五篇 Git blob 为 64985f99、75acc599、8efaf813、f32e7382、f47482ed。本稿可直接从复预解参数稿的方程出发，不依赖[小角相关项](correlation.md)。不假设伸缩律。

## 结论

若 Comparator C 失败，按原格回归平方稿取同一份不变 Radon 测度 $m_*$，允许总量无穷。取任意 $0<T\le\pi/2$。以下 $r=e^s,\ z=r e^{i\theta}$，
$$
 \begin{aligned}
   P_X(s,\theta)&=8r^2 N_X(r,\theta),\\
   Y_X(s,\theta)&=r^2 F_X(r,\theta)=r^2\sin^2\theta\,D_X(r,\theta),\\
   N_X(r,\theta)&=\int\frac{m^2+\Re z}{|m^2+z|^4}\,d\rho_X(m),\\
   D_X(r,\theta)&=4\int\frac{m^2}{|m^2+z|^4}\,d\rho_X(m)
            -\langle J R_z,\kappa J R_z\rangle,\qquad
                     R_z(m)=(m^2+z)^{-1}.
 \end{aligned}
$$
本页 $Y$ 是压力读数，$H_\theta$ 表从条带 $0<\theta<T$ 下边到高度 $\theta$ 的 Poisson 算子，上边界值为零。只用磁二点构造权
$$
 \begin{gathered}
    Q_X(s)=\int_0^T \big[H_\theta P_X(\cdot,\theta)\big](s)\,d\theta,
     \qquad w_{0,X}=1/Q_X,\qquad w_X(s,\theta)=(H_\theta w_{0,X})(s),\\
    k_{T,X}=-\partial_\theta w_X(0,T)>0,
            \qquad c_X(s,\theta)=1-\partial_s\log w_X(s,\theta).
 \end{gathered}                                                     \tag{1}
$$
给定 $T$，$k_{T,X}$ 关于实际切线连续，具有共同正下界和有限上界。在下文全部 $m_*$ 积分中读 $s=0$。有
$$
 \boxed{\quad
  0<\sin^2 T\int k_{T,X}D_X(1,T)\,dm_*
      =\int_0^T\int
          \left(8 w_X E_{c_X,X}(1,\theta)+P_X\mathcal V_X\right)
                                      dm_*\,d\theta<\infty .
       \quad}                                                       \tag{2}
$$
两个被积项均非负。第一项为整份零向应力迹余项平方，第二项为下文 (6) 的二点方差。该严格正号对每个 $T$ 都成立。与磁权概率的平均不同，此处取权前的 $m_*$ 仍支于原格非固定部分。

## 逐条分部

以下常把 $X$ 略去。复预解参数稿的 $E_c$ 为
$$
   E_c=\|M V_c\|^2+(\Re z)\|V_c\|^2,\qquad
   V_c=(M^2+z)^{-2}\left(\mathcal U_\Theta(z)
                                    -(1/2+c)\mathbf x\right),
                          \qquad\mathbf x=J1 .
$$
在实正轴以外，用该稿质量图给出的全纯延拓。$0<\theta<T$ 时 $\Re z>0$，所以 $E_c\ge0$，且等号意味着整个 $V_c$ 为零。

记 $\partial=\partial_s$。复预解参数稿 (1) 两边乘 $r^2$ 后，用 $\lambda=c-1$ 得
$$
  8r^2 E_c=(\partial-\lambda)^2(P-Y)
         +Y_{\theta\theta}-2\cot\theta\,(\partial-\lambda)Y_\theta
         +\lambda^2 Y .                                            \tag{3}
$$
这里先以常数 $\lambda$ 作完微分，再于所读点代入 $-\partial\log w$。对任意 $U$ 有
$$
   w(\partial-\lambda)^2 U
                      =\partial^2(wU)-wU\partial^2\log w .
$$
把 $U=P-Y$ 代入，并用 $w_{ss}+w_{\theta\theta}=0$ 得
$$
 \begin{aligned}
   8r^2 w E_c
        &=\partial^2\big(w(P-Y)\big)-2\cot\theta\,\partial(wY_\theta)\\
        &\quad+\partial_\theta(wY_\theta-w_\theta Y)
                                   -wP\partial^2\log w .
 \end{aligned}                                                     \tag{4}
$$
这一步使用 $w Y\partial^2\log w+w\lambda^2Y=w_{ss}Y$，故没有留下 $Y$ 前的变系数。积分时前两项消去，角向项在下边 $Y=Y_\theta=0$，上边 $w=0$。

## 二点正项

写出核
$$
  (H_\theta h)(s)=\int_{\mathbb R} h(s+t)K_\theta(t)\,dt,\qquad
  K_\theta(t)=\frac{\sin(\pi\theta/T)}
                  {2T\big(\cosh(\pi t/T)-\cos(\pi\theta/T)\big)}.
                                                                    \tag{5}
$$
这是非负偶核，总积分为 $1-\theta/T$。可直接微分验证调和性，代 $u=e^{\pi t/T}$ 积分得总量，再用两端极限确认边值。置 $b_0=\partial\log w_0,\ b=\partial\log w$。则
$$
 \begin{aligned}
     w\partial^2\log w
           &=H_\theta(w_0\partial b_0)+\mathcal V,\\
     \mathcal V(s,\theta)
           &=\int_{\mathbb R} K_\theta(t) w_0(s+t)
                            (b_0(s+t)-b(s,\theta))^2\,dt .
 \end{aligned}                                                     \tag{6}
$$
将 $w_{ss}=H_\theta (w_0(\partial b_0+b_0^2))$ 和 $w_s=H_\theta(w_0 b_0)$ 代入即得。

一般地，令 $a_X(t)=e^{-3t/2}K_X(e^{-t/2})$，$K_X$ 是单位距离归一的磁二点。令 $X_t=\sigma_{-t/2}X$。则
$$
  P_X(t+s,\theta)=a_X(t)P_{X_t}(s,\theta),\qquad
  w_X(t+s,\theta)=a_X(t)^{-1}w_{X_t}(s,\theta).
                                                                    \tag{7}
$$
$Y,Q$ 服从 $P$ 的换元，$w_0$ 服从 $w$ 的换元，$b_0,b,\partial b_0$ 只移动 $X$。这由复预解参数稿的换元和 (5) 得出。因此
$$
 \begin{aligned}
  \int_0^T\int P(0,\theta)
             H_\theta(w_0\partial b_0)(0)\,dm_*\,d\theta
    &=\int Q(0)w_0(0)\,\partial b_0(0)\,dm_*\\
    &=\int \partial b_0(0)\,dm_*=0 .                                \tag{8}
 \end{aligned}
$$
首行将 $P_X(0,\theta) w_{0,X}(t)\partial b_{0,X}(t)$ 换成 $P_{X_t}(-t,\theta) w_{0,X_t}(0)\partial b_{0,X_t}(0)$，再用不变性和 $K_\theta$ 的偶性。末行用[回归端点平衡 (7)](../balance/return.md)，允许原函数 $b_0$ 本身不可积。于是 (4) 的两端积分后，(6) 只给非负的方差项。这证明了 (2) 的等式，下面给出所需的收敛核对和严格性。

## 收敛核对

固定 $T$。用 $\eta_+=3/2-\alpha<1$，$\alpha>1/2$ 是严格滑动下幂。由滑动估计
$$
                  a_X(t)+a_X(t)^{-1}\le C e^{\eta_+ |t|}.
$$
单位参数的 $P$ 及任意固定阶导数有共同上界，$P$ 在闭角段有共同正下界。后一断言也可只在下边附近使用，那里来自 $n_X(1)>0$。若取到 $\pi/2$，则严格滑动下幂排除磁谱全在零点，结合磁二点紧性和连续性即可。对任意 $0<\lambda<\pi/T-\eta_+$，
$$
       \int K_\theta(t)e^{(\eta_++\lambda)|t|}\,dt\le C(T-\theta).
$$
因此 $Q(0),w_0(0)$ 和 $w(0,\theta)/(T-\theta)$ 都有共同正下界、有限上界，任意固定阶 $s$ 导数有共同上界。它们连续依赖切线，因磁二点的正规族收敛和复距离稿的预解式积分表示。上边有
$$
      k_{T,X}=\frac{\pi}{2T^2}\int_{\mathbb R}
                   \frac{w_{0,X}(t)}{\cosh(\pi t/T)+1}\,dt.
$$
于是 (1) 后的上、下界成立。$w_\theta$ 在闭条带的单位参数附近有界连续，这也可由 $w_{\theta\theta}=-w_{ss}$ 和内段上界直接取得。

为核对无穷测度下的收敛，取右半面回归稿的可测包络 $H_0$，使 $L(X)=H_0(X)^{1-\epsilon}$ 可积，有限分支可用常数。记 $\gamma_X=1-c_0(X)$，$c_0(X)=-(1+K'_X(1))/2$ 来自复距离稿。对 $j=1,2$，有
$$
    |(\partial+\gamma_X)^j P_X(t,\theta)|
               \le C a_X(t)e^{\lambda|t|}L(X) .                    \tag{9}
$$
确实在单位参数用复距离稿 (6)。转至 $X_t$ 后再用 $\Omega_{X_t}\le e^{\rho |t|/2}\Omega_X$ 和该稿 (4) 后的 $|c_0(X_t)-c_0(X)|$ 上盖，先取 $\rho,\epsilon$ 及中间指数充分小。由 (5) 可把同类单位参数上盖传给 $Q$，再用倒数微分得 $|(\partial-\gamma_X)^j w_{0,X}(0)|\le C L(X)$。同理按 (7) 在 $t$ 处只多 $a_X(t)^{-1} e^{\lambda|t|}$，故
$$
       |(\partial-\gamma_X)^j w_X(0,\theta)|
                         \le C (T-\theta)L(X),\qquad j=1,2 .
$$
利用各正下界，可知 $\partial b_0,\partial b,b-\gamma_X$ 均有 $C L(X)$ 上盖。特别是 (8) 可先对 $|\partial b_0|$ 用 Tonelli，所得正积分恰为 $\int|\partial b_0|\,dm_*<\infty$。由 (6)，方差积分也绝对收敛。

(4) 中 $\partial(wP),\partial^2(wP)$ 的共同上盖为 $C L(X)$。$Y$ 及所需导数用右半面回归稿 (1)，其中 $\cot\theta\,Y_\theta$ 在零角用 $Y=\sin^2\theta\,r^2 D$。故两个全径向导数的原函数和导数均可积，平均为零。角向边界可由同一支配取极限。$c_X(0,\theta)-c_0(X)$ 也有 $C L(X)$ 上盖，右半面回归稿 (2) 及 $d(1)-c_0(X)$ 上盖给 $E_c\le C L(X)$，其中 $d(1)=3+\partial\log n_X(1)$。这证明 (2) 各项有限，并完成全部换序。

## 为什么严格为正

若 (2) 左边为零，则由非负性及 $w>0$，几乎每个 $X$ 的 $V_{c_X}=0$ 在 $s=0$、几乎每个 $0<\theta<T$ 成立。由不变性和 (7) 可先取全部有理 $s$ 的共同满测集，再用连续性，得到这些 $X$ 在整个开条带上有
$$
            \mathcal U_\Theta(z)=(1/2+c_X(s,\theta))\mathbf x .
$$
这是固定负质量图中的等式。左边是 $z$ 的全纯波，右边系数实，且 $\mathbf x\ne0$，故每条这样的切线上该系数恒定。由解析延拓，实正参数上亦然。按磁点导数稿 (1) 的首行，有 $e_X(1)=0$，违反原格回归平方稿 (1) 的严格正号。这个证明没有将实轴上 $E_c=0$ 直接换成 $E_d=0$，也不要求方差项单独严格为正。

因此只要对某一高度 $0<T\le\pi/2$ 可从其它输入推出 (2) 的左边非正，即得到完整 C。当前尚未取得这个反向符号。取 $T>\pi/2$ 时 $E_c$ 一般是有号量，本稿不把正号延至该处。

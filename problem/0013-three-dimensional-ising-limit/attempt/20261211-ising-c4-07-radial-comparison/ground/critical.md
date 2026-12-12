# 临界水平权上的收缩和反向磁波

本端 ising-c4-07，Lacia。采用[时间解析 (3)](nonzero.md)、[全实轴配对 (1)–(3)](continuation.md)、[带边向量 (5)](horizon.md)、[无穷远源闭带边 (1)](../exterior/endpoint.md)、10 [高频源 (1)–(3)](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)及各自候选前提。本页把正反两个方向的真实演化置于同一收缩上。$B=A+Q$、$G_t=e^{-tB}$，$p=|\mathbf P|$，$P=P_1$，$\Pi_{\rm rad}$ 为转动不变空间投影。

## 一个收缩和一条反向轨道

在整个真面二次空间有强连续收缩半群
$$
            T_r=e^p G_r e^{-p}\qquad(r\ge0).
$$
这是[固定指数 (3)](nonzero.md)在实正时间送 $\gamma\uparrow1$，半群律由谱乘子抵消，零端由有界水平谱带弱收敛和收缩即得强收敛。它与转动对易。令
$$
 \begin{gathered}
      \theta_s=\tanh s,\quad h_s=\sqrt{1+\operatorname{sech}^2s}-1,\quad
      R_s=e^{-p+\theta_s P} m_s,\qquad J_s=e^{-p+\theta_s P}u_{h_s}.
 \end{gathered}
$$
$m_s$ 是[全实轴稿开头](continuation.md)的唯一向量。则
$$
 \boxed{\begin{aligned}
     T_r^* R_s&=R_{s-r} &&(0\le r\le s),\\
     R_0&=e^{-p}M,\qquad
     \|R_s-J_s\|\le C h_s g(h_s),\\
     \|T_r^*J_s-J_{s-r}\|&\le C h_{s-r}g(h_{s-r}).
 \end{aligned}}                                                     \tag{1}
$$
确实对任意二次 $F$，$\langle R_s,F\rangle=\mathscr L_s(e^{-p}F)$，于是由[延拓 (3)](continuation.md)得首式。第二行用 $e^{-p+\theta_sP}$ 收缩，第三行由三角不等式和滑动上幂。特别有
$$
                  T_s^* J_s\longrightarrow e^{-p}M
                                     \quad\text{于二次空间}.
$$
任意另一条满足首式、到 $J_s$ 的距离趋零的轨道与 $R_s$ 处处相同，因可在任意晚的时间作比较再向前收缩。

若 $Y=\Lambda_\infty$ 为无穷远磁源、$r>0$，则 $e^p G_rY$ 是同一 $T$ 的正向轨道，由[无穷远源闭带边 (1)](../exterior/endpoint.md)合法。它和 $R_s$ 的配对只读 $r-s$。对 $r>s$ 为 $\langle M,G_{r-s}Y\rangle$，对其余时差为[有限时间带边 (2)](../exterior/injection.md)的解析延拓。具体对固定 $r-s$ 将 $r,s$ 同增，因 $e^p G_r Y$ 在大时间一致有界，按 (1) 可将 $R_s$ 换成 $J_s$，由该稿取极限即可。

## 径向分量的精确主项

采用 10 [磁质量规范](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)，
$$
     K(u)=\frac{2\pi}{u}\int_0^\infty e^{-u m}\,d\rho(m),
       \qquad H(c)=\rho([0,c]).
$$
在物理磁波空间，点磁对应常函数一，能量 $a=(p^2+m^2)^{1/2}$，极坐标测度为 $p\,dp\,d\varphi\,d\rho(m)/a$。按 $u>0$ 的磁点范数可直接核对这个常数。记 $c=a+p$。存在一致 $C$，使
$$
 \boxed{\qquad
      \left\|\Pi_{\rm rad} R_s
          -(2\pi p)^{-1/2} e^{-h_s c}\xi(0)\right\|\le C
                       \qquad (s\ge1).
       \qquad}                                                     \tag{2}
$$
这里奇异乘子在 $p=0$ 不取点值，以物理磁谱二次向量解释。平方范数为
$$
    \|(2\pi p)^{-1/2} e^{-h c}\xi(0)\|^2
        =\int_0^\infty e^{-2hc} H(c)\frac{dc}{c}
                   \asymp h g(h)^2 ,
                 \qquad 0<h\le1 .                                \tag{3}
$$
右边在 $h\downarrow0$ 一致发散，因 $\alpha>1/2$。换元是 $dp/a=dc/c$，固定 $m$ 时 $c$ 从 $m$ 至正无穷。比较 $H(c)\asymp c^{-1}K(1/c)$ 由质量 Laplace 公式与滑动幂即得。上盖直接限制到 $m\le c$，下盖先在 $m\le C_*c$ 上取，舍去部分由 $e^{-C_*/2}(2c)^{-1} K(1/(2c))$ 的固定倍上盖，再改单位。由滑动幂按二幂档求和得 (3)，同时验证低端的局部可积性。

为证 (2)，由 (1) 可用 $J_s$。其径向投影在物理磁谱上为
$$
          e^{-p}I_0(\theta_s p)e^{-h_s a},
            \qquad I_0(t)=\frac1{2\pi}\int_{-\pi}^{\pi} e^{t\cos u}\,du .
$$
$p\le1$ 的误差二次范数一致有界，直接用 (3) 的低端计算，还需对 $m>1$ 积 $m^{-1}d\rho(m)$，这由 $2\beta-1<1$。对 $p\ge1$，用
$I_0(t)=e^t(2\pi t)^{-1/2}(1+O(t^{-1}))$，可在积分中令 $y=2\sqrt t\sin(u/2)$ 对 Gaussian 作一次带余量展开。又 $1-\theta_s=h_s+O(h_s^2)$。故误差乘子绝对值至多
$$
        C p^{-1/2}\big[p^{-1}+h_s+h_s^2p\big] e^{-c_0 h_s(a+p)}
$$
其中 $c_0>0$ 固定。后两项用 (3) 即够。首项的平方积分在 $p\ge1$ 去掉指数后仍有界，因为
$\int (p^2+m^2)^{-1/2} d\rho(m)\lesssim H(p)/p$，按 $m\ge p$ 的二幂档由滑动上幂得到。证 (2)。

## 在一整个磁波空间上的放大极限

令 $f$ 为 $[0,\infty)$ 上的连续函数，满足 $|f(x)|\le C_f(1+x)^{-1}$，记
$$
       W_h(f)=\frac{(2\pi p)^{-1/2} f(hc)\xi(0)}{\sqrt h\,g_X(h)},
              \qquad D_r f(x)=f(e^{2r}x).
$$
由 $K_{X_{[h]}}(x)=K_X(hx)/K_X(h)$，相应的质量累积函数为
$H_{X_{[h]}}(x)=H_X(x/h)/(h K_X(h))$。因此
$$
  \boxed{\begin{aligned}
     \langle W_h(f),W_h(g)\rangle
        &=\int_0^\infty\overline{f(x)}g(x) H_{X_{[h]}}(x)\frac{dx}{x},\\
     \lim_{h\downarrow0}\sup_X
       \| T_r^* W_h(f)-W_h(D_r f)\|&=0\qquad(r\ge0\ \text{固定}).
  \end{aligned}}                                                     \tag{4}
$$
第一行还给出在相应带权二次空间中的等距延拓。第二行只对固定函数取极限，不对无限维单位球取上确界。

首式是 (3) 的极化换元。对 $f(x)=e^{-a x}$，$a>0$ 固定，取 $h_s=a h$。由 (1)、(2)、$h_{s-r}=e^{2r}h_s(1+O_r(h_s))$ 得第二行。替换指数参数的误差由首式及
$|e^{-a x}-e^{-b x}|\le |a-b|x e^{-\min(a,b)x}$ 控制，两次 $O(1)$ 范数项除以 $\sqrt h g_X(h)$ 一致趋零。一般 $f$ 先作大 $x$ 截断，误差在首式的范数中一致趋零，因为滑动上幂给 $H_{X_{[h]}}(x)\le C x^{2\beta-1}$ 于 $x\ge1$，在 $x\le1$ 上用 $C x^{2\alpha-1}$。对紧支窗，将 $e^x f(x)$ 作为 $e^{-x}\in[0,1]$ 的连续函数作多项式逼近，再乘回 $e^{-x}$。$D_r$ 在其中每个二次空间均是收缩，故两边误差都可去掉。

设 $X$ 及 $h$ 沿任意一列变化，$h\to0$ 且 $X_{[h]}\to Y$。令 $E_r=(I-T_r T_r^*)^{1/2}$。则
$$
 \boxed{\quad
 \lim \langle E_r W_h(f),E_r W_h(g)\rangle
    =\int_0^\infty\overline{f(x)}g(x)
           [H_Y(x)-H_Y(e^{-2r}x)]\,\frac{dx}{x}.
       \quad}                                                       \tag{5}
$$
确实两项用 (4)，第二项换元即可。质量累积函数在 $H_Y$ 的连续点收敛，由 Laplace 表示、滑动上盖和测度唯一性，故可作支配收敛。再对 $r\downarrow0$，(5) 右端除以 $2r$ 恰趋于 $\int\overline{f(m)}g(m)\,d\rho_Y(m)$。只须将差写作区间 $(e^{-2r}x,x]$ 的质量，对每个 $m>0$ 在 $[m,e^{2r}m)$ 取对数平均。零质量处无原子，因 $\alpha>1/2$。

本式从真实收缩的平方损失直接读取整份磁质量谱。它没有声称 $T_r$ 也将 (4) 的磁波空间渐近保持。仅凭 $T_r^*$ 的作用不能给出正向演化对该空间的正交补有多大，故尚无 10 [实磁源判据](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)所需的反向上盖。

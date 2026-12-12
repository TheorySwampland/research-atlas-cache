# 负纵向转移的低质量首项

Lacia，ising-max-02。三维单位最近邻精确临界零场无限自由态的每一条实际磁切线，$K_X(1)=1$。采用 [2442d899 的全自旋首项 (1)](../glancing/uniform.md)、t16w [端点 (1)–(3)][slope] 和[反演 (3)–(6)][wave] 及所列候选前件，后两页 Git blob 为 88134b83beec、7aa29f2e9c8f。此处剖面保留外磁质量，不取伸缩平均。

## 一条核同时给两种极限

写 $H=M^2,\ Q=\Lambda^2,\ \Phi=J_X1,\ U_a=e^{-aH}\Phi,\ E_u=\mathbf1_{M\le u}$，$c(v)=\langle Z,v\rangle$ 为低质量首项。磁质量空间中用 $m$ 记乘法变量，$h(u)=\sqrt{K_X(1/u)/u}$，$\|E_u\Phi\|\asymp h(u)$。设
$$
 \begin{aligned}
      A(a)&=c(Q U_a)/(4a),& D(a)&=(a A(a))'',\\
      L(l,p)&=-\sqrt\pi\int_0^\infty a^{-1/2} e^{-l/a-ap}D(a)\,da,
           &&l>0,\quad p\ge0 .
 \end{aligned}                                                       \tag{1}
$$
$|D(a)|\le C/a$，故 $L$ 在所列域连续，对 $l$ 实解析。写
$$
       s=(1-w)/w,\qquad l=wx^2/4,\qquad
       F_{\rm mag}(w,x;m)=\sqrt w\, W_{s,l}(m)
$$
为反演稿 (4)–(5) 的磁振幅，$b'=wb$ 是输出光向动量，$x$ 为输出质心相对于插入点的位置差。$l$ 留在正紧段，$\eta$ 是全自旋首项的余幂。对 $s\ge s_0>0,\ 0<u\le1$，
$$
 \boxed{\quad
      \|\mathbf1_{m\le u}\big(W_{s,l}-L(l,sm^2)\big)\|_{L^2(\rho_X)}
                   \le C_{s_0} u^\eta h(u) .
       \quad}                                                       \tag{2}
$$
特别 $s$ 也在正紧段时可直接用 $L(l,0)$。另一端令 $s\ge1$ 趋大，任意固定 $k\ge0$ 有
$$
 \boxed{\quad
     \|(1+\sqrt s m)^k\big(W_{s,l}-L(l,sm^2)\big)\|_{L^2(\rho_X)}
                   \le C_k s^{-\eta/2}h(s^{-1/2}) .
       \quad}                                                       \tag{3}
$$
可在 (2)–(3) 中施任意固定次数 $l\partial_l,s\partial_s$，各常数对实际切线一致。(3) 允许 $x$ 随 $w$ 以 $w^{-1/2}$ 增大。公式用的是同一条切线的 $A$，未要求小质量谱幂律或密度。

任意一枚固定的 $p\ge0$ 上，$L(l,p)$ 在一个非空开段为零，等价于 $A$ 在全部时间为常数。由 $l$ 解析性、在 $1/a$ 上的 Laplace 唯一性和 $A$ 两端有界即得。由 [指定波 (2)](../glancing/eigen.md) 看，这只检验了 $c(QH^2 U_a)=0$，尚未覆盖其它波。两分量[反测](../glancing/two.md)的伸缩齐次使 $A$ 恒定，仍有低振子波。

## 证明

按反演稿，$h_a=J_X^* Q U_a$，记
$$
    B_a(m)=-8m^2e^{-a m^2}-(\partial_a+m^2)^2 h_a(m),\qquad
    W_{s,l}=\frac{\sqrt\pi}{4}\int_0^\infty
                        a^{-1/2} e^{-l/a-as m^2} B_a\,da .
$$
从端点稿 (3) 证明中的单槽短带估计，$0<u\sqrt a\le1$ 时
$$
   \|\mathbf1_{m\le u}\partial_a^j(h_a-4a A(a))\|_2
              \le C_j a^{1-j} h(u)(u\sqrt a)^\eta .
$$
实际是 $Q U_a$ 的各个长度片上用全自旋首项，再压回磁槽。求导在长度片的余弦原像上进行，增加的只是固定次多项式与 $a^{-j}$。因此
$$
   \|\mathbf1_{m\le u}(B_a+4D(a))\|_2
              \le C a^{-1} h(u)(u\sqrt a)^\eta .                  \tag{4}
$$
含显式 $m^2$ 或 $m^4$ 的项至少有 $(u\sqrt a)^2$。当 $u\sqrt a\ge1$，在 (4) 的左端插入 $e^{-a s_0m^2/2}$ 后同一上盖仍成立。确实 $B_a$ 项有上盖 $C_{s_0} a^{-1}h(1/\sqrt a)$，$D$ 项用 $h(u)$ 即可。乘回 $a^{-1/2}e^{-l/a}$ 后对 $a$ 积分得到 (2)，因 $\eta<1$。$|L(l,p)-L(l,0)|\le C_l\sqrt p$ 由 $\min(1,ap)$ 给出。

还可在 (4) 取消 $u\sqrt a\le1$ 的限制而不插指数，只须右边再乘 $(1+u\sqrt a)^4$。用 $\|\partial_a^j h_a\|_2\le C_j a^{1-j}h(1/\sqrt a)$ 即可。按 $m\le1/\sqrt{as}$ 和 $m\asymp2^j/\sqrt{as}$ 分带，乘 $e^{-as m^2}$ 和 (3) 的权。由滑动幂，各带求和得
$$
  \|(1+\sqrt s m)^k e^{-as m^2}(B_a+4D(a))\|_2
      \le C_k a^{-1}(1+a^{-k/2})s^{-\eta/2} h(1/\sqrt{as}) .
$$
$h(1/\sqrt{as})\le C(1+a^{-\delta_+/2})h(1/\sqrt s)$，故可积分。两种 Euler 导数只添 $l/a$ 和 $as m^2$ 的多项式，用一半指数支付。证毕。

## 在动量变量的常数接触

以 $\rho=\sqrt w x$ 作横坐标，偶延拓。对 $p\ge0$ 和任意实 $k,k'$，
$$
 \begin{aligned}
 &\int_{\mathbb R}(\cos(k\rho)-\cos(k'\rho)) L(\rho^2/4,p)\,d\rho\\
 &\hspace{12mm}=-2\pi\big(a_X(p+k^2)-a_X(p+k'^2)\big),
 \qquad a_X(z)=z^2\int_0^\infty a e^{-za}A(a)\,da .
 \end{aligned}                                                       \tag{5}
$$
当 $p>0$ 时为普通绝对收敛积分。$p=0$ 时仅对 $kk'\ne0$ 断言，按 $p\downarrow0$ 的 Abel 极限。确实余弦差在零点消掉两次，Gaussian 变换后对 $D$ 两次分部，$a=0$ 的边界在差中相消。$a_X$ 即端点稿 (5) 的零向迹系数减去接触常数 $1/2$。所以在 $w\downarrow0$ 的尺度上，横动量与外磁质量只通过两者平方和进入 (5)。

[slope]: ../../20261211-conformal-locality/light/slope.md
[wave]: ../../20261211-conformal-locality/light/wave.md

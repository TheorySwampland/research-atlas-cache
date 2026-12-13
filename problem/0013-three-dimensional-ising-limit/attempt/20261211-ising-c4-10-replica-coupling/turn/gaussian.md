# 真实平面上高斯质量窗的幂精度

ising-max-10，Lacia。采用[一族窗 (1)–(4)](leak.md)（fc066958）、[单侧制备 (1)–(6)](shore.md)（db362060）、[局域磁波 (1)–(5)](packet.md)（f4c658e2）及其候选输入。此处在正轴上保留逼近代价，补上前一份严格幂尾稿 (1) 后的速率问题。

## 结论

用严格幂尾稿的 $U,\psi,Q,N$，令 $\lambda$ 在任一固定正紧段 $I$ 内，$\sup I$ 充分小。置 $\tau=N^\lambda,\ D_0=\sqrt{N/\tau}$。写
$$
       z=\mu^2/(2\sqrt2 D_0^2),\qquad
       \widehat\Xi(\mu,p)=\widehat\psi(p+Ne_1)e^{-b z}.
$$
对固定 $b>0$，或 $b$ 在正紧段中，有共同 $c>0$ 使
$$
        \boxed{\quad
         \|(1-I_Q)\Xi\|
              \le C N^{-c}\,h_U(D_0)/\sqrt N .
          \quad}                                                    \tag{1}
$$
允许逐项选实际切线。$b=1/\sqrt2$ 恰给投影常数稿的窗。

## 单侧窗参数

固定光滑概率密度 $\eta$ 紧支在 $(1,2)$。存在 $c_0,\epsilon>0$，对全部
$$
       F_a(z)=\int\eta(q)e^{-a(z+q)^{1/3}}dq,\qquad
                          N^{-\epsilon}\le a\le N^\epsilon
$$
严格幂尾稿 (1) 有共同上盖 $C N^{-c_0}$ 乘该稿的范数单位。

核对一致性。该稿的 $\zeta,\theta,\sigma,\Theta$ 可先固定，增长能带及混合估计用上端 $\sup I$，分割幂 $\kappa$ 用下端 $\inf I$，选取时将所有涉及幂的严格不等式保留正余量。模板 $F_a$、实时间窗 $f_{\pm,a}$ 和裂口密度 $d_a$ 的每个固定阶带权半范数都只付 $C(1+a+a^{-1})^C$。确实裂口密度由 $\eta$ 卷积
$$
       \pi^{-1}\mathbf1_{t>0}e^{-a t^{1/3}/2}
                    \sin(\sqrt3 a t^{1/3}/2)
$$
给出，导数放到 $\eta$ 上，全阶绝对矩按 $a^3 t$ 换元即可。每个 $a$ 的全部有号矩为零，故 Fourier 变换截在正负半轴仍为 Schwartz，零点平坦。原证明中 $e^{-c/\sqrt{|s|}}$ 可改用 $C_k(1+a+a^{-1})^{C_k}|s|^k$，对固定有限次导数亦然。因切除半宽只需到 $O(\tau^{-\zeta})$ 或更小，先选固定充分大 $k$，得所需幂。极外端的切除和频带外同样只用预给的有限幂。

该论证的局域制备不需要 $\|z_N\|$ 对全部 $a$ 离零。按严格幂尾稿的参数段落，对每个范数低于 $N^{-c_2}$ 的子波用零，在其余子波的小量中吸收归一损失。极外端对整份波也可这样做，或者在模截断时用 $C(1+a+a^{-1})^{C}$ 作上盖。其余真面范数和分割平方和计费只出现有限次上述半范数和核绝对矩。于是先固定所有误差所需的有限阶，再取 $\epsilon$ 足够小，保留共同 $c_0$。这一步不对无限阶同时取上确界。

## 对数坐标上的反卷积

取固定 $m=18$，$x=(z+q)^{1/3}$，$y=\log x$。定义
$$
       G(y)=e^{my} e^{-b e^{3y}},\qquad
       H(y)=e^{my} e^{-e^y}.
$$
以负相位作 Fourier 变换。换元得
$$
   \widehat G(\xi)=\tfrac13 b^{-(m-i\xi)/3}
                       \Gamma((m-i\xi)/3),\qquad
   \widehat H(\xi)=\Gamma(m-i\xi).
$$
因 $m,m/3$ 为正整数，递推与
$|\Gamma(1+it)|^2=\pi t/\sinh(\pi t)$ 直接给出
$$
      \int_{|\xi|>K}|\widehat G(\xi)|d\xi\le C e^{-c_1 K},
       \qquad
      \int_{|\xi|\le K}|\widehat G(\xi)/\widehat H(\xi)|d\xi
                              \le C e^{C_1 K}\quad(K\ge1).
$$
取 $A_K(t)$ 为后一被积函数取绝对值前在 $[-K,K]$ 截断的逆 Fourier 变换。则 $\|A_K\|_\infty\le C e^{C_1 K}$，卷积 $A_K*H$ 一致逼近 $G$，误差 $C e^{-c_1K}$，由有限区间的 Fourier 反演与 Fubini。$x\ge1$ 时，$H(y-t)\le C e^{-m t}x^m$ 对正大 $t$ 不能直接给出关于 $y$ 的一致尾界。为避免这一点，按 $x^{m/2}$ 的较小权来计误差。具体地
$$
      x^{m/2}e^{-m t}e^{-e^{-t}x}
             \le C e^{-m t/2}e^{-e^{-t}/2}\quad(x\ge1).
$$
因此取固定充分大 $C_2$，在卷积中除去 $x^m$ 并截到 $|t|\le C_2K$，有
$$
  \left|e^{-b(z+q)}
       -\int_{|t|\le C_2 K} A_K(t)e^{-mt}
                          e^{-e^{-t}(z+q)^{1/3}}dt\right|
                  \le C e^{-c_1K}(1+z)^{-3}.                        \tag{2}
$$
必要时减小 $c_1$。乘 $\eta(q)$ 积分后除以 $\int\eta(q)e^{-bq}dq$，得 $e^{-bz}$ 的 $F_a$ 叠加，$e^{-C_2K}\le a\le e^{C_2K}$，总变差至多 $Ce^{C_3K}$。

按磁谱积分，$(1+z)^{-3}$ 对应的波范数至多 $C h_U(D_0)/\sqrt N$。具体在 $|p+Ne_1|\le N/2$ 用能量分母，按质量二幂求和，在补集用 $\widehat\psi$ 的快降和 $1/|p|$ 的二维局部可积性。取 $K=c_4\log N$，$c_4 C_2<\epsilon,\ c_4 C_3<c_0/2$，由投影收缩与参数段的一致估计得 (1)。按连续叠加使用算子三角不等式即可，无须为每个频率另取见证。

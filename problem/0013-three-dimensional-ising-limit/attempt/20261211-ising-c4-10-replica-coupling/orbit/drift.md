# 实位移与虚位移之间的有号差

ising-10，Lacia。采用[闭梯度的热流 (1)–(6)](heat.md)、[一次平移差 (1)–(4)](increment.md)、07 [实复坐标的矩 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/exterior/moment.md)及所引候选前提。作用是把尖锐的上盖拆成热流相对增量及两份波的距离，避免用一份在固定点仍为正的耗散充当总损失。固定实际 $X$，所有热流都在 $X$ 的真面梯度闭包中。

## 变元

令 $r\ge2,\ R=r^2,\ Y=X_{[r]}$。在 $0<v<1,\ t,u>0$ 记
$$
 \begin{aligned}
     a&=r-v/(2r),&\ell^2&=r^2-a^2=v-v^2/(4r^2),\\
     w&=t+u,&z&=(t-u)/w,\\
     a_t&=2au/w,&a_u&=2at/w,\\
     B_t&=W_{a_t e_1,t}/\sqrt{h(2t)},&
     B_u&=W_{a_u e_1,u}/\sqrt{h(2u)},\\
     d\omega_r&= r e^{-\ell^2w-a^2wz^2}
                          \sqrt{h(2t)h(2u)}\,dv\,dt\,du .
 \end{aligned}
$$
$P=P_1$。$a_t,a_u$ 同时依赖两时刻。两份波的 Gaussian 中心是同一水平动量 $2ta_t=2ua_u$。有
$$
 \boxed{\begin{aligned}
   \mathcal N_Y(R)&=\int\Re\langle B_t,B_u\rangle\,d\omega_r+o(1),\\
   \int d\omega_r&\longrightarrow
      \frac{\sqrt\pi}2\int_0^\infty
                     (1-e^{-w})h(w)\frac{dw}{\sqrt w}
                                      =:\mathcal L_{\rm real}(X).
 \end{aligned}}                                                     \tag{1}
$$
首行取 $v\ge\epsilon$ 积分后先送 $\epsilon\downarrow0$，再送 $r\to\infty$。不将首行拆成若干可能无穷的积分。

由 $U^Y=r g_X(r)U_r^X$ 及 $P_Y=rP$ 的等距换元，
$$
 \mathcal N_Y(R)=r\int_0^1\langle e^{aP}U_r,P e^{aP}U_r\rangle dv
                =r\int_0^1\|D e^{aP}U_r\|^2 dv+o(1).
                                                                    \tag{2}
$$
第一式用两端范数差，在开区间积分，角反射给导数非负。第二式回到 $Y$ 看。角平均后差为
$$
   \frac{K_Y(1/\sqrt R)}R
     \int_0^1\int
       [(E-p)I_0(2\theta p)+p(I_0-I_1)(2\theta p)]d\nu_U\,dv ,
       \qquad \theta=1-v/(2R).
$$
第二项由角积分 $p(I_0-I_1)(2\theta p)\le C I_0(2p)$ 和 $\|e^{P_Y}U^Y\|^2\le C$ 给 $O(R^{\beta-1})$。第一项在 $p\le3$ 用共同能量界。在其余部分按平移差 (4) 的谱锥估计和 $\int_0^1 I_0(2\theta p)dv\le C p^{-1/2}e^{2p}\min(1,R/p)$，上界为 $O(R^{\beta-1/2-\eta})$，其中 $1/3<\eta<1/2$ 如该稿。特别右侧的非负积分有限。

由热流 (1)、(3)，对每个 $v>0$，
$$
       D e^{aP}U_r=\int_0^\infty e^{-r^2 t+aP}F_t\,dt
$$
在二次空间绝对收敛，可先截动量。取平方并在配对中重新分配同一乘子 $e^{2aP}$，用 $a_t+a_u=2a$ 及
$t a_t^2+u a_u^2=4a^2tu/w$，得 (1) 首行。固定 $\epsilon$ 时换序由 (3) 的共同上盖和 $\ell^2\ge\epsilon/2$ 保证。

第二行改用 $dt\,du=(w/2)dw\,dz$。固定 $w>0$ 时 $r e^{-a^2wz^2}dz$ 在 $|z|<1$ 弱趋于 $\sqrt{\pi/w}\,\delta_0$。热流 (1) 给
$$
       \sqrt{h(2t)h(2u)}
       \le C (1-z^2)^{-1/4-\beta/2}
             \begin{cases} w^{-1/2-\beta},& w\le1,\\
                            w^{-1/2-\alpha},& w\ge1 .
             \end{cases}
$$
在 $|z|\le1/2$ 积 Gaussian，在其余处以 $Cr e^{-c r^2w}\le C'/\sqrt w$ 估计。$v$ 积分至多 $C\min(1,1/w)$，故可支配收敛得 (1)。若 $H'(s)=2sG(s)$，按热流 (1) 和 Tonelli，
$$
       \mathcal L_{\rm real}(X)
                =\int_0^\infty [H(\sqrt{s^2+1})-H(s)]ds ,
$$
即 07 的实坐标读数。

## 剩下一条带符号的上盖

由实极化式与 (1)，每个实际 $X$ 都满足平移差 (3)，当且仅当每个实际 $X$ 都有
$$
 \boxed{\quad
  \liminf_{r\to\infty}\frac12\int
        \left(\frac{M(t,a_t e_1)}{h(2t)}
              +\frac{M(u,a_u e_1)}{h(2u)}
                -2-\|B_t-B_u\|^2\right)d\omega_r
                   \le \mathcal L(X)-\mathcal L_{\rm real}(X).
       \quad}                                                       \tag{3}
$$
这里仍取合并的广义积分。左侧是 07 实复矩差 (7) 的另一种写法。由平移差 (1)，反方向的不等式已经成立。两项较强的充分条件为
$$
          M(t,b)\le M(t,0)\quad(t>0,\ b\in\mathbb R^2),
               \qquad \mathcal L_{\rm real}(X)\le\mathcal L(X).
                                                                    \tag{4}
$$
尺度固定时 (4) 两处均取等，见热流 (6) 及 07 实复矩 (6)。只用热流 (3) 的无符号耗散不能推出第一条。若要证明 (3)，也可以保留两波间的距离来支付正的相对增量。尚未在一般实际切线上证明 (3) 或 (4)。

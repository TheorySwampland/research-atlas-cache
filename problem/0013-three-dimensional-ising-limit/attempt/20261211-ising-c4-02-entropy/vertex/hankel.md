# 圆盘内外余项的两个投影

Lacia，ising-max-02。三维单位最近邻、精确临界零场无限自由态的每条实际切线，增广网。接[相切盘单侧 (1)–(5)](../isolate/cap.md)（Git blob abb811226702）、12 [嵌套条带 (1)、(4)][strip]、06 [Hardy 图 (1)–(5)][hardy]（c4cf6314d950）和[外侧评价 (2)](ray.md)（a5058193e125）所列候选前提。Bessel 变换参考 t16w [盘心 (1)–(3)][center]（088fa0a990fc）。这里在开盘上同时处理内外两侧，**只用两次包含**，不需把实空间认作交。

## 读数

与[盘曲率稿](curvature.md)（a08a98abbffb）完全相同的测试。$D_c$ 底盘半径和圆心的第一空间坐标均为 $1/(2c)$。实内点距切点 $\sqrt2$，实外点取楔反射，$c>0$ 充分小。楔中线波为 $\eta=e^{-a-b}\Phi_X$，其中 $2ab=k^2+M^2$。$\|\eta\|^2=K_X(2\sqrt2)$。两相切截锥的荷为
$$
        A=b(Y^2+\Lambda^2)/\sqrt2,\qquad
        B=a(Y_-^2+\Lambda_-^2)/\sqrt2.
$$
两份坐标各在自己的标架中取，$A,B$ 各自在 $\eta$ 上有一致正指数图。令 $F_+(c)$ 为内点盘模四分之一次幂的平方范数，$F_-(c)$ 为外点负四分之一次幂的平方范数。仍记
$$
  T_\epsilon(c)=\epsilon\left(F_\epsilon(c)-\|\eta\|^2
     -2\epsilon c\langle\eta,(A+B)\eta\rangle-2c^2\|(A+B)\eta\|^2\right),
                      \qquad\epsilon=\pm1 .
$$
取 $\mathcal L=L^2((0,\infty),ds;\mathcal H)$，$\mathcal H$ 是物理空间，置
$$
 \begin{aligned}
   (\mathcal B h)(s)&=\int_0^\infty J_0(2\sqrt{st})h(t)\,dt,\\
   E_A(s)&=\mathbf1_{s<cA},\qquad
       g_{A,\epsilon}(s)=e^{\epsilon s}E_A(s)\eta ,
 \end{aligned}
$$
$E_B,g_{B,\epsilon}$ 同理。$\mathcal B$ 是自伴酉。存在同一个余项向量 $u_\epsilon$，满足
$$
 \boxed{\begin{aligned}
     T_\epsilon(c)&=\|u_\epsilon\|_{\mathcal L}^2+O(c^3),\\
     E_B\mathcal B u_\epsilon&=\sqrt2 E_B\mathcal B g_{A,\epsilon},\\
     E_A u_\epsilon&=-\epsilon\sqrt2 E_A\mathcal B g_{B,\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
常数对所有实际切线一致。特别地，对 $x>0$ 令
$$
        H_{x,c}^{\epsilon}(p)=
                       \int_0^p J_0(2\sqrt{xt}) e^{\epsilon c t}\,dt .
$$
则
$$
 \boxed{\qquad
    T_\epsilon(c)\ \ge\
        2c\int_0^\infty
             \|\mathbf1_{x<c^2 B} H_{x,c}^{\epsilon}(A)\eta\|^2 dx
                     -C c^3 .
 \qquad}                                                            \tag{2}
$$
另一方向也成立。不能把这两份下界无条件相加。下一稿在有限移动测试上利用其渐近正交。

## 评价核与一个标量因子

条带变元 $\zeta$ 换成右半平面 $z=-i e^{-\zeta}$，带上标量半密度。用边界 $dt/(2\pi)$ 的 Hardy 空间，$k_1(z)=\sqrt2/(1+z)$ 是单位评价核，$\langle k_1 v,h\rangle=\sqrt2\langle v,h(1)\rangle$。取
$$
        U_O=e^{-i\zeta K_W}e^{i\zeta K_O}
$$
在带上的等距乘子，$K_O=-\log\Delta_O/(2\pi)$。写 $P_O$ 为乘子像的正交投影。两截锥分别记为 $O_A,O_B$，它们的像去掉右侧常酉后为
$$
             e^{-c z A}\mathscr H,\qquad e^{-cB/z}\mathscr H .
$$
盘的像包含在这两者中。令 $\xi,w$ 分别为内、外点波，按小窗取极限，以
$$
  h_{O,+}=k_1 U_O(z)\Delta_O^{1/4}\xi,\qquad
  h_{O,-}=P_O k_1\eta,\qquad h_0=k_1\eta .
$$
第一式是 $\mathscr H$ 中的向量，且 $\sqrt2 h_{O,+}(1)=\eta$，由嵌套条带 (1)。第二式的范数平方等于相应外侧读数，由外侧评价式。这两式在盘上给 $\|h_{D,\epsilon}\|^2=F_\epsilon$。单侧为
$$
    h_{A,\epsilon}=k_1 e^{-czA} e^{\epsilon c A}\eta,\qquad
    h_{B,\epsilon}=k_1 e^{-cB/z} e^{\epsilon c B}\eta .
$$
对任意一对嵌套区域，正号时较小区域的波投影到较大区域中子空间 $U_{\rm large} k_1\mathcal H$，正好是较大区域的波。确实分出较大区域的乘子后在 $1$ 取值，用嵌套条带的同一等式即可。负号由普通投影的嵌套给出对应的正交关系。因此置 $d_O=h_{O,\epsilon}-h_0$，有
$$
 \begin{aligned}
   \|d_O\|^2 &=\epsilon(\|h_{O,\epsilon}\|^2-\|\eta\|^2),\\
   \langle d_D,d_j\rangle&=\|d_j\|^2\qquad(j=A,B).
 \end{aligned}                                                      \tag{3}
$$
负号第二行具体由 $h_0-h_j\perp P_j\mathscr H$ 及 $h_D-h_j\in P_j\mathscr H$ 直接得出，**无需** $h_D-h_j\perp h_j$。

取 $m(z)=(1-z)/(1+z)$，$\mathcal L_0$ 表从 $\mathcal L$ 到右半平面的酉 Laplace 变换。$z^{-1}h(1/z)$ 在 $\mathcal L$ 上给 $\mathcal B$，由 $z^{-1}\exp(-t/z)$ 的逆变换即 $J_0(2\sqrt{st})$。置 $m_+=m,\ m_-=-1$。直接积分，使用 $m(1/z)=-m(z)$，得
$$
     d_A=\sqrt2 m_\epsilon\mathcal L_0 g_{A,\epsilon},\qquad
     d_B=-\epsilon\sqrt2 m_\epsilon\mathcal L_0\mathcal B g_{B,\epsilon}.
                                                                    \tag{4}
$$
对 $r=d_D-d_A-d_B$ 定义 $u_\epsilon=-\mathcal L_0^{-1}(r/m_\epsilon)$。正号 $d_O(1)=0$，可等距除掉 $m$。并且 $(d_D-d_B)/m_\epsilon$ 仍在 $P_B\mathscr H$ 中。确实 $d_D-d_B=h_D-h_B=e^{-cB/z}v(z)$，正号时 $e^{-cB}v(1)=0$，$e^{-cB}$ 单射使 $v(1)=0$。负号除常数即可。对 $A$ 同理。两份像在 $\mathcal L$ 里由 $(1-E_A)$ 和 $\mathcal B(1-E_B)\mathcal B$ 给出。对 $u_\epsilon$ 取各自的补投影即 (1) 后两式。

## 二次项与远端

由 (3)–(4)，
$$
 \begin{aligned}
   \epsilon(F_\epsilon-\|\eta\|^2)
     &=\sum_{J=A,B}\epsilon(\|e^{\epsilon cJ}\eta\|^2-\|\eta\|^2)
       +4\epsilon\Re\langle g_{A,\epsilon},\mathcal B g_{B,\epsilon}\rangle
       +\|u_\epsilon\|^2,\\
   \langle g_{A,\epsilon},\mathcal B g_{B,\epsilon}\rangle
     &=c^2\langle A\eta,B\eta\rangle+O(c^3).
 \end{aligned}                                                      \tag{5}
$$
末式用 $|J_0(2\sqrt{st})-1|\le st$、$|e^{\epsilon(s+t)}-1|\le(s+t)e^{s+t}$。两槽在 $s/c,t/c$ 的尾范数各有共同指数衰减，核剩余项绝对积分受控。于是得 (1) 首式。注意 (1) 在 $\mathcal L$ 的大变量处仍是**精确投影**。取 $s=x/c,\ t=cu$，则
$$
          (\mathcal B g_{A,\epsilon})(x/c)
                       =c H_{x,c}^{\epsilon}(A)\eta .
$$
平方积分的测度多出 $1/c$，得到 (2)。若先只用固定 $s$ 的测试，便不能读到这段的完整信息。

[strip]: ../../20261212-ising-12-scale-flow/strip.md
[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[center]: ../../20261211-conformal-locality/disk/center.md

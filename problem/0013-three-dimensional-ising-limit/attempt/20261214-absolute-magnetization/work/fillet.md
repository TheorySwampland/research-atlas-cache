# 把斜坡的两个折角同时换成内切弧

在[台阶的相对力矩 (44)–(45)、浅斜坡 (50)–(52)、有限窗 (54)–(59) 及水平分力 (66)](disk.md)的原格设置下，取同样的平均根熵增 $H^\circ$。长度已经按格步计。用 $\tau=a_{\rm len}/(2\pi)$ 表单位周长的熵系数。以下 $d$ 为下降的高度，$G(d)=\tau d-F(d)$ 为单级台阶的非负余量，$F(d)=2Q_\infty(d)+d v(d)$。带半径下标的 $F_r$ 仍是直扫量。

## 斜距、坡角、圆角半径相互独立

置
$$
  c=\cos\beta,\quad s=\sin\beta,\quad z=\tan(\beta/2),\quad
  e_\beta=(c,-s),\quad n_\theta=(\sin\theta,\cos\theta).
$$
取 $0<\beta<\pi/4$，原来两个角顶为 $0,P=D e_\beta$，故 $d=D s$。作半径 $r>0$ 的内切弧，置 $a=rz$，实际直长 $l=D-2a>0$。上图从左到右依次为

* 水平线 $(-a-v,0)$，$v>0$。
* 圆弧 $p_\theta=(-a,-r)+r n_\theta$，$0<\theta<\beta$。
* 直线 $u e_\beta$，$a<u<D-a$。
* 以上圆弧和水平线在 $p\mapsto P-p$ 下的像。

给定图下方，记左射线根为 $O(v)$，第一弧根为 $C(\theta)$。对称两根读数相反。记
$$
 \begin{split}
   A&=\int_0^\infty O(v)\,dv,\qquad M=\int_0^\infty v O(v)\,dv,\\
   I&=\tau(1-c)-s A-r\int_0^\beta\sin(\beta-\theta)C(\theta)\,d\theta,\\
   w_\beta(\theta)&=\cos\theta-1+z\sin\theta
          =\frac{2\sin(\theta/2)\sin((\beta-\theta)/2)}
                    {\cos(\beta/2)} .
 \end{split}                                                        \tag{1}
$$
由包含 $0\le O(v)\le q(v,d)$，两积分有限。$w_\beta$ 关于 $\beta/2$ 对称，非负且不超过 $z\sin(\beta-\theta)$ 与 $z\sin\theta$。

令 $E_0(D,\beta)$ 为[斜坡 (59)](disk.md)的 $E$。对圆整前后上图的下方作相对熵增 $\Delta S$，即同样作下、上两个截断后，**圆整后减圆整前**的熵差取平均。两图只差两处有界片，故极限存在。定义
$$
         E(D,\beta,r)=E_0(D,\beta)
                      +2\tau r(\beta-2z)-\Delta S .
$$
这里包含两端弧长与切线长之差。以下恒等式均可在三个参数的开域上按分布读取，
$$
 \boxed{\begin{aligned}
    E_D&=I\ge0,\\
    E_r&=2r\int_0^\beta w_\beta(\theta)
                           [C(\theta)-\tau/r]\,d\theta,\\
    E_\beta&=G(d)+2M-\frac{2r}{1+c}I .
 \end{aligned}}                                                       \tag{2}
$$
特别 $M$ 用整条外射线，不需要先取一个依赖尺度的积分上限。下文核对各式和两端系数。

## 三个运动

写
$$
 \widetilde S=\tau[D(1-c)+2r(\beta-2z)]-E .
$$
在尖角上它就是[斜坡 (52)](disk.md)的 $\widetilde e$，已加回公共单级台阶的高度原函数。在圆整图上，$\widetilde S$ 各偏导均为各片法速乘 $H^\circ$ 的积分。其理由是尖角上由 (52) 成立，形变差 $\Delta S$ 在两图公共的水平边上须取根差。固定参数紧段后，远端根差被共同最大高度的单级根控制，可在同一封口下用[相对力矩 (45)](disk.md)证明中的尾估计，或先在完整公共射线上保留差再作紧截断。具体在有限封口的共同边上，中央两图均夹于把单阶左右移到包住两处改动的两图。该证明给出先乘一次横距的绝对差尾也消失。两公共水平射线以外均在固定有界片，法速局部有界，根取两侧条件极限。折点的面积一阶导数没有原子。

改变 $D$ 保持第一段不动，只将末弧及右射线沿 $e_\beta$ 平移。其法速为 $-\sin(\beta-\theta),-s$，与左侧相反的根合并给 $\widetilde S_D=\tau(1-c)-I$。改变 $r$ 时首弧法速为 $1-\cos\theta-z\sin\theta=-w_\beta(\theta)$，末弧法速取负，三条直线法速都是零。因 $\int_0^\beta w_\beta=2z-\beta$，得到第二式。

改变 $\beta$，设 $V$ 是实际法速。写 $J$ 为逆时针直角旋转，$W(p)=Jp\cdot n_p$。由上图的中心反演、$P_\beta=-JP$ 和相对力矩，
$$
 \begin{aligned}
  V(P-p)+W(P-p)&=-V(p)-W(p),\\
  \widetilde S_\beta-F(d)
       &=\int(V+W)H^\circ\,d\ell .
 \end{aligned}
$$
中间直线 $V+W=0$。左射线 $V+W=-(a+v)$。第一弧上
$$
 V+W=(r-\partial_\beta a)\sin\theta-a\cos\theta
                 =-\frac{r}{1+c}\sin(\beta-\theta).
$$
两边加倍，利用 $\partial_\beta z=1/(1+c)$ 得
$$
 \begin{split}
 E_\beta
  &=\tau(d-2rz^2)-F(d)+2M+2aA+
                \frac{2r^2}{1+c}\int_0^\beta\sin(\beta-\theta)C(\theta)d\theta\\
  &=G(d)+2M-\frac{2r}{1+c}I .
 \end{split}
$$
这一步只比较有界高度的图，没有假定无穷斜射线的绝对力矩存在。

## 两个折角之间的费用

留左水平线和首弧，将斜直线向右无穷延长，得到孤立的凸角。用 $C_0,O_0$ 表该角上的两种根。则
$$
 \begin{aligned}
  s\int_0^\infty O_0(v)dv
       + r\int_0^\beta\sin(\beta-\theta)C_0(\theta)d\theta&=\tau(1-c),\\
  I=s\int_0^\infty(O_0-O)dv+
        r\int_0^\beta\sin(\beta-\theta)(C_0-C)d\theta&\ge0 .
 \end{aligned}                                                      \tag{3}
$$
每个差均非负。第一式是孤立凸角在 $-e_\beta$ 方向的合力。可在[有限窗 (55)](disk.md)上先证。把角封成多边形，外部折角移到作用距离以外，封边不随圆整改变。平移合力不变，尖角的值为 $s\tau_M\tan(\beta/2)$，最后一条斜射线在此方向的法速为零。令窗半径趋无穷。第一弧直接传递。左射线的有限窗读数非负且不超过将尖角放在 $(-a,0)$ 时的凸楔值，因为圆整图含于水平下半面，并包含这个更小的尖角。由[单楔 (BB)](arc.md)及 $\tau_M\to\tau$，凸楔读数的积分收敛到极限积分，故尾一致消失。这也证明 (2) 中保留的符号。

定义
$$
        \mathcal D_0=2r^2\int_0^\beta w_\beta(\theta)
                                  [h(r)-C_0(\theta)]d\theta\ge0 .
$$
其中 $h(r)$ 是给定相切盘的根，因整盘含于圆整凸角而有非负性。令 $B(t)$ 为盘熵减 $2\pi\tau r$，$r=e^t$。则 $2r^2[h(r)-\tau/r]=B'(t)/\pi$。由 (1)–(3) 得到
$$
 \boxed{\quad
      (D\partial_D+r\partial_r) E
          \ \ge\ l I-\mathcal D_0+(2z-\beta) B'(t)/\pi .
        \quad}                                                       \tag{4}
$$
确实把 $C$ 换成 $C_0$ 的损失至多 $2rz I$。故两角横向相互作用只把 $D$ 换成了真实直长 $l$。这里的系数不要求 $l$ 远大于 $r\beta$。


## 闭合直长为零的情形

现在允许两半径 $R,r$ 独立。用 $b(s)=S(D_s)-2\pi\tau s$，$B_s'=s b'(s)$。与[两端系数 (78)–(79)](disk.md)同样从中间斜段量角 $\phi$，右、左各端用各自的正向读数。令 $\mathscr S=R+r$，真实直长为 $l=D-\mathscr S z$。$E$ 的周长修正换成 $\tau\mathscr S(\beta-2z)$，熵差用相应的两圆角。用 $I_*$ 表 (3) 从任何一边读的压力，$C_{0,s},C_s$ 与 $A_{0,s},A_s$ 是两端的孤立量与实际量，$s\in\{R,r\}$。记
$$
 \begin{aligned}
  U&=G(D\sin\beta)+\sum_{s=R,r}\int_0^\infty v O_s(v)\,dv,\\
  W_s&=s z\sin\beta\,(A_{0,s}-A_s)
         +s^2\int_0^\beta(1-\cos\phi)(C_{0,s}-C_s)d\phi\ \ge0.
 \end{aligned}
$$
固定 $\lambda\ge0$，取 $D=\mathscr S(z+\lambda\beta)$，即 $l=\lambda\mathscr S\beta$。令 $\widehat E_\lambda(R,r,\beta)$ 是限制到这张图的 $E$。有
$$
 \boxed{\begin{aligned}
    \partial_\beta\widehat E_\lambda &=U+\lambda\mathscr S I_*,\\
    s\partial_s\widehat E_\lambda
       &=\tfrac12[(2z-\beta)B_s'/\pi-\mathcal D_{0,s}]
                              +W_s+\lambda s\beta I_* .
 \end{aligned}}                                                       \tag{5}
$$
第一式由 (79) 和 $E_D=I_*$，因 $z'=1/(1+c)$。第二式只动一个端点的圆角，(2) 的第二行只留一半，另加 $s(z+\lambda\beta)I_*$。用 $w_\beta=z\sin\phi-(1-\cos\phi)$ 即得。各端与孤立图比较的符号由将另一端沿斜直线继续到无穷可见。右端对称时只用反射后取补。$W_s$ 的后一项在 $\phi\ge\beta/2$ 上至少控制 $c_1 s^2\beta$ 乘 $\sin\phi(C_{0,s}-C_s)$ 的积分，不要求 $\lambda>0$。

取 $\lambda=0$ 时还有精确等式
$$
     U=\mathscr S I_*,
        \qquad
     \partial_\beta\widehat E_0=\mathscr S I_* .                    \tag{6}
$$
确实在[平行图 (71)、(78)](disk.md)的转心取接点，力臂为 $s\sin\phi$，无平台项。把各端单楔水平力减实际力，得到
$$
  \begin{aligned}
     \tau\mathscr S(1-\cos\beta)-\mathscr S I_*
       &=\sum_{s=R,r}
                [s^2\int_0^\beta\sin\phi\, C_s\,d\phi+s\sin\beta A_s]\\
       &=\tau d-U,\qquad d=\mathscr S(1-\cos\beta).
  \end{aligned}
$$
直长为零的公式也可在原图沿给定方向直接作边界换元；没有一段长度正的一阶面积在接点出现。有限窗时这些力都只涉及有界片。对 $\lambda$ 送零可用根的局部收敛，须注意无穷条件下若使用 $H^\circ$，在公共外射线上取固定中心的有限改动时没有问题，若外射线也平移则先用有限形变的积分版本。下面说明一种完整处理。

对[有限窗 (55)](disk.md)逐窗用 (5)–(6)，每个无穷射线的有根压力支在角点的有限邻域中，力矩等式中 $G_M=0$。固定物理参数紧段，$I_{*,M}$ 可以只用 (3) 的有限弧及无权射线积分表示。实际射线 $O_{s,M}$ 满足 $0\le O_{s,M}\le O_{0,s,M}\le h_{M,\beta}$，其中末项为初切点的尖楔，故无权尾由[单楔 (BB)](arc.md)和 $\tau_M\to\tau$ 一致消去。弧上取单站上盖即可，容许按参数积分。$U_M$ 的极限用整图力矩按 (71) 表为 $d\tau_M$ 减去所有有限弧、平台及无权射线项；由相对力矩 (45) 得到的恰是上面的 $U$。这一步把逃到无穷远的有权尾保留在 $G(d)$ 中。$E$ 自身可从尖角的 $E_0$ 加有界片熵差传递，尖角用 (52) 及 $q_M$ 的无权尾界。有限盘熵、$B'$ 按[有限窗 (B)](arc.md)及单根极限传递。故 (5)–(6) 可直接按分布通过，包括固定的 $\lambda=0$。

## 角表下的两半径势

采用[连续角表 (BW)–(BY)](arc.md)所列的全部前件。用 $\epsilon$ 表该稿的小角上限、$\rho_\epsilon(\beta)$ 为相应的概率密度，$V_\epsilon=-\beta\rho_\epsilon'$。置
$$
   \Psi_{\epsilon,\lambda}(R,r)
          =\frac{b(R)+b(r)}2+
                    \pi\int\rho_\epsilon(\beta)
                                     \partial_\beta\widehat E_\lambda\,d\beta .
$$
写 $R=a e^t,r=b_0e^t$，$a,b_0$ 在正紧段，$k=k_\alpha$。$S^m$ 如[帽内角 (1)](inner.md)，$\bar F(t)=F_{\exp t}(\exp t)$。取 $m=m_\epsilon^*$，将常数加大以留出[角表 (BW)](arc.md)所列的小角余量。则
$$
 \boxed{\begin{aligned}
  \partial_t\,k*\Psi_{\epsilon,\lambda}\ \ge\ &
    \frac\pi2\sum_{\xi=a,b_0} k*(S^m-x)(t+\log\xi)\\
    &+\pi k*\int V_\epsilon
               \left[\frac{W_R+W_r}{\beta}+\lambda\mathscr S I_*\right]d\beta\\
    &+c_2 p\sum_{\xi=a,b_0} k*S^{h_\epsilon}(t+\log\xi)
            -C\epsilon^{1/32}(1+k*\bar F(t)).
 \end{aligned}}                                                       \tag{7}
$$
这是 (5) 对 $\beta$ 分部后，逐端用 (BW)。$h_\epsilon(\theta)=\min((\theta/\epsilon)^p,\epsilon/\theta)$。每一端只用自身的 $B'_s$ 抵消自身的 $y$。对于一端作对数导数，若另一端在求导时不动，沿共同等比放大轨道作卷积，则亦可只取这端的所有项，包括 $\lambda s I_*$。后一说法指 $(s\partial_s)\Psi$ 先在两个独立参数上取分布导数，再在正比例参数和时间上测试。无需在一条指定曲线上定义二维分布的迹。

说明无穷积分。对有限半径段，(5) 末行在小角时至多为 $C_{R,r,\lambda}\beta^3$，其中 $I_*\le \tau(1-\cos\beta)$ 由单臂合力与两翼放大到尖角得到。具体放大先在有限窗用 (66) 的水平力等值与单侧单调性，两肩都是从水平开始、斜率至多 $\tan\beta$ 的单调翼，实际直长非负。再用无权力的传递。单端位移满足 $0\le W_s\le sz I_*$。因此小角分部无边项。$\Psi$ 的时间增长至多为对数半径的多项式。确实 $G(d)+2Q_\infty(d)=d[\tau-v(d)]$ 非降，由[缓长高度 (BD)](arc.md)证明中 $d_*\ge d$ 的同一表可取上盖 $C(1+\log(2+d))^2$，故 $U$ 也有该上盖。在实际图的外端固定，若增大中段直长，$I_*$ 非增。用一端的表示看，另一翼水平平移而后退，按 (66) 的单调性即可；有限窗内斜射线可直接截到作用距离以外。由 (6)，$\mathscr S I_*(l)\le U(0)$。故 $\lambda$ 在有界段时仍有相同的增长上盖。先在有限时间段证明，再分割使用 (BW) 的绝对误差估计和正项，按指数尾送到 (7)。

目前 (7) 的误差只乘有限臂 $\bar F$。若沿所用列 $\epsilon^{1/32} k*\bar F\to0$，则[帽内角 (7)](inner.md)给出非负下极限，在磁律远离固定集时严格。导数取等给出[该稿 (8)](inner.md)的截角传递，且 (7) 所列正余量消失。以上结论尚未把 $\bar F$ 的先验控制或闭环的完整恢复作为已证事实。

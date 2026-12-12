# 两个磁点对完整向量式的标定

本端 ising-c4-07，Lacia。固定一条实际切线 $X$。本页取 t16w 的[两横窗 (1)–(3)](../../20261211-conformal-locality/shellflux/pair.md)、[端点剖面 (1)–(2)](../../20261211-conformal-locality/shellflux/profile.md)、[换轴不变性](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)、[内段配对 (1)–(2)](../../20261211-conformal-locality/shellflux/bridge.md)、[线段公式 (1)](../../20261211-conformal-locality/light/single.md)、[单切线质量波](../orbit/fiber.md)及 02 的[单切线向量式 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)等作为候选输入。内积右槽线性。下面保留线段两端。端点外常数由平移 Ward 给出，最后另证完整向量式怎样确定同一形状。

## 结果

用 $y<z$ 表共同时间和共同纵坐标均为零的两个磁点的横坐标，$L=z-y$，$\theta(w)=w(1-w)$。在有界分离区间 $I<J$ 内，$\zeta_{y,z}$ 为共同纵动量截面，两变数先以实光滑紧支 $\eta$ 积分。按 t16w 的 $dk/(2\pi)$，$Y=i\partial_k$，从位置到动量用 $e^{-ikY}$。记
$$
 \begin{gathered}
    K(L)=K_X(L),\qquad P(L,w)=P_X(L,w),\qquad C(L)=-LK'(L)/2,\\
    Z=J_t1\quad(\Lambda>0),\quad
    N_k=\nu(k)Z,\qquad
    v_k=J_t\frac{k^2}{M^2+k^2}-J_w\frac{kM}{M^2+k^2},\\
    n(k)=\langle\zeta_{y,z}(k),N_k\rangle,\qquad
    v(k)=\langle\zeta_{y,z}(k),v_k\rangle .
 \end{gathered}
$$
$\nu(k)=1-\int e^{ikx}\mu(dx)$，$x$ 是未加回 $Y$ 的内部位置。以下等式在 $(y,z)$ 上按分布读，右边同时给通常函数代表。
$$
 \boxed{\begin{aligned}
    n(k)&=\frac{(kL)^2}{2}\int_0^1 e^{ik(y+wL)}P(L,w)\,dw ,\\
    v(k)&=\frac{(kL)^2}{2}\int_0^1 e^{ik(y+wL)}
                     \big(P(L,w)-C(L)\theta(w)\big)\,dw ,\\
    n(k)-v(k)&= C(L)
       \left(\int_0^1 e^{ik(y+wL)}dw-\frac{e^{iky}+e^{ikz}}2\right).
 \end{aligned}}                                                     \tag{1}
$$
特别是每枚固定切线中，完整向量交换的这条一维压缩**只读二点的普通平移导数**。两份单项仍能测到线段缺陷。$n$ 为零对全部 $k$ 等价于缺陷为零，见所引线段公式。

## 测试和次数

取 $2\beta-1<s<1/2$。按 $K_*^2=M^2+k^2$ 的负 $s$ 阶图范数，$\zeta_\eta$ 及 $Y\zeta_\eta$ 有共同 $C_s\|\eta\|_2$ 上盖。对 $k$ 作单位段的一维 Sobolev 估计，段内 $1+K_*^2$ 的不同取值一致可比，故
$$
  \sup_k\|(1+M^2+k^2)^{-s/2}\zeta_\eta(k)\|
                             \le C_s\|\eta\|_2 .                   \tag{2}
$$
$k$ 在紧段时有负阶强光滑版本，因 $Y$ 的任意次幂在同一负阶空间受控，见上述端点剖面稿。位置支撑在 $y\le Y\le z$。例如由 $Y=P_\chi y+(1-P_\chi)z$ 的核式取任一平滑窗，其中 $P_\chi=G_\chi$，在普通空间 $0\le P_\chi\le1$。其光滑函数在负阶图上由 Fourier 反演定义，故支撑限制同样成立，可对区间重复细分。

由[真剪切质量上盖](../orbit/fiber.md)，$v_k$ 的正 $s$ 阶范数至多 $C|k|^{1/2}(1+|k|)^s$。对 $N_k$ 有同样上盖，见[单切线调和能量](../../20261211-ising-c4-02-entropy/balance/energy.md)及 $Z$ 的长度尾，具体是 $\|N_k\|^2\le C|k|$ 和 $\|MN_k\|^2\le C|k|^3$。故 $n(k),v(k)$ 对 $I\times J$ 上的二次范数均为
$$
                     O(|k|^{1/2}(1+|k|)^s)=o(|k|)
                                  \quad (|k|\to\infty).             \tag{3}
$$
两者在零点连续取零。

取 $S_\epsilon=J_t H(\epsilon M)$，$H$ 为一枚偶光滑紧支长度窗的 Fourier 变换，$H(0)=1$。按[内段配对 (3)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)同一证明，将 $J_\ell$ 换为 $J_t$，有 $\nu(k)S_\epsilon\to N_k$ 于正 $s$ 阶，紧 $k$ 段一致，全部 $k$ 上有一致多项式上盖。详言之，$M^2 S_\epsilon$ 的长度支在 $\Lambda\le C\epsilon$，$\nu(k)$ 的上盖为 $C\min(1,k^2\Lambda^2)$，导数方差为 $O(k^2\min(1,k^2\Lambda^2))$。短段的向量误差为 $O(k^2\epsilon^{3/2})$，调和式给质量一阶范数平方上盖 $C(|k|^3+\epsilon k^4)$，插值即可。故对任一 $f\in C_c^\infty(\mathbb R)$，
$$
   \int\widehat f(k)n(k)\frac{dk}{2\pi}
        =\lim_{\epsilon\downarrow0}
           \langle\zeta_{y,z},(f(Y)-G_f)S_\epsilon\rangle .        \tag{4}
$$
可先在 $Y$ 乘一枚覆盖 $I,J$ 及中间全段的光滑截断。原式 Fourier 反演用 $e^{ikY}\nu(k)$。对 $G_f$ 的项也可直接移到 $\zeta$ 一侧，在支撑上它只读 $f(y),f(z)$ 的仿射插值。故左边支在 $[y,z]$，且所有在该段上为仿射的测试均给零，特别 $n'(0)=0$。这里及下文对复测试以实式线性延拓。

## 内段与第一行

$f$ 的支撑与两端区间有正距时，按 t16w 的内段配对，(4) 等于
$$
      \frac12\int_0^1 L\Lambda_{X,a}(L,Lw) f(y+wL)\,dw
                    =-\frac12\int_0^1 P(L,w)
                                \partial_w^2 f(y+wL)\,dw .         \tag{5}
$$
式中 $a$ 为磁接触参数，在内段无影响。把末式对任意测试使用，给第一行的候选延拓。它也消灭仿射，且 Fourier 变换为 $o(|k|)$。确实由[单切线公式中热波上盖](../../20261211-conformal-locality/light/single.md#可逆性)，取 $\gamma=(1-\delta_+)/2>0$，有
$$
            |\partial_w^j P(L,w)|\le C_j\theta(w)^{\gamma-j}
                         \qquad (j=0,1,2)
$$
在 $L$ 紧正段上一致。实轴附近取半径 $c\theta(w)$ 的复盘，热波参数仍在固定开右扇区，直接用该稿的热积分及 Cauchy 估计。将积分两端的 $1/|k|$ 邻域直接估计，中间段两次分部，乘 $k^2$ 后为 $O(|k|^{1-\gamma})$。

两份延拓之差只能支于 $Y=y,z$。在端点附近作分离截断后仍有 (3) 的严格次一次增长，因为乘光滑截断对应迅降卷积。故不含 $\delta'$ 或更高项。严谨地，在一个端点附近取横向 Fourier 变换，再乘 $e^{-iky}$ 或 $e^{-ikz}$，成为系数是 $(y,z)$ 分布的多项式，每个固定 $k$ 的二次范数有限。用有限个插值点可知系数也有二次范数。严格次一次的界使多项式为常数。余下两系数由零阶和一次矩均为零而消失。得 (1) 首行。

## 用整张垂面读第二行

对欧氏应力 $T_{YY}$ 沿与 $Y$ 垂直的两维平面作积分。固定两端后，测试 $f(Y)$ 支撑与两端有正距，则由[平移接触 (3)](../../20261211-conformal-locality/stress/contact.md)，
$$
 \int f(Y)\left(\int_{\mathbb R^2}
     \langle T_{YY}(x,Y)\phi(0,y)\phi(0,z)\rangle\,d^2x\right)dY
                             =K'(L)\int_y^z f(Y)dY .               \tag{6}
$$
取 $v(Y)=\int_{-\infty}^Y f$ 为速度的 $Y$ 分量，截断到大球。在两点邻域各为常数，只留下两个平移的导数。远处应力与固定两个分离磁点的配对至多 $C(1+|x|+|Y|)^{-3}$，由[分离壳及换单位 (3)–(4)](../../20261211-conformal-locality/stress/separated.md)和[点值](../../20261211-conformal-locality/local/point.md)即得。因此截断项 $O(1/R)$，分离处可逐点积分。

在静止适配标架，空间 $YY$ 分量 Wick 因子为一，单插入正是
$$
       T_{YY}=(k^2-M^2)c+M^2\ell-2kM w_0,\qquad
       T_{YY}/K_*^2=c-2t+2v_k,\qquad c=t+\ell/2 ,
$$
$w_0$ 是剪切奇标号。见 [08 远盖 (4) 前](../../20261211-ising-c4-08-even-spectrum/ward/cap.md)。在 (6) 只取 $|x|\ge h$ 时，由径向旋转及 $dp/(4\pi E)$，任一 $K_*>0$ 的径向系数为
$$
  2\pi\int_h^\infty \rho\,d\rho
      \int_{\mathbb R}\frac{e^{-\rho\sqrt{p^2+K_*^2}}}
                              {4\pi\sqrt{p^2+K_*^2}}\,dp
               =\frac{m(hK_*)}{K_*^2},\qquad
          m(u)=\int_0^\infty e^{-\sqrt{t^2+u^2}}dt .
$$
例如先对下限求导，再按 $p=\rho^{-1}t$ 变元即可核对。径向积分在有限正环内按谱使用，去掉大半径截断时由 $m(R K_*)\to0$、$T_{YY}/K_*^2$ 的各质量系数有界及正 $s$ 阶支配收敛得证。

在 $h\downarrow0$，将 $m(hK_*)$ 换成 $m(hM)$ 的正 $s$ 阶范数代价为 $O_f(h^{1/2-s})$，用 $|K_*-M|\le|k|$ 及 $m'$ 的指数界，即[内段配对 (5) 下方](../../20261211-conformal-locality/shellflux/bridge.md)的估计。$v_k$ 项可直接去掉 $m$。$c$ 和 $t$ 项中因 $G_f$ 在该双磁波上为零，可以把 $f(Y)$ 换为 $f(Y)-G_f$，再按上述配对稿 (6) 的余弦二幂分解去掉 $m$。$c$ 的正长度常波为零，$t$ 项得到 (4)。于是
$$
          \int\widehat f(k)(n(k)-v(k))\,\frac{dk}{2\pi}
                        =-\frac{K'(L)}2\int_y^z f(Y)\,dY .         \tag{7}
$$
剩下端点仍用 (3)。$v'(0)=0$ 可由换轴不变性得到。确实 $k\ne0$ 时 $P_k=(1+\mathscr R(k))/2$ 满足 $P_k v'_k=0$，正行只须将 $p/(p+iM)$ 对 $p$ 求导后取 $p=k$，再加反射相位乘负行。于是 $v'(k)=\langle\zeta'_{y,z}(k),v_k\rangle$，按 (2) 对 $Y\zeta$ 的同一上盖在零端为 $O(\sqrt{|k|})$。由连续性得所述零导数。因此 (7) 要扣掉恰好两端的平均，得到 (1) 末行。两次分部积分即得中间行。
## 仅由全向量交换确定形状

另给 (1) 末行中函数形状的代数核对。令 $F(k)=n(k)-v(k)$，记
$$
   \mathcal L_q h(r)
        = e^{iqy}h(r)
               +\frac{e^{iqz}-e^{iqy}}{L}\left(\frac{h'(r)}i-yh(r)\right).
$$
这里 $q,r$ 实，$k=q+r$。则
$$
       \boxed{\quad
         (r^2-q^2) F(k)=
                r^2 \mathcal L_q F(r)-q^2\mathcal L_r F(q).
        \quad}                                                      \tag{8}
$$
导数对自变量取。此处只须 (4) 及 $\mathscr R(k)$ 不变性，无须 (6)。

事实上，在[全向量式 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)两侧乘 $q^2r^2$ 取 $\zeta(k)$ 读数。合法性由 (2)、$N_k$ 的正阶估计及 $G$ 的质量图有界性，$\mathscr R$ 保持该图。以 $S_\epsilon-v_p$ 代替 $Z_p$，$\nu(q)(S_\epsilon-v_r)$ 在指定正阶图趋于原值。令 $F_\epsilon(p)=\langle\zeta(p),S_\epsilon-v_p\rangle$。由端点剖面及 $P_r v'_r=0$，
$$
       \langle\zeta(k),\mu(e^{iqx})(S_\epsilon-v_r)\rangle
                                  =\mathcal L_q F_\epsilon(r).
$$
确实将内部乘子的伴随移到 $\zeta$ 侧，便是 $e^{iqY}G_{\exp(-iq\,\cdot)}$。前一项把频率移到 $r$，后一项只读仿射插值。接触项按如下投影恒等式消掉，
$$
 P_k\big(q^2r^2\mathcal E(q,r)+r^2 v_r-q^2 v_q\big)
                                      =(r^2-q^2)P_k v_k .
$$
以 $a=iM$ 代入，左边正行化为 $k^3(r-q)/(k+a)^2$，负行换 $a\mapsto-a$，与右边一致。故 (8) 在 $F_\epsilon$ 上的误差趋零。

给 $F_\epsilon$ 扣掉
$$
   e^{iky} F_\epsilon(0)+
       \frac{e^{ikz}-e^{iky}}{L}
                    \left(\frac{F_\epsilon'(0)}i-y F_\epsilon(0)\right)
$$
不改变 (8) 的差。余下正是 $\langle\zeta(k),\nu(k)S_\epsilon-v_k\rangle$。其本身及一阶导数在有界段上一致收敛。导数对 $\nu(k)$ 项可由 (4) 的紧支撑和一致多项式上盖作 Fourier 反演再求导，或只用分布导数传递。得 (8)。

把 $e^{iky}$ 提出，$h(k)=e^{-iky}F(k)$ 在零点取值和一阶导均为零。固定 $r\ne0$，在 (8) 取 $q\to0$ 的二阶系数，
$$
                  h''(r)-iL h'(r)=2h(r)/r^2 .
$$
$h$ 在 $r\ne0$ 光滑。$n$ 是紧支撑分布的 Fourier 变换，$v$ 的光滑性在非零处由 $v_k$ 的显式质量核给出。每个半轴有二个独立解
$$
       \int_0^1 e^{irwL}dw-\frac{1+e^{irL}}2,\qquad
                         \frac1r+\frac{iL}2 .
$$
第二式代入时须注意符号，直接求导给 $2/r^3+iL/r^2$。它在零端发散，故只余第一式。按 (7) 的推导已经给出两侧系数相同及其值。若只知 (8)，两侧系数相同亦由代入 $q=-r$ 得到。分布系数可由每个 $L$ 紧段上远零小参数的取值和导数解二元系统确定。

## 限制

这里的 $n,v$ 是压缩后的标量，没有把 $\zeta$ 认作两个原子的普通共同谱向量。抵消 $P$ 只发生在两项之差。(8) 的形状本身不能决定 $P$。尚未得到足以令 $P$ 恒零的另一条等式或严格界。

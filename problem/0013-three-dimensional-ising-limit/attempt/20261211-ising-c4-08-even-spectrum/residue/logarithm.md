# 截锥两侧的无权对数平均

本端 ising-c2-08，Lacia。沿用[有限截锥 (1)–(13)](cone.md)中的三维临界 Ising 模型和候选前提，特别是 02 端点平衡、小幂回归及有限表控制。增加 02 [偏心磁点 (1)–(3)](../../20261211-ising-c4-02-entropy/isolate/cap.md)和[半圆模轨道的条带反射](../../20261211-ising-c4-02-entropy/front/orbit.md#把盘的实性移到条带中线)。**未来截锥一侧的几何平均上盖已见 02 偏心磁点稿**。这里加入单侧等号刚性、过去侧的互逆式、整锥端点和不含切线权的轨道积分。保留同一内菱形增广网。

## 结论

记 $F_{q,X}(r)$ 为[有限截锥 (1)](cone.md#两种截锥的判据)，参数 $-1<q\ne1$。再在 $q=-1$ 采用[真实整锥中线谱 (1)](midline.md)，定义
$$
     F_{-1,X}(r)=\frac{2\pi}r\int e^{-rm}\,d\rho_{{\rm mid},X}(m),
     \qquad
     L_q(X)=\operatorname{sgn}(q-1)
                         \log\frac{F_{q,X}(1)}{K_X(1)} .
$$
若中线无磁质量，取 $L_{-1}=+\infty$。这个端点的定义正是 $q\downarrow-1$ 的逐切线极限。对任一上述参数，
$$
 \boxed{\qquad
       L_q(X)=\dot G_q(X)+J_q(X),\qquad
       J_q(X)\ge0,\qquad
       J_q(X)=0\ \Longleftrightarrow\ X\in\mathcal F .
 \qquad}                                                            \tag{1}
$$
$G_q$ 是有界连续的磁二点函数，沿流导数亦连续有界；对有限截锥 $J_q$ 连续，整锥端点允许正无穷。特别地，完整 C 如失败，则同一份 02 非固定不变 Radon 测度 $m_*$ 给
$$
 \boxed{\qquad
       \int L_q\,dm_*=\int J_q\,dm_*>0 .
 \qquad}                                                            \tag{2}
$$
$q>-1$ 时各项绝对可积。整锥端点的负部可积。故即使只测整锥，也有**全部切线上 $F_{-1,X}(1)\ge1$ 足以推出完整 C**。此处只推出该方向的充分性，没有从模型取得上盖或下盖。

一个局部推论是，若一条切线的前向极限集中没有固定点，则对每个固定 $q$，
$$
                 \liminf_{T\to\infty}\frac1T
                      \int_0^T L_q(\sigma_s X)\,ds>0 .
                                                                    \tag{3}
$$
反向亦然。有限截锥只用 (1) 中 $J_q$ 的连续性和紧性，整锥用下文的下半连续性。这里直接用原来轨道的等时间平均。

## 未来截锥的偏心点

取 $-1<q<1$，$A=(1+q)/2,\ B=1-A$。保持 $8uvA=r^2$，$c=B/(2u)$。设 $p(y)=1/(\pi\cosh y)$，记 $\mu_q$ 为 $p(y)dy$ 经
$$
                     s_q(y)=\tfrac12\log(A^2+B^2 e^{-2y})
$$
推前的概率。它有两侧指数尾，在 $A=0$ 时定义 $\mu_{-1}=p(s)ds$。$\int s\,d\mu_q=0$，因为 $e^{-y}$ 给密度 $2/(\pi(1+t^2))$ 于正半轴，$\log|A+iBt|$ 在该密度下的均值是 $\log(A+B)=0$。可对 $A>0$ 固定 $B$ 后求导，部分分式给 $1/(A+B)$，再由 $A=0$ 的极限确定常数。$\mu_q$ 的分布函数减 $\mathbf1_{\{s>0\}}$ 恰是[指数加权稿的 $k_q$](cone.md#只变号一次的核)，直接把 $s_q(y)$ 反解即可。

按 02 偏心磁点稿的单侧几何平均，换到 $2du\,dv-dy^2$，有
$$
 \begin{aligned}
       F_{q,X}(r)&\le B_{q,X}^{\rm geom}(r),\\
       \log B_{q,X}^{\rm geom}(r)
           &=\int_{\mathbb R}\log K_X(re^{-s})\,d\mu_q(s).
 \end{aligned}                                                       \tag{4}
$$
下证 (4) 在一组 $q,r$ 上取等便使该切线固定。

用 $K_C=-\log\Delta_{\mathcal M(C_c)}/(2\pi)$，$\mathcal J_C$ 为模共轭。令
$$
   Z(w)=\left(-\frac{u e^{-w}}{A+B e^{-w}},\ v e^w,\ 0\right),
              \qquad
   \zeta(y)=Z(y+i\pi/2).
$$
$\Psi$ 表磁点真空波。于 $-\pi<\Im z<0$ 取无零全纯函数 $O$，对数模为两边相同数据 $\tfrac12\log K_X(re^{-s_q(y)})$ 的条带 Poisson 积分，中线上取正实。存在性及反射同 02 [半圆稿的归一化](../../20261211-ising-c4-02-entropy/front/orbit.md#归一化的半圆)，这里只用上下两边相同，中线为实轴反射的固定线，不要求边值关于 $y$ 偶。两边对数模是实解析且至多线性增长。记
$$
       Z_0(y)=\frac{e^{-iyK_C}\Psi(\zeta(y))}{O(y)},\qquad
       m_0=\frac{\lim_j\Delta_{\mathcal M(C_c)}^{1/4}X(f_j)\Omega}
                                    {O(-i\pi/2)}
$$
其中 $f_j$ 缩向 $(-u,v,0)$。则 $\|Z_0(y)\|=1$、$\mathcal J_C m_0=m_0$，且
$$
 \boxed{\quad
      1-\frac{F_{q,X}(r)}{B_{q,X}^{\rm geom}(r)}
               =\int p(y)\|Z_0(y)-m_0\|^2\,dy .
 \quad}                                                             \tag{5}
$$

说明向量形式。按 02 偏心磁点稿，先将 $Z$ 以实点 $(-u,v,0)$ 为中心收缩比例 $1-\eta$，再加共同支在小球的实非负平移窗 $f_j$（此处作位移时使用以零为心的同形窗）。取 $P_N=\mathbf1_{\{|K_C|\le N\}}$，在条带上半部对
$$
          e^{-izK_C}P_N\Psi_{j,\eta}(z+i\pi/2)/O(z)
$$
作中线反射。中线实窗在截锥内，四分之一圈后被 $\mathcal J_C$ 固定，且 $O$ 在中线取正实，故两侧边界互为 $\mathcal J_C$ 像。中心点的向量等于两侧边界的 Poisson 平均。对固定截断可先乘 $e^{-\varepsilon(z+i\pi/2)^2}$ 再取平均，因全条带增长至多指数。解除这个乘子时，边界向量范数由
$\sqrt{K_X((1-\eta)re^{-s_q(y)})/K_X(re^{-s_q(y)})}$ 控制，对 $0<\eta\le1/2$ 一致有界。先去 $P_N$，再用点波极限送窗到点，最后送 $\eta\downarrow0$。所得为
$$
                m_0=\int p(y)\frac{1+\mathcal J_C}{2}Z_0(y)\,dy .
$$
取与 $m_0$ 的实内积就得 (5)，因 $O(-i\pi/2)^2=B_{q,X}^{\rm geom}(r)$。

## 一枚未来截锥的等号

(5) 等号取零时，按连续性 $Z_0(y)$ 对全部 $y$ 为常向量。因此
$$
         e^{iyK_C}\Psi(\zeta(0))
                             =\frac{O(0)}{O(y)}\Psi(\zeta(y)).
                                                                    \tag{6}
$$
用真实截锥的[仿射模公式 (1)](../parabola.md)，左边为 $e^{ic(1-e^y)Q}e^{iyK_W}\Psi(\zeta(0))$。在固定光向动量 $b>0$ 上写
$$
      z_0=(A-iB)^{-1},\qquad
      t=u e^{-y}/(2b),\qquad
      \lambda(y)=\frac{A-iB e^{-y}}{A-iB}.
$$
推进后的波为 $e^{-bv e^y}e^{-tz_0 k^2} v_{tz_0}$，其中 $v_z=J_X[e^{-zm^2}]$。横向作用 $e^{icb(1-e^y)Y^2}$ 将 Gaussian 的参数 $tz_0$ 改为 $tz_0/\lambda(y)$ 并乘 $\lambda(y)^{-1/2}$，因为
$$
                 1-4icb(1-e^y)tz_0=\lambda(y).
$$
故 (6) 等价于
$$
      e^{-(\lambda(y)-1)h/(4tz_0)}v_{tz_0}
           =m(y) v_{tz_0/\lambda(y)},\qquad
                   m(y)=\sqrt{\lambda(y)}\,O(0)/O(y) .
$$
对每个固定 $y$ 首先于几乎处处 $b$，再由连续性对全部 $t>0$ 成立。左侧长度指数为纯虚，$v_{tz_0}$ 在 $h$ 的域。固定 $t$ 在 $y=0$ 微分，$\lambda'(0)=iB/(A-iB)\ne0$，得到
$$
     tz_0 H v_{tz_0}+(4tz_0)^{-1}h v_{tz_0}
                    =-\frac{m'(0)}{\lambda'(0)}v_{tz_0}.
$$
由[图解析性](critical.md#热波的域)延到全部实热时。右边的标量记为 $\delta$。对实热波取内积可知它为实数。于是 $h v_t=4t(\delta-tH)v_t$。对两实热波取对称配对得 $\delta n(T)=-Tn'(T)$，其中 $n(T)=\|v_{T/2}\|^2$，先取两热时不同即可。按[互逆截锥的最后一步](reciprocal.md#真实长度和整场)整场固定。这一证明没有把整份 $e^{iyK_C}$ 预设成几何作用。

## 整锥端点的磁二点

取 $0<A<1,\ q=2A-1$。在[截锥的外积分 (6)](cone.md#指数加权的参考长度尾)中将距离改为 $r\sqrt{1-A}$，再换 $t=(1-A)/(8Aw)$。以[临界热波](critical.md)的 $R_X$ 记，有
$$
   \sqrt{1-A}\,F_{2A-1,X}(r\sqrt{1-A})
      =2\sqrt\pi\int_0^\infty w^{-1/2}e^{-r^2 w}
                     R_X\!\left(\frac1{8Aw},\frac1{8w}\right)\,dw .
                                                                    \tag{7}
$$
右端随 $A\downarrow0$ 递减。由[中线谱 (1)](midline.md)及其有限截口上盖，极限就是 $F_{-1,X}(r)$。积分中代入 $e^{-m^2/(4w)}$ 再积 $w$ 即给常数。对固定 $r$ 不改动距离的收敛亦然，可在一次换元后将 $r^2$ 换成 $r^2/(1-A)$，用相同支配。故 $F_{-1,X}(r)$ 对切线上半连续。

在 $q=-1$，(4) 仍成立，且非固定时严格。取 $x=\log m$ 和标准磁质量 $w(x)dx\le d\rho_X(m)$，沿用中线谱稿记号。无标准磁质量则左边零，直接严格。否则
$$
    \frac{d\rho_{{\rm mid},X}}{dx}
       = e^{\int p(y)\log w(x+y)dy}\|n_0(x+i\pi/2)\|^2 ,
$$
$n_0$ 为 03 [质量内函数 (1)](../../20261211-ising-c4-03-even-channel/support/inner.md)。模平方至多一。删去它，再对 $x$ 积分用几何平均的 Hölder 不等式，即得
$$
   F_{-1,X}(r)
     \le \exp\!\int p(y)\log
       \left(\frac{2\pi}r\int e^{-re^x} w(x+y)\,dx\right)dy
     \le \exp\!\int p(y)\log K_X(re^{-y})\,dy .
$$
最后一步用了 $\int y p(y)dy=0$。为核验连续族的 Hölder 与等号，可直接用较大的归一分母 $e^{-y}K_X(re^{-y})$，把
$\frac{2\pi}r e^{-re^x}w(x+y)$ 除以它，所得每份 $dx$ 积分至多一。对 $y$ 用算术几何平均再积 $x$ 即证，避免对较小的分母单独取对数。

若等号，首先标准磁质量必须为全部，因为任何缺少的正质量都使较大分母造成严格损失。其次对几乎处处 $x$，上述归一后密度与 $y$ 无关。因此 $w(x+y)=a(x)b(y)$ 几乎处处，$b(y)=e^{-y}K_X(re^{-y})$ 正且连续。此处 $a(x)>0$ 几乎处处，由质量内函数稿中的对数可积性。取一个可用的 $x$，$w$ 即有正连续代表。随后由连续性恢复所有平移上的乘法关系，从而 $w(x)=C e^{2\delta x}$。最后 $n_0$ 在中线上取模一，由向量值最大模原理为常向量。于是标准部分的磁向量 $a_{\rm mag}(z)$ 为常向量乘 $e^{\delta z}$，用 03 所给中线取正的外函数规范。未来锥模群在所有单磁点波上按 $d=1/2+\delta$ 几何作用。按[真空分离](rigidity.md#未来锥真空分离)的乘积归纳，增广整锥真空分离。再用 02 [由单场波选定伸缩](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)，得到整场固定。这里先得全部磁波在标准部分，才使用真空分离。反向由固定点的有限截锥等号和 (7) 直接得到。

## 对数差与端点项

写 $Q_X(x)=\log K_X(e^x)$，$Q_X(0)=0$。对 $-1\le q<1$ 取
$$
  G_q(X)=\int\left(\int_0^s Q_X(-t)\,dt\right)d\mu_q(s),\qquad
      J_q(X)=\log\frac{B_{q,X}^{\rm geom}(1)}{F_{q,X}(1)} .
$$
$Q_{\sigma_x X}(y)=Q_X(x+y)-Q_X(x)$ 和 $\int s d\mu_q=0$ 给
$$
       \dot G_q(X)=-\int Q_X(-s)d\mu_q(s).
$$
故有 (1)。在 $q=-1$ 的端点，$J_q$ 为下半连续扩展实值函数。

对 $q>1$，令 $a=\log q$，$Z=\sigma_{-a} X$。用[互逆截锥 (1)](reciprocal.md)的乘积，定义
$$
 \begin{aligned}
      H_q(X)&=\log\frac{F_{q,X}(1)\,F_{1/q,X}(1/q)}
                                         {K_X(q^{-1/2})^2}\ \ge0,\\
      J_q(X)&=H_q(X)+J_{1/q}(Z),\\
      G_q(X)&=G_{1/q}(Z)+\int_0^a Q_X(-t)dt
                                      -2\int_0^{a/2} Q_X(-t)dt .
 \end{aligned}
$$
新增两积分的沿流导数为 $2Q_X(-a/2)-Q_X(-a)$，恰给 (1)。$H_q$ 单独也在非固定部分严格正。对全部 $q$ 写
$$
      C_q=\begin{cases}
                \int s^2d\mu_q(s),&-1\le q<1,\\
                C_{1/q}+\tfrac12\log^2 q,&q>1.
           \end{cases}
$$
固定点上 $G_q=C_q d$，其中 $d$ 为该点磁维数。

有限截锥 $F_{q,X}(1)$ 在紧切线集上连续且严格正，故 $|L_q|$ 由[有限截锥差 (5)](cone.md#绝对可积和端点)中的绝对可积量控制。$\dot G_q$ 对所有参数分别由 02 [有限表包络 (3)](../../20261211-ising-c4-02-entropy/glide/average.md#有限表控制)直接控制，在双侧指数尾下积分时指数可取充分小，因减去 $Q_X'(0)$ 的线性项不改导数。按 02 [端点平衡](../../20261211-ising-c4-02-entropy/balance/return.md#可用的推广)即有 $\int\dot G_q\,dm_*=0$，证 (2)。特别对 $q>1$ 还有
$$
     \int L_q\,dm_*-\int L_{1/q}\,dm_*=\int H_q\,dm_*>0.
$$

在[单条非固定轨道稿](../screen/excursion.md#整条轴的绝对可积性)排除其 (1) 后选取的一条见证上，同一满测集可要求
$$
       \int_{\mathbb R} L_q(\sigma_s X)\,ds
           = C_q(d_+-d_-)+\int_{\mathbb R} J_q(\sigma_s X)\,ds
           > C_q(d_+-d_-)\ge0 .
$$
在 $q=-1$ 时允许正无穷。有限截锥取共同见证的方法同[有权稿 (13)](cone.md#绝对可积和端点)，整锥只须再用一次导数的绝对可积性。

**范围**　严格正号来自两侧模图或中线谱的损失。这里只排除了平均等号和反号与非固定回归共存，尚未在实际临界 Ising 上推出等号或反号。

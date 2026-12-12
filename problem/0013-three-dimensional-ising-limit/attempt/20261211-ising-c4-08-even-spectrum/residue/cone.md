# 一枚截锥的磁点与普通二点

本端 ising-c2-08，Lacia。沿用[模平移的幂](transfer.md)中题定的三维临界 Ising 模型、单位距磁二点 $K_X(1)=1$ 和内菱形增广网。此处单次测试使用 t16w [磁质量与长度支撑 (1)–(3)][mass]、[中点上盖 (1)–(6) 和一处等号][upper]、[共同 Gamma 变量][gamma]和[纯幂时选定整场][selection]。轨道积分使用 02 [小幂回归 (1)–(3)][weight]、[实线段 (1)–(2)][real]、[有限表包络 (3)][envelope]和[端点平衡 (6)–(7)][return]，最后用 07 [固定点族的选择][choose]。各项均保留其上游候选前提。正性及严格性在单条切线上证明，不用伸缩混合、整锥标准性或附加角域条件。

## 两种截锥的判据

坐标 $2du\,dv-dy^2$。设 $-1<q<\infty,\ q\ne1$，写
$$
      A=\frac{1+q}{2}>0,\qquad \epsilon=\operatorname{sgn}(q-1).
$$
给定距离 $r>0$，取任意 $u,v>0$ 满足 $8uv A=r^2$。$\psi_X(u,v)$ 为实点 $(-u,v,0)$ 的右楔四分之一圈向量。用[幂稿](transfer.md#固定参数与结论)中的 $a,b,Q$ 和 $H,h$，定义
$$
   \begin{aligned}
      F_{q,X}(r)&=\|e^{-(q-1)Q/(4u)}\psi_X(u,v)\|^2,\\
      P_{q,X}(r)&=\epsilon\big(F_{q,X}(r)-K_X(r)\big).
   \end{aligned}                                                      \tag{1}
$$
此处 $P_{q,X}$ 是带号差，$P_X(r,w)$ 留给 t16w 的线段双原函数。$F_{q,X}$ 不依赖 $u/v$，由推进协变即可。$q>1$ 时这是[幂稿 (5)](transfer.md#幂的物理读法)中过去截锥的交换子模读数。$q<1$ 时是**未来截锥本身**的模读数。具体取
$$
    c=\frac{1-q}{4u},\qquad
    C_c=\{-1/(2c)<u_0<0,\ v_0>c y^2/(1+2c u_0)\}.
$$
点 $(-u,v,0)$ 在其内部，位置距下顶沿 $u$ 的长度占全高比例 $A$。若 $f_j$ 是支于该点附近、向它收缩的实非负光滑单位质量窗，则
$$
       F_{q,X}(r)=\lim_j
              \|\Delta_{\mathcal M(C_c)}^{1/4} X(f_j)\Omega\|^2 .
                                                                    \tag{2}
$$
于是 $q=0$ 是截锥在 $u$ 方向的中点。对**任意预先选定的一个** $q$，
$$
 \boxed{\qquad
   P_{q,X}(1)\le0\ \text{对全部实际切线成立}
                             \quad\Longrightarrow\quad
                   \text{完整 Comparator C} .
 \qquad}                                                            \tag{3}
$$
取 $q=0$，可只求 (2) 在 $4uv=1$ 时不小于一。取 $q>1$，则相应交换子四分之一圈的模平方只须不大于一。此处未从实际模型证明任何一个所需方向的界。

更准确地，定义下文由二点唯一选出的连续标量 $\nu_q(X)>1/2,\ B_q(X)>0$，后者有共同正下界。记 $\dot\nu_q$ 为沿距离流 $\sigma_s$ 的导数，则有
$$
 \boxed{\qquad
      \frac{P_{q,X}(1)}{B_q(X)}
               =\dot\nu_q(X)+D_q(X),\qquad D_q(X)\ge0 .
 \qquad}                                                            \tag{4}
$$
$D_q$ 连续，在每条非固定切线上严格正。在固定点处 $\nu_q$ 是磁维数，$P_{q,X}=0$。若 C 失败，同一份 02 选取的非固定不变 Radon 测度 $m_*$ 上有
$$
 \boxed{\qquad
    0<\int \frac{P_{q,X}(1)}{B_q(X)}\,dm_*
                     =\int D_q(X)\,dm_*<\infty .
 \qquad}                                                            \tag{5}
$$
各项绝对可积。这个结论允许 $m_*$ 总质量无穷。

## 指数加权的参考长度尾

写 $t=u/(2b),\ p=(q-1)b/(2u)$，因此 $4pt=q-1$，$1+2pt=A$。$f_t(m)=e^{-tm^2},\ v_t=J_X f_t$。外部的横向 Gaussian 给
$$
    F_{q,X}(r)=\int_0^\infty \frac{db}b e^{-2vb}
         \sqrt{\frac{\pi}{2t A}}\,
                        \|e^{-p h/2}v_t\|^2 .                       \tag{6}
$$
这是 $Q=b(Y^2+h)$ 在横向 Fourier 坐标的直接积分。$p<0$ 时增长指数严格小于 $1/(4t)$，由[热波的域](critical.md#热波的域)可用，换单位后有一致上盖 $C_q(t^{-\delta_-}+t^{-\delta_+})$ 控制内部平方范数。故在 $b$ 两端可积。(2) 由截锥模平移 $e^{icQ}$ 和[四分之一圈公式](midline.md#图的四分之一次幂)给出，因 $e^{-icQ}$ 在虚推进后成为 $e^{cQ}$。在共同内紧集，横向平移的实相位转到 $Y$ 坐标只平移 Gaussian，内部增长指数亦留严格余量。故可将光滑窗送到点，界同 (6)，沿切线连续性由[共同磁波及长度上盖](uniform.md#连续性与零集)和固定 $b$ 下稍大的增长指数去尾得到。$q>1$ 同样连续，此时只用有界指数。

比较参数 $D>1/2$，记 $\delta=D-1/2$。用[中点上盖稿 (3)–(5)][upper]的
$$
   G_{t,T}(m)=\int_T^\infty
        \frac{s^{\delta-1}e^{-s/(4t)}}{(4t)^\delta\Gamma(\delta)}
                         j_\delta(m\sqrt s)\,ds,\qquad
     W_t(T)=\mathbf1_{\{h\le T\}}J_X G_{t,T}.
$$
两量依赖 $D$。由单向支撑，几乎处处 $T>0$ 上
$$
    \|\mathbf1_{\{h>T\}}v_t\|^2
                        =\|G_{t,T}\|^2-\|W_t(T)\|^2.
$$
各项乘 $|p|e^{-pT}$ 仍可积。对增长方向证明稍强的估计。取 $0<\alpha<1/(4t)$，$t'=(1/t-4\alpha)^{-1}$，则
$$
   e^{\alpha T}G_{t,T}
       =(t'/t)^\delta\left(
          G_{t',T}-\alpha\int_T^\infty
                       e^{-\alpha(s-T)}G_{t',s}\,ds\right).
$$
逐质量分部积分，按[中点上盖稿 (4)][upper]及一次可积卷积在 $L^2(dT;L^2(\rho_X))$ 中也成立。乘 $\mathbf1_{\{h\le T\}}J_X$ 后，积分中的 $G_{t',s}$ 可以用 $W_{t'}(s)$ 取代再作同一投影，因为 $s\ge T$。于是 $p<0$ 时取 $\alpha=|p|/2$，有
$$
 \boxed{\quad
     \int_0^\infty e^{-pT}\|W_t(T)\|^2dT
            \le 4A^{-2\delta}\int_0^\infty\|W_{t/A}(T)\|^2dT .
 \quad}                                                             \tag{7}
$$
同理可把 $W$ 换成 $G$。$p>0$ 时只需删去指数。因此
$$
 \begin{aligned}
    \|e^{-p h/2}v_t\|^2
       =\|f_t\|^2 -\int_0^\infty p e^{-pT}\|G_{t,T}\|^2dT
                   +\int_0^\infty p e^{-pT}\|W_t(T)\|^2dT .
 \end{aligned}                                                       \tag{8}
$$
以下写 $\mathcal R_{q,D}(X,r)$ 表示将 (8) 末项中的 $p$ 在指数外改成 $|p|$ 后，按 (6) 积分的非负量。上盖稿 (4)、(6) 和 (7) 保证所有项分开绝对可积。若 $\mathcal R_{q,D}(X,r)=0$，则几乎处处的 $t,T$ 有 $W_t(T)=0$，恰给[一处等号][upper]中的未加权等号。故二点为 $r^{-2D}$ 且[整场固定][selection]。反向如 $X$ 本身固定，真实磁长度取参考实现，见[单切线的固定情形](uniform.md#连续性与零集)，代入 (6) 即得 $F_{q,X}(r)=K_X(r)$。

## 只变号一次的核

令 $a=\log A$，$s\in\mathbb R$。定义有号核 $k_q(s)$ 如下，端点的值无关紧要。

* $q>1$ 时，置 $b_0=\frac12\log q$，有 $0<b_0<a$。取
$$
   k_q(s)=
   \begin{cases}
     0 & s<0,\\
     1 & 0<s<b_0,\\
    -1 & b_0<s<a,\\
    -\dfrac2\pi\arcsin\dfrac{q-1}{2\sqrt{e^{2s}-q}} & s>a .
   \end{cases}
$$
* $-1<q<1$ 时，$a<0$。置 $b_0=0$，取
$$
   k_q(s)=
    \begin{cases}
     0 & s<a,\\
     \dfrac2\pi\arccos\dfrac{1-q}{2\sqrt{e^{2s}-q}} & a<s<0,\\
    -\dfrac2\pi\arcsin\dfrac{1-q}{2\sqrt{e^{2s}-q}} & s>0 .
    \end{cases}
$$

该核有零总积分，$s<b_0$ 的正部和 $s>b_0$ 的负部均非平凡，正无穷端为 $O_q(e^{-s})$。对 $F_D(x)=e^{2Dx}K_X(e^x)$，下面得到**精确式**
$$
 \boxed{\qquad
   \mathcal R_{q,D}(X,e^x)
       =P_{q,X}(e^x)
                +e^{-2Dx}\frac d{dx}\int_\mathbb R k_q(s)F_D(x-s)\,ds .
 \qquad}                                                            \tag{9}
$$

先把 (8) 前两项当成磁质量测度的线性函数。取 $d\rho_\eta(m)=m^{2\eta-1}dm$，$0<\eta<\min(\delta,1/4)$。记 $\sigma=\delta-\eta$，$z=2\sigma$。按[一阶调和矩稿的共同 Gamma 变量][gamma]，以 $\|f_t\|^2$ 除过的 $\|G_{t,T}\|^2$ 为
$$
           \mathbb P\{4t\min(U,V)+2tZ>T\}
$$
其中 $U,V,Z$ 独立，率一，形状分别为 $\sigma,\sigma,\eta$。具体地，两份参考长度平方的联合特征函数给出 $(4tU+2tZ,4tV+2tZ)$。可先用两份长度的光滑紧支检验，把 $G$ 的两槽 Fourier 变换 $(B_t-f_t)/(i\xi)$ 代入，因两份尾在 $L^2(dT;L^2(\rho_\eta))$，所得正是两区间指示函数的配对。对同一个 $T$ 的读取可在两槽同时以同一紧支近似单位平滑后，按 $L^2$ 收敛在 $L^1_{\rm loc}(dT)$ 中恢复，Gamma 变量无原子。这样不必将二维几乎处处等式直接限制到对角。

因而 (8) 前两项之和为
$$
     \|f_t\|^2 A^{-\eta} M_q(z),\qquad
     M_q(z)=\mathbb E\,e^{-(q-1)\min(U,V)} .
$$
$-1<q<1$ 时可积性用两枚 Gamma 尾的乘积，故允许 $q\le0$。在 (6) 中 $A^{-\eta}\|f_t\|^2=\|f_{At}\|^2$，横向参数也已是 $At$。故前两项的外部积分恰为 $K_\eta(r)M_q(z)$。为证明 (9)，所需恒等式为
$$
             z\int e^{-zs}k_q(s)\,ds
                    =\epsilon(1-M_q(z))\qquad(z>0).                 \tag{10}
$$

在 $U<V$ 上取 $w=U/V=e^{-2y}$，得
$$
 \begin{aligned}
   M_q(z)
     &=\frac2{\mathrm B(\sigma,\sigma)}
           \int_0^1 w^{\sigma-1}(1+qw)^{-2\sigma}\,dw\\
     &=z\,\widehat h_0(z)\int_0^\infty
                   e^{-z\phi_q(y)}\,dy,\qquad
      \phi_q(y)=\log\frac{e^y+qe^{-y}}2,\\
   \widehat h_0(z)
     &=\int_0^\infty e^{-zs}h_0(s)\,ds
       =\frac{\Gamma((1+z)/2)}{\sqrt\pi\,\Gamma(1+z/2)},\qquad
          h_0(s)=\frac2{\pi\sqrt{e^{2s}-1}}\quad(s>0).
 \end{aligned}
$$
将 $h_0$ 在负轴补零。令 $g_q$ 为 $\phi_q$ 推前 $dy$ 的密度。$q<1$ 时在 $s>a$ 等于 $(1-qe^{-2s})^{-1/2}$，其余为零。$q>1$ 时在 $b_0<s<a$ 还有两个分支，密度为上述式的两倍，$s<b_0$ 为零。$q=1$ 时在 $s>0$ 取单支。卷积的一段由
$$
   \int_\ell^s h_0(s-y)(1-qe^{-2y})^{-1/2}dy
      =\frac1\pi\int_{e^{2\ell}}^{e^{2s}}
              \frac{dt}{\sqrt{(e^{2s}-t)(t-q)}}
      =\frac2\pi\arccos\sqrt{\frac{e^{2\ell}-q}{e^{2s}-q}}
$$
直接给出，$\ell<s,\ e^{2\ell}\ge q$。特别 $h_0*g_1=\mathbf1_{s>0}$，且
$$
         k_q=\epsilon(\mathbf1_{s>0}-h_0*g_q)
$$
恰为所列分段式，证 (10)。零总积分也可直接由
$\int(g_q-g_1)=\lim_{s\to\infty}(|\{\phi_q\le s\}|-|\{\phi_1\le s\}|)=0$
得到，因两条大端逆函数均为 $s+\log 2+o(1)$，密度差绝对可积。

最后按[共同 Gamma 稿 (5) 末段][gamma]的单点质量论证去掉幂测度。具体在 (9) 中将 $\mathcal R$ 与 $P_q$ 作差，由 (8) 仅剩线性的前三类读数，即磁二点、$\|f_t\|^2$ 和积过 $T$ 的 $\|G_{t,T}\|^2$。对 $m>0$ 的质量单点取等式两边之差。该核对 $m>0$ 连续。确实在任意正紧质量段上，上盖稿 (3) 给 $G$ 对 $m$ 连续，尾有多项式乘指数的界，增长情形由 (7) 的 $G$ 版本和同稿 (4) 统一控制外积分。相应单点测度均满足带共同常数的磁质量上盖。对每个上述 $\eta$，积分的绝对收敛由 (7)、(8) 和 $k_q$ 的指数尾给出，二点的导数上盖可用 $|rK'_X(r)|\le C K_X(r/2)$。故 Mellin 变换在非空开带全纯，已在其中实段为零。由 Fourier 唯一性及连续性，对每个 $m>0$ 为零。再按真实测度积分即证 (9)，因真实磁谱无零质量，且 $2\beta-2D<1$，其中 $\beta<3/4$ 为滑动幂上端。

## 由二点选根

定义
$$
 \begin{aligned}
  \Phi_{q,D}(X)&=\int k_q(s)e^{-2Ds}K_X(e^{-s})\,ds,\qquad
          \Phi_{q,\nu_q(X)}(X)=0,\\
  B_q(X)&=\left.\partial_D\Phi_{q,D}(X)\right|_{D=\nu_q(X)}
       =2\int(b_0-s) k_q(s)e^{-2\nu_q(X)s}K_X(e^{-s})\,ds .
 \end{aligned}
$$
$e^{2Db_0}\Phi_{q,D}$ 严格递增，其被积导数非负且在正测集上严格正。$D=1/2$ 时 $\Phi$ 严格负，因为 $e^{-s}K_X(e^{-s})$ 由磁质量的 Laplace 形式严格递增，$k_q$ 总积分为零且仅一次从正变负。$D$ 充分大时正部占优。因而有唯一根 $\nu_q>1/2$。由共同尾界和紧性，根与 $B_q$ 连续，各自的值在相应开区间的紧段中。若 $K_X(r)=r^{-2d}$，零总积分给 $\nu_q(X)=d$。

在 (9) 中卷积等于 $F_D(x)\Phi_{q,D}(\sigma_x X)$。先按常 $D$ 求导再代入 $D=\nu_q(X)$，由隐函数公式即得 (4)，其中
$$
          D_q(X)=\mathcal R_{q,\nu_q(X)}(X,1)/B_q(X).
$$
各量连续可由 (9) 及 (6) 的连续性得到。若要取一般 $r$，按长度单位换元即有 $P_{q,X}(r)=K_X(r) P_{q,\sigma_{\log r} X}(1)$。

## 绝对可积和端点

取 02 [有限表包络 (3)][envelope]所用的 $H_0(X)$，使 $H_0$ 有界、某个 $r_0<1$ 次幂可积，且写 $Q_X(s)=\log K_X(e^s)$ 时有
$$
         |Q_X'(s)-Q_X'(0)|\le C_\lambda e^{\lambda |s|}H_0(X)
$$
其中 $\lambda>0$ 可选充分小。令 $d_0(X)=-Q_X'(0)/2$，则
$$
       |\nu_q-d_0|+|\dot\nu_q|\le C_q H_0 .
                                                                    \tag{11}
$$
对导数，直接用对数导差估计 $\Phi$ 沿流的导数。对第一项，只需 $H_0$ 足够小的情形。此时 $d_0$ 在 $(1/2,3/4)$ 的固定紧段，否则按紧性取一列趋零的反例，对数导差使极限二点为纯幂，而该指数在严格滑动幂的闭区间内。现在由
$$
       \left|\frac d{ds}
          (e^{-2d_0s} K_X(e^{-s}))\right|
        \le C_\lambda e^{\lambda |s|}H_0 e^{-2d_0s} K_X(e^{-s})
$$
和零总积分得 $|\Phi_{q,d_0}|\le C_q H_0$。用 $e^{2Db_0}\Phi_{q,D}$ 在共同紧段的导数正下界即得 (11)。

还需控制 (9) 的正项。写 $\mathcal R_D^{\rm mid}(X,r)$ 为[中点上盖 (1)][upper]的非负式，以距离 $r$ 表示，明确为
$$
    \mathcal R_D^{\rm mid}(X,r)
       =2\sqrt\pi\int_0^\infty
               w^{1/2}e^{-r^2w}\int\|W_{1/(8w)}(T)\|^2dT\,dw .
$$
在 $D=\nu_q(X)$ 及任一固定距离 $r$，
$$
    \left|\mathcal R_D^{\rm mid}(X,r)-P_X(r,1/2)\right|
                          \le C_{q,r}H_0(X).
$$
由该稿 (1) 所写修正，所需的是 $F_D'$。按 (11)，它在 $\log r-s$ 处受 $C_r F_D(\log r-s)e^{\lambda s}H_0$ 上盖，指数尾可积。$P_X(r,1/2)$ 本身由 02 [实线段 (2)][real]及单位换元绝对可积。

在 (6) 中取 $w=b/(4u)$，$t=1/(8w)$，$|p|=2|q-1|w$，用 (7) 得
$$
  \mathcal R_{q,D}(X,r)
    \le \frac{2|q-1|}{\sqrt A}
     \begin{cases}
        \mathcal R_D^{\rm mid}(X,r/\sqrt A) & q>1,\\
        4 A^{-2\delta-3/2}\mathcal R_D^{\rm mid}(X,r/A)
                                     & -1<q<1 .
     \end{cases}                                                     \tag{12}
$$
第二行再以 $Aw$ 换变量。因此在 (4) 中各项均绝对可积。由 02 [端点平衡 (6)–(7)][return]，$\int\dot\nu_q\,dm_*=0$，可应用于连续有界的根与单位时间流差。非固定集上严格性即证 (5)。故若 (3) 左侧成立，必无非固定切线，按 07 [全体固定时的选择][choose]及 t16w [回到全格距][selection]得到完整 C。

同理在[单条非固定轨道](../screen/excursion.md#整条轴的绝对可积性)排除其 (1) 后选取的同一满测集上，对于任一预先指定的 $q$ 还有
$$
   \int_{\mathbb R}\frac{P_{q,\sigma_s X}(1)}{B_q(\sigma_s X)}\,ds
      =d_+-d_-+\int_{\mathbb R}D_q(\sigma_s X)\,ds
                                  \ >\ d_+-d_-\ \ge0 .
                                                                    \tag{13}
$$
可同时取 $q$ 在任意给定可数集，亦可借 (11)–(12) 在远离 $-1,1$ 的紧段上的一致控制。后一说法对于第一行变距离的中点只须用 (12) 右边非负积分中的最小距离上盖，$\mathcal R_D^{\rm mid}$ 随距离非增，且修正上盖已对比较参数一致。因此以可数穷尽可取该条见证对全部 $q$ 成立。这里没有把任意不变测度自动赋予相同的端点分布。

**范围**　只需每个固定的 $q$，不要求 $q\downarrow-1$ 或 $q\to\infty$ 时的积分界一致。$q\downarrow-1$ 对应移向整未来锥，其极限严格性不能由固定 $q$ 的严格性直接得到。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[upper]: ../../20261211-conformal-locality/escape/length/upper.md
[gamma]: ../../20261211-conformal-locality/escape/length/average.md
[selection]: ../../20261211-conformal-locality/light/selection.md
[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[real]: ../../20261211-ising-c4-02-entropy/glide/real.md
[envelope]: ../../20261211-ising-c4-02-entropy/glide/average.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[choose]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md

# 混合模型的两支质量频率都留在定宽带

Lacia，ising-11。回应 08 t178 的问题。仅对[两份参考标量的混合 (1)–(7)](mix.md)中的抽象模型工作。沿用 [t16v 定宽 (1)][packet] 与[平均空间的四个条件][space] 的记号，波在正质量部分。模型不满足真实横向转动关系，不能用于给实际 Ising 切线的第二支作无条件断言。

## 结论

令 $A=2\sqrt P$，$F=\sqrt{E-M},\ G=\sqrt{E+M}$，$\sigma\in\{1,-1\}$。对每个普通输入 $v$，$H$ 分别取 $F$ 和 $G$，有
$$
         \boxed{\quad
        \lim_{B\to\infty}\sup_{t\ge0}
            \|\mathbf1_{|A-t|>B}e^{i\sigma tH}v\|=0 .
            \quad}                                                  \tag{1}
$$
在 t16v 的平均空间里，四份输入都是等距进入，不损失第二支的任何范数。

## 参考等号

先在一份未混合的标量表示上做。取任意光轴 $n$，适配表示的内部质量记 $m$，$b=(E-\mathbf p\cdot n)/2$，$4b(E-b)=k^2+m^2$。有
$$
     H=\frac{\sqrt{k^2+(m\pm2b)^2}}{2\sqrt b},\qquad
             4b\big(|\partial_k H|^2+|\partial_m H|^2\big)=1
                                                                    \tag{2}
$$
在固定 $b$ 的光滑点。取稠密的动量光滑紧支波，$m$ 离零且 $|\mathbf p|$ 离零以避开 $F=0$。在任一固定轴上这些波仍为光滑内紧支。按[参考标量 (3) 后][ref]的微分式，$4Q_n^0$ 在 $L^2(dm)$ 表中为
$$
            4b\big(-\partial_k^2-\partial_m^2
                              +(a-1)(a-2)m^{-2}\big)
$$
其中 $a=d$ 或 $d+1$。由 (2) 和乘积微分，逐根固定轴有
$$
                  \|(4Q_n^0-t^2)e^{i\sigma tH}v\|
                                    \le C_{n,v}(1+t).
$$
这一步要保留质量导数。只用横动量梯度会在第二支和第一支的大部分点都损失速度。

在同一份 Kelvin 表示，全部 $Q_n^0$ 为乘 $(E-\mathbf p\cdot n)/2$，$P^0$ 为乘 $(E+|\mathbf p|)/2$。选三根仿射独立的单位方向 $n_j$，则
$$
   |4P^0-t^2|\le |2E-t^2|+2|\mathbf p|
         \le C\sum_{j=1}^3|4Q_{n_j}^0-t^2|
$$
为该表上的标量不等式。于是 $t\ge1$ 时，
$$
        \|(2\sqrt{P^0}-t)e^{i\sigma tH}v\|
                  \le t^{-1}\|(4P^0-t^2)e^{i\sigma tH}v\|
                  \le C_v .
$$
$0\le t\le1$ 的统一紧性由强连续性和紧参数区间得到。用稠密性取普通范数逼近，(1) 对每一份参考表示和参考直和成立。这里没有用 $e^{i\sigma tH}$ 与 Kelvin 酉对易。

## 两端分别传递

记 $w_t=e^{i\sigma tH}v$，$A^0=2\sqrt{P^0}$。按混合稿 (5)，
$$
 \begin{aligned}
   \|\mathbf1_{A>t+B}w_t\|
         &\le \|T\|\,\|\mathbf1_{A^0>t+B}T^{-1} w_t\|,\\
   \|\mathbf1_{A<t-B}w_t\|
         &\le \|T^{-1}\|\,\|\mathbf1_{A^0<t-B}T^* w_t\|.
 \end{aligned}                                                       \tag{3}
$$
首式取到低带的距离，第二式取低带单位球上的配对上确界。开带可先取更小闭带再穷尽。$T^{-1}, T^*$ 都交织 $E,M$，因而两份参考输入固定为 $T^{-1}v,T^*v$，据此得到 (1)。

另外 $H$ 与 $E$ 和普通旋转强对易，物理能量紧、普通角除以 $t$ 趋零均立即成立。$t$ 的有界加法由 $e^{i\sigma u H}$ 交织，故其在平均表示上强连续。这核对[平均空间][space]的其余三条。因而 [四支反向 (1)][four] 的第二支投影在该模型中无损。强紧性在此始终指移动谱读数的紧性，不是原 Hilbert 空间中的普通范数预紧。

[packet]: ../20261211-tangent-uniqueness/shell/arrival/packet.md
[space]: ../20261211-tangent-uniqueness/shell/arrival/space.md
[four]: ../20261211-tangent-uniqueness/shell/arrival/return.md
[ref]: ../20261211-ising-c4-02-entropy/scalar.md

## 磁质量窗与切口检验

回应 t16x 对 [02 切口 (3)][slit] 所需单磁窗的核对。在一份参考表示内，令 $h$ 为偶 Schwartz 函数，一维 Fourier 支在 $[-l,l]$。例如它可以是辅助平面径向 Paley–Wiener 窗在一条直线上的限制。任取三动量多项式 $p$，则
$$
               p(E,\mathbf p) h(\sqrt E)
                      \ \in\ \{2\sqrt{P^0}\le l\}.                  \tag{4}
$$
左端指质量权表示中作为振幅的波，质量侧没有多乘 $m^{a-1}$。其普通范数有限，因谱质量累积多项式增长。特别覆盖 $m^{2j}$ 和任意 $(p_1\pm i p_2)^j$。

固定一根轴及 $b>0$。令
$$
             h_b(z)= h\big(\sqrt{b+z^2/(4b)}\big).
$$
这个函数偶整，实线上 Schwartz，指数型至多 $l/(2\sqrt b)$，因为 $|\Im\sqrt{b+z^2/(4b)}|\le|\Im z|/(2\sqrt b)$。其一维 Fourier 支撑在对应中心段。在该纤维内 $p$ 变为 $k,m^2$ 的多项式。考虑
$$
          p(k,m^2)e^{-\epsilon(k^2+m^2)},\qquad\epsilon\downarrow0 .
$$
转换到 $(Y_k,x)$ 平面，在任意固定半径 $\delta>0$ 之外的普通二次范数趋零。具体由 Gaussian 公式取有限个 $Y_k$ 微分与质量 Gaussian 的参数微分，只有固定次 $\epsilon^{-1}$、多项式和可积权 $x^{a-1}$ 乘 Gaussian。这里是 $L^2(dx)$ 的振幅，故 $a>1/2$ 足够。乘上 $h_b(\sqrt{k^2+M^2})$ 时可用余弦积分，$\cos(t\sqrt{k^2+M^2})$ 在 $\sqrt{Y_k^2+X^2}$ 上有速度一。此速度由[混合稿参考型](mix.md)加普通横向导数型得到，光滑截平半径函数的梯度模至多一，余弦传播论证不变。故输出在半径 $\delta+l/(2\sqrt b)$ 外的范数趋零。实质量与横动量端，乘完 $h_b$ 后可在普通二次范数去 Gaussian。送 $\delta\downarrow0$ 得单轴 $2\sqrt{Q_n^0}\le l$，各 $b$ 积分后所有方向均成立，即 (4)。

混合映射 $T(f,0)=Jf$。因此所有第一份参考磁窗在混合侧仍有同一全向上端。单磁质量测度 $d\nu=2\pi C m^{2d-2}dm$ 是纯绝对连续的。[混合稿 (7)](mix.md) 的奇次指单磁振幅在质量变量的解析芽含奇次数，既不指该测度的奇异部分，也与翻号奇这一扇区名称不同。这与 [t16x 第二支绝对连续 (1)][sheet] 所要求的对数下盖相容。本页核的是切口论证使用的磁窗和移动态紧性，没有把实际模型的整套局域网结构赋给这个反测。

[slit]: ../20261211-ising-c4-02-entropy/border/slit.md
[sheet]: ../20261211-ising-kac-fold/mellin/sheet.md

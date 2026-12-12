# 原格远隔两窗再移一格的全阶严格比较

针对三维最近邻、单位耦合、精确临界、零场无限体积自由态。本页沿用[全尺度滑动幂][power]、[有号投影][signed]、[热投影][addition]、[格层传递][layer]、[磁荷传递][charge]、[首根单纯与统一间隙][simple]及[远端严格 Rayleigh][far]。这些证明仍按同题候选前提使用。新增部分是原格单步差分、全阶一致比较和首根严格序。没有假设 C、连续尺度律或两个格宽的同律。

## 陈述

任取固定两枚非负非零光滑紧支体窗 $f,g$。格宽 $s$ 取所有正实数，按[首根单纯稿][simple]用高斯探针标准差 $A_s$ 归一，$X_s(f)=A_s^{-1}\sum_x f(x/s)\sigma_x$。$y_{s,f}$ 为该读数的第一枚正特征根，写
$$
   U=y_{s,f} X_s(f),\qquad V_n=y_{s,g} A_s^{-1}
          \sum_x g((x-n e_1)/s)\sigma_x,\qquad
   M_n(z,w)=E e^{\mathrm i(z U+w V_n)} .
$$
$n$ 取正整数。记 $u_s=s^3/A_s$，$K_n=u_s^2 G(n e_1)$，$G(x)=E\sigma_0\sigma_x$。

存在 $s_0,L_0,c>0$，依两枚窗形，**与阶数和相对振幅无关**。对所有 $s\ge s_0$、$n\ge L_0s$，有
$$
 \boxed{\quad [z^a w^b]\big(\log M_{n+1}-\log M_n\big)
     \ \ge   \begin{cases}
       c K_n/n, & a,b\text{ 为正奇数},\\
       c ab K_n^2/n, & a,b\text{ 为正偶数}.
   \end{cases}\quad}                                              \tag{1}
$$
其它系数为零。左边正是 $(-1)^{(a+b)/2-1}\kappa(U^a,V_n^b)/(a!b!)$ 在移开一步前减去移开后的值，幂指重复槽。单窗归一只为了给出统一下盖，严格符号对任意正单位保留。

并且
$$
     M_{n+1}(z,w)> M_n(z,w)\qquad(0<z,w\le1),                      \tag{2}
$$
故对任意 $p,q>0$，$p U+q V_n$ 的第一枚正根在再移一格后严格增大。包括两枚单窗按给定强度首根相同的情形。这个结论在同一张原格上作实际平移。

## 单步差分

以下 $k=n/s$，$\eta>0$ 可逐次缩小。由[滑动幂 (1)][power]，$K_n\lesssim k^{-2\alpha}$，$\alpha>1/2$。由轴向反射正性，$G(n e_1)$ 非增、凸，且
$$
                      K_n-K_{n+1}\asymp K_n/n .                    \tag{3}
$$
上界用 $n/2$ 到 $n$ 割线，下界用 $n$ 到 $C n$ 割线，固定 $C$ 足够大使 $K_{Cn}\le K_n/2$。

记 $M_f(z)=E e^{\mathrm i z U}$，$M_g$ 类似，用[磁荷传递 (2)–(3)][charge]的原格线性泛函 $\ell$ 定义
$$
        H_f(z)=u_s^{-1}\ell(\sin(zU)),\qquad
        H_g(w)=u_s^{-1}\ell(\sin(w V_0)).
$$
在任意预定复双圆盘上一致有
$$
 \begin{aligned}
   B_n&=E[\sin(z U)\sin(w V_n)]
           =K_n H_f(z) H_g(w)+O(K_n k^{-\eta}),\\
   C_n&=\operatorname{Cov}(\cos(zU),\cos(w V_n))
           =O(K_n^2 k^{-\eta}).                                  \tag{4}
 \end{aligned}
$$
第一行是[t13v 两窗展开 (1)][remote]取格极限前的式子。具体地，各读数在半径 $n/5$ 的分隔面上的条件期望，奇项按[有号投影 (1)][signed]为 $\ell$ 乘中心自旋条件均值，加 $O(\sqrt{K_n} k^{-\eta})$ 乘一次绝对矩。两个主项的配对回复真实二点。偶中心化项由[多盒稿 (1)–(3)][addition]证明中的 $\|V_i\|_\infty\le C P$，有 $O(K_n k^{-\eta})$ 乘一次绝对矩，故相乘得第二行。两端一次绝对矩由 Wick 及 $y_{s,f},y_{s,g}$ 在正紧区间一致控制。实虚部分别应用即可。

令 $\delta B_n=B_n-B_{n+1}$，其它序列同样。则在相同复紧集上，
$$
 \begin{aligned}
      \delta B_n&=(\delta K_n) H_f H_g+O(K_n k^{-\eta}/n),\\
      \delta C_n&= O(K_n^2 k^{-\eta}/n).
 \end{aligned}                                                     \tag{5}
$$
说明单格因子。沿 $e_1$ 用无限体积的平稳格层条件期望算子 $P$，它是自伴的正半定压缩。这里可以直接采用平面 Markov 性及跨半格反射正性，也可先在[有限横截面圆柱][layer]证明下段的谱不等式，再对固定读数和固定 $s,n$ 取横截面耗尽。后一路线只在极限后使用 (4)。圆柱转移的正半定性由两站核 $e^{\beta\sigma\tau}$ 的正半定性、张量积和正对角共轭给出。

具体地，任取两份支撑半径不超过 $m=\lceil C_{f,g}s\rceil$ 的中心化读数，包含上面的奇因子和中心化偶因子。按两侧最靠近对方的包围层条件化后，相关为
$$
               \langle a,P^{n-2m} b\rangle ,
$$
第一读数在取条件前适当共轭，$a,b$ 与 $n$ 无关。取 $l=\lfloor n/5\rfloor$。二阶前差的模至多
$$
         C n^{-2}\|P^l a\|_2\|P^l b\|_2 ,
$$
因为 $\sup_{0\le x\le1}(1-x)^2x^{n-2m-2l}\le C n^{-2}$。两范数的平方正是各读数与其共轭镜像隔开两层间距 $2l$ 的协方差。极限后由 (4) 同一估计，奇时每个平方为 $O(K_n)$，偶时为 $O(K_n^2 k^{-\eta})$。一次差的谱估计同理，改用 $C/n$，直接给 (5) 第二行。每个固定 $s$ 也可对两枚单站自旋使用二次差估计，得 $|\delta^2 K_n|\le C K_n/n^2$。

因此 $R_n=B_n-K_n H_f H_g$ 满足 $|\delta^2R_n|\le C K_n/n^2$。取 $l'=\lfloor n k^{-\eta/2}\rfloor$，可预先令 (4) 中的 $\eta<1$。把一次差与 $l'$ 步平均差比较得
$$
    |\delta R_n|\le C K_n(k^{-\eta}/l'+l'/n^2)
                       \le C K_n k^{-\eta/2}/n .
$$
改记指数即得 (5)。直接差分 (4) 的两个余量绝对值本不能给出这一点。

## 首根与正窗矩形

由[首根稿][simple]、[远端严格 Rayleigh][far]及[磁荷传递][charge]，
$$
                   H_f(z)\ge c z\qquad(0\le z\le1),               \tag{6}
$$
$g$ 同样。确实沿任意格宽子列再取一条切线，极限 $M$ 在首根前严格正，$H/M$ 自零严格增，在第一根分子严格正，零处斜率也严格正。沿列整函数及导数收敛，因此 (6) 对全部充分大的实格宽一致。

由于 $M_n=M_f M_g+C_n-B_n$，(5) 的两个误差均在任一轴为零，在略大的复双圆盘使用 Cauchy 估计即可补因子 $|zw|$。用 (3)、(6) 得 (2)，且差至少为 $c zw K_n/n$。对 $p,q>0$，近窗之和的首根至多 $1/\max(p,q)$，由正角单调性或由 (4)、(6) 在先触及单窗根时读出 $M_n<0$。故从零到近窗首根，远窗特征函数均严格正。这给所述严格推迟。

## 所有次数上的正主项

记 $J_f=H_f/M_f$。有常数 $c,C>0$ 使
$$
            c\le [z^{2a+1}]J_f(z)\le C\qquad(a\ge0) .             \tag{7}
$$
为证，先取 $R>1$ 充分靠近一，$M_f$ 在 $|z|\le R$ 内只有 $\pm1$ 两枚简单零点，且 $M_f/(1-z^2)$ 在此闭盘的模统一远离零。这用[单根间隙 (1)][simple]、Lee–Yang 和切线紧性。$H_f(1)$ 及 $-M_f'(1)$ 一致落于正紧区间。减去 $2p_f z/(1-z^2)$，$p_f=-H_f(1)/M_f'(1)$，余函数在该圆上一致有界且内部解析。故全部充分高的奇系数为 $2p_f+O(R^{-2a-1})$。剩余有限个阶沿任意切线的极限均严格正。确实极限 $J_f$ 是[相位稿 (4)–(5)][phase]的上半平面 Pick 函数。实轴原点附近解析，正负一处各有质量 $p_f$ 的极点。Herglotz 表示给每枚奇系数至少 $2p_f$，因为实轴测度在 $(-1,1)$ 无质量，余下测度贡献非负，线性项也非负。紧性得 (7)。对 $g$ 同样。

令
$$
 A_n=1-\frac{M_n}{M_f M_g}=O_n+E_n,
       \qquad O_n=\frac{B_n}{M_f M_g},\qquad E_n=-\frac{C_n}{M_f M_g}.
$$
$O_n$ 只有奇奇项，$E_n$ 只有正偶正偶项。这里“正偶”只指次数，系数可带号。对 (4)–(5) 各误差同除以 $M_f M_g$，所得**每一个系数**均由原误差量级统一控制。事实上先乘掉 $1/[(1-z^2)(1-w^2)]$ 两个极点因子，余下解析函数在半径 $R$ 双圆盘上的上界是原误差的常数倍，其系数绝对和也有相同上界。再乘回这两个几何级数即可。

故对所有正奇 $a,b$ 和充分大 $k$，
$$
 [z^a w^b]O_n\asymp K_n,\qquad
 [z^a w^b]\delta O_n\asymp K_n/n .                                 \tag{8}
$$
对所有正偶 $a,b$，$E_n,\delta E_n$ 相应系数绝对值各至多 $C K_n^2 k^{-\eta}$、$C K_n^2 k^{-\eta}/n$。

## 消去偶数次误差

对 $0\le t\le1$ 写 $O=O_{n+1}+t\delta O_n$，$E=E_{n+1}+t\delta E_n$。逐项比较形式幂级数。由 (8)，$O^2$ 的正偶正偶系数至少为 $c a b K_n^2$，$O\,\delta O_n$ 的相应系数至少为 $c a b K_n^2/n$，因为每边有 $a/2,b/2$ 种奇数拆分。故 $k$ 充分大时
$$
                  O^2/4+E\succeq0,\qquad
                  O\,\delta O_n/2+\delta E_n\succeq0.
$$
于是
$$
 \frac{\delta O_n+\delta E_n}{1-O-E}
 =\left(\frac{\delta O_n}{1-O/2}
       +\frac{O\,\delta O_n/2+\delta E_n}{(1-O/2)^2}\right)
   \sum_{j\ge0}\left(\frac{O^2/4+E}{(1-O/2)^2}\right)^j .
$$
右边逐项非负，仅第一项便给 (1) 的两种下盖。左边沿 $t$ 从零积到一正是 $\log M_{n+1}-\log M_n$，证明完成。

目前需要 $n/s$ 大于固定常数。任意相邻大片向外拉一层的全阶序和各自方差定标后的比较均未由此得到。

[power]: ../../20261211-tangent-uniqueness/transport/local.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[addition]: ../../20261211-scale-rigidity/response/addition.md
[layer]: ../../20261211-c4-01-dilation-order/gauge/layer.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[far]: ../../20261211-scale-rigidity/zero/remote.md
[remote]: ../../20261211-ising-kac-fold/extremal/remote.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md

# 一个有限角步长的上界

下文的半阶图前提可按[算子线稿 (1)–(2)](domain.md#一份共同条件)放宽到任意固定的低于一阶的角图。

Lacia，ising-c2-08。采用[负向角波](witness.md)、[角中心短窗](window.md)以及[联络在乘积上的一致上盖](../charge/decay.md)的候选前提。与这些稿相同，只整体假设 $C:\mathcal V\to\mathcal N$ 有连续的对称算子代表，$\mathcal V=\operatorname{Dom}\sqrt{1+A}$。本页在角参数上只需一列步长，不必控制无穷小交换子，也不要求角群对整个角图有界。

## 步长与必要增长

记 $\bar C$ 为上述对称算子的闭包。以下的 $W_t$，$t>0$，可任选一种。

* 不要求自伴时取
$$
      W_t=(I+it\bar C)^{-1}
                          \mathbf1_{\operatorname{Ran}(I+it\bar C)} .
$$
这里右侧投影到闭值域，逆在该值域上取。由 $\|(I+it\bar C)u\|^2=\|u\|^2+t^2\|\bar C u\|^2$，值域闭，$W_t$ 为收缩。
* 若 $C_0$ 为任一自伴扩张，也可取 $W_t=e^{-itC_0}$。无需两种定义同时满足下述上盖。

在 $\operatorname{Dom}\bar C$ 上有
$$
   \|(W_t-I)u\|\le t\|\bar C u\|,\qquad
   \left\|\frac{W_t-I}{t}u+i\bar C u\right\|
                      \le 2\|\bar C u-q\|+t\|\bar C q\|              \tag{1}
$$
对每个 $q\in\operatorname{Dom}\bar C$。第一种情形用 $(W_t-I)u/t=-i W_t\bar C u$，第二种用 $e^{-is C_0}$ 从零到 $t$ 的平均代替右边的 $W_t$。

令 $d_n(Y)$ 为下式中的 $d\ge0$ 对所有可用的 $t\in(0,1/n)$ 和所有含 $\sigma_{[-n,n]}Y$ 的中心开集 $G\subset S$ 的下确界，空集为无穷。要求对每个支在 $G$ 的 $u\in\operatorname{Dom} A$ 有
$$
 \boxed{\qquad
  W_t u\in\mathcal V,\qquad
    A[W_tu]-A[u]\le t\left(n^{-1}A[u]+d(\|u\|^2+\|Cu\|^2)\right).
       \qquad}                                                     \tag{2}
$$
则在所选非固定直积分上，对 $m$ 几乎处处的 $X$，
$$
   \boxed{\qquad
      \exists n,\ c>0,\ s_0<\infty,\qquad
                 d_n(\sigma_sX)\ge c e^{2s}\quad(s\ge s_0).
        \qquad}                                                    \tag{3}
$$
$W_t$ 不需要保持中心支撑。角支撑条件只加在输入上。

一个特别的排除条件是存在 $t_j\downarrow0,\ \epsilon_j\downarrow0$ 及任意逐项有限的 $c_j$，使全局
$$
    W_{t_j}u\in\mathcal V,\qquad
    A[W_{t_j}u]-A[u]\le t_j\epsilon_j A[u]+c_j(\|u\|^2+\|Cu\|^2)
                           \qquad(u\in\operatorname{Dom} A).        \tag{4}
$$
确实对每个 $n$ 先固定一枚 $t_j<1/n,\ \epsilon_j<1/n$，则 $d_n\le c_j/t_j$，与 (3) 矛盾。$c_j$ 随 $j$ 可以无控制地增长。这份条件未从物理网证明。

## 联络像的一致逼近

用[二阶导数稿 (4)](witness.md#二阶导数的代价)的 $z_R=b^2 y_R$，两簇各含一次光向微分。$P_+=\mathbf1_{\{\Lambda>0\}}$。把 $\bar C,W_t$ 作用于正长度部分，按角变量逐点作用，带外部重数。下文只取可数个 $R=e^j$。对每个 $\varepsilon>0$，存在正长度波 $q_R$ 及非负的 $e_\varepsilon,f_\varepsilon\in L^2(m)$，使
$$
 \begin{gathered}
   \|e_\varepsilon\|_m<\varepsilon,\qquad
       \|(P_+ C_{\rm phys}z_R-q_R)_X\|\le e_\varepsilon(X),\\
   q_R\in\operatorname{Dom}\bar C,\qquad
       \|(q_R)_X\|+\|(\bar Cq_R)_X\|\le f_\varepsilon(X)
                                           \quad(m\text{ 几乎处处}).
 \end{gathered}                                                      \tag{5}
$$
两个上盖对全部 $R$ 共同有效。这里 $(\bar Cq_R)_X$ 是整体求导后按物理中心读取。

为证明 (5)，把 $z_R$ 的平移多项式按 Leibniz 展开。由[乘积公式 (2)](../charge/product.md#几何伸缩与联络)，每一项的 $C_{\rm phys}$ 像由以下两种波组成，
$$
               X_1 V_R w_2,\qquad
                           \tau_R(X_2') w_1 .
$$
$x_i=X_i\Omega$，$w_i=C_{\rm phys}x_i$，$X_2'\Omega=x_2$ 为有界对楔代表。各 $X_i$ 仍含一份 $\partial_b$。$w_i$ 为居中偶部分的底空间向量，由[单簇识别 (10)](../charge/decay.md#物理联络确为底空间向量)，并因 $a,Q$ 杀死逐纤维真空、几何伸缩保持真空子空间而居中。

在整份二次范数中将 $w_i$ 分别逼近成同楔单簇 $Y_i\Omega$，允许有限和。仍取紧中心支撑、尺度和 Poincaré 光滑、含一次 $\partial_b$，第二簇再作推进高斯。此族的稠密性由[单侧稿的末节](../charge/side.md#从总光向导数取回单簇)给出，或由楔循环性、真空外无 $b=0$ 谱、向内平移平均及近似单位得到。逼近在每个固定 $\varepsilon$ 下作一次，所有窗先于 $R$ 固定。第一种波变为 $X_1\tau_R(Y_2)\Omega$，第二种因 $Y_1$ 与 $\tau_R(X_2')$ 对易而变为 $Y_1\tau_R(X_2)\Omega$。误差的逐中心范数由固定的 $\|X_1\|,\|X_2'\|$ 上盖乘单簇逐中心误差，再对有限项求和。移到 $P_+$ 后只会减小，由此得到 $e_\varepsilon$。

这些近似乘积在 $P_+$ 后构成 $q_R$。说明其 $\bar C$ 域。若 $y$ 为这样的任一乘积，先取 $b y$，由[联络上盖 (6)、(10)](../charge/decay.md#不带逆长度的角图)，$P_+ b y$ 在角图且 $C P_+ b y=P_+ C_{\rm phys} b y$。又有 $C_{\rm phys} b y=b C_{\rm phys}y$，因为 $Q,a,D_{\rm geom}$ 与 $b$ 强对易，两侧的底空间向量已由该稿 (2) 给出，等式可先在正紧 $b$ 带核验。除以带上的 $b$，再穷尽正 $b$ 带，由闭性即有
$$
                   \bar C P_+ y=P_+ C_{\rm phys}y .
$$
$P_+$ 已去掉真空。对这些新乘积再使用同一乘积公式，其逐中心范数和导数范数有共同的平方可积上盖，如[短窗稿 (5)](window.md#整条长度轴上的一阶配对)，即得 $f_\varepsilon$。还可取一个与 $R$ 无关的 $f_0\in L^2(m)$ 控制 $P_+ z_R,P_+ C_{\rm phys} z_R$ 的逐中心范数。本段的逼近只在原始单簇的底空间进行，不曾假定其 $C_{\rm phys}$ 像还可再求一次联络导数。

## 不同中心允许不同步长

取[二阶求和稿 (6)–(7)](witness.md#选择窗的两阶求和)的实光滑权 $h_{j,l}$，保留平方根处的小正则参数。每个 $j,l$ 可选不同的 $t_{j,l}\in(0,\tau)$。设
$$
    v_{j,l}=\lambda^{-1/2}\eta(\Lambda/R) h_{j,l}z_R,
                   \qquad
    S_t u=\frac{W_t-I}{t}u+i\bar C u .
$$
这里 $\eta$ 支在 $[\delta/2,2N]$，如[短窗稿 (6)–(7)](window.md#中长度截断)。则有
$$
     \boxed{\qquad
         \lim_{\tau\downarrow0}
           \sup\sum_{j,l}R^2\|S_{t_{j,l}} v_{j,l}\|_{L^2(dx)}^2=0 .
           \qquad}                                                 \tag{6}
$$
上确界允许任意这类步长、任意首个整数、任意不交的 Borel 分割及任意平方根正则参数。原测试、$g,\varphi,\delta,N$ 固定。

确实，对 $h=h_{j,l}$，有
$$
       \bar C P_+(h z_R)=h P_+ C_{\rm phys}z_R-i\dot h P_+ z_R .
$$
这是几何导数及 $[C_{\rm phys},h]=-i\dot h$，也可将 $h$ 先放进第一簇。对 $q_R$ 同理。故 (1) 用于 $P_+(h z_R)$ 时，取比较向量 $h q_R-i\dot h P_+ z_R$，得到
$$
 \begin{aligned}
    \|S_t P_+(h z_R)\|
       \le\ 2\|h e_\varepsilon\|_m
         +c t\left(
           \|h f_\varepsilon\|_m
           +\|\dot h(f_\varepsilon+f_0)\|_m
           +\|\ddot h f_0\|_m\right).
 \end{aligned}
$$
由于 $W_t$ 与长度乘子对易，换成 $v_{j,l}$ 的 $dx$ 范数后右边只需乘 $2/(\delta R)$。由先分割后磨光的逐点导数平方和界，
$$
        \sum_{j,l}|\partial_\sigma^a h_{j,l}|^2
                \le C_\varphi\sum_{b=0}^a|\partial_\sigma^b g|^2,
                      \qquad a=0,1,2 .
$$
于是 (6) 中的和至多 $C_{\delta,g}\varepsilon^2+C_{\delta,g,\varepsilon}\tau^2$。先送 $\tau$ 再送 $\varepsilon$ 即得。这里没有将逐向量强连续性误作对所有双簇或所有中心权的一致强连续性。

## 从负时间的增量读出符号

$d_n$ 上半连续，因它是各个步长及见证开集上盖的下确界。定义流不变集
$$
           E=\bigcap_n\{X:\liminf_{s\to\infty}
                              e^{-2s}d_n(\sigma_s X)=0\} .
$$
如[短窗选择](window.md#先选时刻再磨光)，固定 $\delta,N$ 后取足够大的 $n$，整数 $j$ 的好中心集用 $d_{n+1}(Y)<e^{2j}/n$。可数覆盖中的每份见证，除开集外再选择一枚符合 (2) 的 $t=t_{j,l}<1/n$。分割、磨光和余量均不变。于是 $v=v_{j,l}$ 的角中心支在该开集，并由[二阶导数稿 (5)](witness.md#二阶导数的代价)有 $v\in L^2(dx;\operatorname{Dom}A)$。

非负性给
$$
     2\Re\langle A v,(W_t-I)v\rangle\le A[W_t v]-A[v] .
$$
采用 (2)，除以正 $t$，有
$$
     -\int K[v(x)]\,dx
       \le n^{-1}\int A[v(x)]\,dx+
                \frac{R^2}{n}\big(\|v\|^2+\|Cv\|^2\big)
                       +2\|A v\|\|S_t v\| .
$$
前两项由[短窗稿 (7)](window.md#中长度截断)受 $C_{\delta,N} B(h)/n$ 控制。最后一项对所有 $j,l$ 的和趋零，因 (6) 及
$$
       \sum_{j,l} R^{-2}\|A v_{j,l}\|^2\le C_{\delta,N,\varphi} B_2(g)
$$
可用 Cauchy。由短窗稿 (6) 恢复整份压力，按[角波稿末节](witness.md#排除一列坏尺度)的顺序先去正则参数，再送首个整数到无穷，后送 $n\to\infty$，最后去掉 $\delta,N$。在 $E$ 上得到每个有限和的同楔双簇压力极限非正，单簇压力符号及单侧排除给 $m(E)=0$。这就是 (3)。

若有自伴实现且群在角图中强连续，也可将 (4) 换成正时间的下界
$$
       A[e^{it_j C_0}u]-A[u]\ge
              -t_j\epsilon_j A[u]-c_j(\|u\|^2+\|Cu\|^2)
                               \quad(u\in\mathcal V).
$$
取 $u=e^{-it_j C_0}v$，将含 $A[e^{-it_j C_0}v]$ 的项移到左侧，除以 $1-t_j\epsilon_j$ 即得 (4)。这一换向需要所用域不变。负时间形式 (2) 自身没有这个额外要求。

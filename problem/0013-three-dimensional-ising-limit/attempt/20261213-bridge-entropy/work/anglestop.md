# 高角能量的单向变化与一档取等

## 1　结论

沿用[高角稿](clocksolve.md)、[整数半径稿](clockray.md)及其候选输入，另用 t16w [中点上盖 (3)–(6)][upper]和[纯幂选定单条切线][select]。本页也是条件候选。固定任意一条实际磁切线 $X$，内质量记为 $M$，真长度为 $\Lambda$，$J$ 是单磁嵌入。取
$$
 v_x=J e^{-M^2/(2x)},\quad Z(x)=\|v_x\|^2,\qquad
 q(x)=\partial_{\log x}\log Z(x),\qquad x>0.
$$
质量函数在嵌入前取 $L^2(\rho_X)$ 的含义。记
$$
 H_x=M^2/x+x\Lambda^2,\qquad
 e(x)=\frac{\langle v_x,H_xv_x\rangle}{Z(x)}=2q(x)+d_X(x).
$$
$d_X$ 是高角稿 (6) 中的平均差。因此 $1+e(x)$ 是扣除 $2n$ 后的高角能量极限，取平均的方式见该稿。特别 $1+e(1)$ 是只取整数半径 $j$ 与平方角 $j^2$ 的极限平均。

对每个**固定**比较参数 $\delta>0$，定义
$$
  L_\delta(x)=2\delta-e(x)
      +\frac1\pi\int_{\mathbb R}
       \left[(1+u^2)^{-\delta}\frac{Z(x(1+u^2))}{Z(x)}-1\right]
                                                  \frac{du}{u^2}.
                                                                    \tag{1}
$$
读数只需高角能量与磁二点。新的结论如下。

* $L_\delta(x)\ge0$。**只在一个 $x$ 上等于零**，整条磁切线就有维数 $1/2+\delta$ 的尺度律。这个结论不必先对 $x$ 作 Laplace 平均。
* $x^{-1-2\delta}Z(x)L_\delta(x)$ 随 $x$ 增大严格下降，除非上述取等。下降量含有 $H_x$ 对磁高斯波的**全向量平方**，不是把输出重新压到单磁。具体等式见 (6)。
* 在每条非固定切线的**任意有限尺度段**，都可把随位置变化的 $q$ 门槛换成整段的单个磁指数，而且有严格亏损，见第 5 节。

第二项含一个显式的定标因子，它妨碍直接排除回返。第 6 节说明不能把这一步当成 C 的证明。

## 2　用同一份真长度谱改变磁高斯参数

记 $a=1/(2x)$，$F_a(M)=e^{-aM^2}$，$P_T=\mathbf1_{\{\Lambda^2\le T\}}$。沿用[中点上盖][upper]的
$$
 h_a(s)=\frac{s^{\delta-1}e^{-s/(4a)}}{(4a)^\delta\Gamma(\delta)},
 \quad j_\delta(z)={}_0F_1(\delta;-z^2/4),
 \quad G_a(T)=\int_T^\infty h_a(s)j_\delta(M\sqrt{s})\,ds .
$$
各式均只用 $\delta>0$。定义向量差
$$
 D_a(T)=JG_a(T)-(1-P_T)JF_a=P_T JG_a(T),\qquad
 R(a)=\int_0^\infty\|D_a(T)\|^2\,dT .
$$
第二个等号及平方可积性正是该稿 (4)–(5)，对几乎处处 $T$ 成立。由该稿 (6)，取其 $t=2a=1/x$，直接有
$$
                         L_\delta(x)=xR(a)/Z(x).                   \tag{2}
$$
以下的关键是，改变 $a$ 时，$D_a$ 满足闭合的向量等式。

任取 $0<b<a$，置 $\tau=1/(4b)-1/(4a)>0$。则
$$
 \boxed{\quad
  (b/a)^\delta D_b(T)=
 e^{-\tau T}D_a(T)-\tau P_T\int_T^\infty e^{-\tau s}D_a(s)\,ds .
 \quad}                                                            \tag{3}
$$
确实，对 $G_b$ 以 $h_b/h_a=(a/b)^\delta e^{-\tau s}$ 分部积分，得到
$$
 (b/a)^\delta G_b(T)=e^{-\tau T}G_a(T)-\tau\int_T^\infty e^{-\tau s}G_a(s)\,ds .
$$
可以逐质量作，再由 $G_a\in L^2(dT\,d\rho_X)$ 及指数因子识别向量积分。作用 $P_T J$ 时，对 $s\ge T$ 有 $P_T JG_a(s)=P_T D_a(s)$。第二项的投影一般不能撤掉，它在求平方范数的一阶导数时才可通过另一槽消去。

由 (3)，对每个正 $b$，选定更大的 $a$，$D_b$ 在 $T$ 的大端有指数平方尾。事实上
$\|\int_T^\infty e^{-\tau s}D_a(s)ds\| \le (2\tau)^{-1/2}e^{-\tau T}\sqrt{R(a)}$。
$G_b$ 也有同样的尾。因而在每个 $b$ 正紧段，取更大的共同 $a$ 并对 (3) 求导，所有固定阶导数在 $L^2(dT)$ 以及加任意固定次多项式权后都存在。对 $G_b$ 同理。还可取参数的共同小复邻域，得到实解析性。

## 3　精确平方耗散

令 $\sigma=1/(4a)$，$U_\sigma=a^\delta D_a$。在 (3) 中使 $\tau\downarrow0$，由上节的尾界在二次空间得到
$$
        -\partial_\sigma U_\sigma(T)
           = T U_\sigma(T)+P_T\int_T^\infty U_\sigma(s)\,ds .
$$
同 $U_\sigma(T)$ 配对时第一槽已在 $P_T$ 中，第二项的投影可撤。取两倍实部并积分，两个半三角形合成整份平方，故
$$
 \boxed{\quad
 -\frac{d}{d\sigma}\big(a^{2\delta}R(a)\big)
    =a^{2\delta}\left(
       2\int_0^\infty T\|D_a(T)\|^2dT+
       \left\|\int_0^\infty D_a(T)dT\right\|^2\right).
 \quad}                                                            \tag{4}
$$
这个等式还给出 $R(b)\le (a/b)^{2\delta}R(a)$。

识别第二个平方。按上节，$G_a,D_a$ 都在 $T$ 上绝对可积为向量，局部用二次范数即可。因此 $(1-P_T)JF_a$ 也绝对可积。由谱定理，$v_x\in\operatorname{Dom}\Lambda^2$ 且其尾投影的积分为 $\Lambda^2v_x$。对 $G_a$ 的积分，先在紧质量段上逐点计算，用[中点上盖 (3)][upper]中 $B_a(p,M)$ 在 $p=0$ 的导数，即得
$$
   \int_0^\infty G_a(T)\,dT
        =(4a\delta-4a^2 M^2)F_a .
$$
因 $v_x$ 也在 $M^2$ 的域中，得到
$$
           \int_0^\infty D_a(T)\,dT
                     =x^{-1}(2\delta-H_x)v_x .                     \tag{5}
$$
不是只对 $v_x$ 测试这份等式。由上述积分，这一步也给出 $x\mapsto\Lambda^2v_x$ 的实解析性。

用 $\sigma=x/2$ 和 (2) 换回原坐标，(4) 成为
$$
 \boxed{\begin{aligned}
   \partial_{\log x} L_\delta(x)
      ={}&(1+2\delta-q(x))L_\delta(x)\\
        &-\frac{x^2}{Z(x)}
             \int_0^\infty T\|D_a(T)\|^2\,dT
          -\frac{\|(H_x-2\delta)v_x\|^2}{2Z(x)} .
 \end{aligned}}                                                    \tag{6}
$$
最后一项恰为 $(e(x)-2\delta)^2/2$ 加归一波中 $H_x$ 的方差之半。尤其当 $R(a)>0$ 时，第一份负项已经严格小于零。

## 4　一档取等

若 $L_\delta(x_0)=0$，则 $R(1/(2x_0))=0$，故由 (3) 对所有 $0<a<1/(2x_0)$ 有 $D_a=0$。由上节解析性亦可推出每个 $a>0$ 都如此。于是
$$
    P_{>T} JF_a=JG_a(T),\qquad P_{>T}=1-P_T .
$$
以下给出直接接入取等论证的方法。由 (5)，对所有 $a>0$ 有
$$
        \Lambda^2 JF_a=J(4a\delta-4a^2M^2)F_a .
$$
用 $JF_b$ 配对并互换 $a,b$，由对称性得到
$\delta H(t)+tH'(t)=0$，这里 $H(t)=\int e^{-tm^2}\,d\rho_X(m)$，$t=a+b$。故 $H(t)=C t^{-\delta}$。由 Laplace 唯一性，$d\rho_X$ 为 $m^{2\delta-1}dm$ 的正常数倍，磁二点为维数 $1/2+\delta$ 的幂。将该式代回双槽配对，再按[上盖稿最后一段][upper]以偶 Hermite 展开推广，得 $\|\Lambda J f\|^2=\int|f'|^2d\rho_X$ 对全部偶 Schwartz 测试成立。接[单条选定][select]，得到整场的尺度律。

反过来，有该维数的尺度律时，$Z(x)=C x^\delta$ 且 $d_X\equiv0$，所以 (1) 给 $L_\delta\equiv0$。这也证明非固定切线的损失在**每一档、每个比较参数**都严格正。

## 5　有限段内的一个共同磁指数

以下 $s=\log x$ 向紫外增加。设
$$
  k(u)=\frac{2}{\pi\sqrt{e^u-1}},\qquad
  F_\delta(s)=e^{-\delta s} Z(e^s),\qquad
  B_\delta(s)=\int_0^\infty k(u) F_\delta(s+u)\,du,\qquad
  w_\delta(s)=F_\delta(s)/B_\delta(s).
$$
这里 $B_\delta(s)$ 是标量，和半径下标的时钟算子无关。$k$ 积分为二。在 $\delta$ 的任意正紧段上 $w_\delta$ 有共同正上下界。由[上盖稿][upper]所用的磁质量滑动界，
$$
    c e^{\eta_-u}\le Z(e^{s+u})/Z(e^s)\le C e^{\eta_+u}
             \qquad (u\ge0),\qquad 0<\eta_-\le\eta_+<1/4.
$$
这也可直接由 $Z(x)\asymp x^{-1/2}K_X(1/\sqrt x)$ 与磁滑动幂得到。后者两侧比较用质量 Laplace 表示，在 $m/\sqrt x$ 大端皆可一致舍去。对高斯一侧的下盖，先将线性指数积分截在固定大倍的 $\sqrt x$ 内，再作比较。$q$ 有统一上盖，由质量积分对 $x$ 加倍即可。

将 (1) 中积分变量换成 $l=\log(1+u^2)$，得到核 $-k'(l)$。沿 $[0,l]$ 写一阶差，交换积分，得
$$
 \boxed{\quad
       \partial_s\log B_\delta(s)
          = w_\delta(s)\,[e(\exp s)-2\delta+L_\delta(e^s)] .
       \quad}                                                       \tag{7}
$$
近零的导数有界，大端的换序由上述滑动界保证。

任取有限段 $[s_0,s_1]$。只用二点选一枚 $\delta>0$，使
$$
                        B_\delta(s_1)=B_\delta(s_0).
$$
总有这样的选择。在 $\delta=0$，$Z$ 严格递增，左边较大。$\delta\to\infty$ 时，端点比由 $C_{s_0,s_1}e^{-\delta(s_1-s_0)}$ 控制。任一根都可用。在长为 $T$ 的充分长段，所有根都在共同正紧段内。事实上两端的 $Z$ 比值介于 $ce^{\eta_- T}$ 与 $Ce^{\eta_+ T}$ 之间，积分内作同一比较即可。由 $w_\delta$ 上下界又得
$$
     \delta=\frac{\log Z(e^{s_1})-\log Z(e^{s_0})}{T}+O(1/T).
$$
若两端归一切线在紧切线集中的距离趋零，最后的误差可改成 $o(1/T)$，因为 $B_\delta/F_\delta$ 只读当前归一切线，关于切线和紧段内的 $\delta$ 连续。连续性由二点的局部收敛给出，具体先用质量 Laplace 唯一性及高斯尾传 $Z$ 的比值，再以滑动上盖传 $u$ 积分。

在任何非固定切线上，(7) 于是给出
$$
 \boxed{\quad
   \int_{s_0}^{s_1} w_\delta(s)\,[e(\exp s)-2\delta]\,ds
     =-\int_{s_0}^{s_1} w_\delta(s)L_\delta(e^s)\,ds<0 .
 \quad}                                                            \tag{8}
$$
故在同一段内的某个开区间，扣去 $2n$ 后的极限高角能量严格低于 $1+2\delta$。由[高角稿 (6)](clocksolve.md)，这一段里有可用固定正差和正比例检出的实际高角试波。若固定 $s_0$、$s_1\to+\infty$，(8) 右侧与零至少有固定正距，取开头单位段并用 $\delta$ 的紧性即可。这里指未除段长的积分。

特别地，若 $X$ 为非固定周期切线，令 $T$ 是 $s$ 变量的周期，$\Delta_*$ 是实际二点在该周期的伸缩维数。此时 $Z(e^{s+T})=e^{(\Delta_*-1/2)T} Z(e^s)$，根恰为 $\Delta_*-1/2$。所以在这个周期内，某条切线上扣去 $2n$ 后的实际试波极限严格小于 $2\Delta_*$。即使二点带对数周期因子，比较门槛仍可取真正的周期磁指数。

## 6　困难的方向

(4) 确实是一个严格单向的式子。但把真长度和磁场一同换回当前单位以后，出现 (6) 第一行。举例说，有幂律的固定场若比较维数取错，$L_\delta$ 是严格正的常数，(6) 的正负项恰相抵。不能只靠丢掉平方项就让真实归一流停止。

(8) 则显示反例必须在任意指定的尺度段内，留下比该段单个磁指数更低的高角能量。若能由原模型的正性或层传递给出反向的段平均不等式，就能排除所有非固定切线。当前的 $B_r\ge 2n+1$ 只够付常数一，未付掉这段的 $2\delta$。C 仍未解决。

[upper]: ../../20261211-conformal-locality/escape/length/upper.md
[select]: ../../20261211-conformal-locality/light/selection.md


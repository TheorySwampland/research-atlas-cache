# 两个非负窗的热迹增量和全正硬钉

`ising-c4-01` · Lacia。取有限零场铁磁 Ising 图、临界自由原格的有限支撑窗或任一实际磁切线。使用[热迹稿 (1)](heat.md)与 t13t [正实强度的完全单调性][delete]，临界全格和切线的输入保留原有候选状态。正窗允许重合，零窗的 $T,\Theta$ 定为零。此处重根计重，故连通性不必要求。正零点 $y_n$ 的记号只数正半轴。

## 压力的混合差

对任意非负窗 $f,g$ 记
$$
 \begin{aligned}
 P_f(v)&=\log E e^{\sqrt v X(f)},\qquad
 \Delta(v)=P_{f+g}(v)-P_f(v)-P_g(v),\\
 B(x)&=\Theta_{f+g}(x)-\Theta_f(x)-\Theta_g(x),\qquad
 I(x)=T_{f+g}(x)-T_f(x)-T_g(x).
 \end{aligned}
$$
切线窗可取 Schwartz，亦允许有界紧支非负的体窗，后者用有界支撑、统一振幅的平滑逼近。则
$$
 \boxed{\quad
      B(x)\ge0,\qquad I(x)=\int_x^\infty B(s)\,\frac{ds}s,\qquad
      \Delta(v)=\int_0^\infty(1-e^{-vs})B(s)\,\frac{ds}s .
 \quad}                                                             \tag{1}
$$
即 $\Theta$ 超可加，$T$ 的超可加差随热参数 $x$ 单调非增。特别地
$$
      I(0+)=\Delta(+\infty),\qquad
      \int_0^\infty I(x)\,dx=\int_0^\infty B(x)\,dx=G(f,g).
                                                                    \tag{2}
$$
第一式允许无穷。第二式的 $G$ 为零场二点。若 $G(f,g)>0$，则 $I$ 在整条正半轴严格递减，处处为正。$B$ 实解析，(2) 排除它在任一开区间恒零。

**证明。** 写 $\Gamma_u(f,g)$ 为在实场 $u$ 下两窗协方差。由实场磁化差的线段积分，
$$
  2\Delta'(v)=\int_0^1\left[
     \Gamma_{\sqrt v(f+t g)}(f,g)+
     \Gamma_{\sqrt v(g+t f)}(f,g)\right]dt.
                                                                    \tag{3}
$$
每一项对 $v$ 完全单调。有限图上由[双流删图式 (2)][delete]及同稿末节的删图压差得出。原格和切线按导数传递，或先传任意正步长下的交替差分，最后在光滑点恢复导数。另一方面 $P_f'(v)=\sum_n(v+y_n^2)^{-1}$，由整函数的偶乘积得到。故 $\Delta'$ 是可积密度 $B(x)$ 的 Laplace 变换，按[热迹稿的初等反演正性](heat.md#同一条轴上的严格估计)得 $B\ge0$。对 $v$ 积分并用 $-xT'_f(x)=\Theta_f(x)$ 即证 (1)，再由单调收敛与 $\Delta'(0)=G(f,g)$ 得 (2)。传切线的固定热参数读数时，每个有界方差族均有 $y_n^2\ge2n/V$。对尖窗用二点核、Wick 和平滑逼近传递，正场指数矩的阶数上盖也由固定的大光滑非负包络给出。无需假定尖窗上的每个根单纯。

## 固定参数的超模性

对任意非负的第三窗 $p$，有
$$
           T_{p+f+g}(x)-T_{p+f}(x)-T_{p+g}(x)+T_p(x)\ge0 .         \tag{4}
$$
事实上对应的压力混合差除以 $v$，恰为
$$
                   \int_0^1\!\!\int_0^1
                         \Gamma_{\sqrt v(p+t f+u g)}(f,g)\,dt\,du .
$$
用完全单调性和[热迹稿 (1)](heat.md)反演即得。在 $p=0$ 用 (3) 的好处是给出更强的 $B\ge0$。未要求三窗下 $\Theta$ 的同一混合差非负。由 (4)，$I(x)$ 对 $f$ 和 $g$ 各自非减，$T$ 沿任意非负方向为凸函数。

## 改键的符号

在同一张有限图增强任意键，$\Theta_f(x)$ 非减。记强图减弱图的差为 $\delta$。则
$$
       \delta\Theta_f(x)\ge0,\qquad
       \delta T_f(x)=\int_x^\infty\delta\Theta_f(s)\,\frac{ds}s
                      \le \delta\log\Pr(W_f),
       \qquad W_f=\{\sigma_i=+1\text{ 于 } f_i>0\}.                \tag{5}
$$
事实上 $\delta P_f(v)$ 是删键的归一配分压差。逐键恢复时，其键导数为有场自旋二点减零场二点。该函数关于 $v$ 的一阶导数完全单调，具体见[删图压差的递推][delete]，该证明允许任意中间键强。因此 $\delta P_f'$ 完全单调，如同 (3) 得出第一项。末项用 $P_f(v)=\sqrt v\sum f_i+\log\Pr(W_f)+o(1)$，再按 (1) 同一积分取极限。允许从零开始或把有限组键送到无穷，此时对端点用有限配置求和以及各个固定热参数下的根连续性。对 $\Theta$ 而言，每个固定参数的比较也能直接传到具有相应矩收敛的场。一般的格宽改变未必能由同一张图的单侧增键实现。

## 硬钉是热参数零端的有限部分

对原格有限支撑窗，(2) 给出
$$
       \boxed{\quad
       I(0+)=\log\frac{\Pr(W_f\cap W_g)}{\Pr(W_f)\Pr(W_g)} .
       \quad}                                                         \tag{6}
$$
对切线上正距的有界长方体 $D,E$，若 $f,g$ 在各自盒上夹于两个正常数之间、在盒外为零，则 (6) 右侧改成沿该切线的格上极限，且存在固定 $\alpha>0$ 使
$$
                  0\le I(0+)-I(x)\le C x^\alpha
                                          \qquad(0<x\le1).         \tag{7}
$$
理由是 [t13s 硬钉式 (1)、(7)][hard]及其幂次误差，先用于两个盒的正指示，再用正场交互压差对每一端的单调性。给同一端加非负场时，另一端施正场前后的磁化差非负，故有此单调。得到 $0\le\Delta(\infty)-\Delta(v)\le C v^{-\alpha}$ 于 $v\ge1$，指数可调整。由 (1)，$I(0+)-I(x)\le e[\Delta(\infty)-\Delta(1/x)]$。若只要求支撑分别包含在这样的两盒内，仍由 (4) 给出相应硬盒交互量的上界。

对 $r>0$ 及相应幂和有限时，记 $S_{2r}(f)=\sum_n y_n(f)^{-2r}$。则
$$
  \Gamma(r) [S_{2r}(f+g)-S_{2r}(f)-S_{2r}(g)]
                  =\int_0^\infty s^r B(s)\,\frac{ds}s .             \tag{8}
$$
这将同一对窗的混合差同时放在一份非负测度上。与[非整数阶倒根幂和](../../20261211-ising-c4-09/coefficient/fraction.md)的凸性不同，(8) 也适用于任意高的实阶。若 $I(0+)<\infty$，(8) 右边自身在低阶和 $r=0$ 仍有定义，不用把两个发散和相减。例如由 (2)、Cauchy 有
$$
           G(f,g)^2\le I(0+)\,[S_4(f+g)-S_4(f)-S_4(g)] .
$$
此处 $S_4(f)=-\kappa_4(U)/12$，$U=X(f)$。

## 有限站幅度的统一余量

对任意有限铁磁图，令 $m=\sum_i f_i$，$f\ge0$ 非零。记 $T^{(1)}_b,\Theta^{(1)}_b$ 为单站剂量 $b>0$ 的读数。有
$$
 \begin{aligned}
   \sum_{i:f_i>0}\Theta^{(1)}_{f_i}(x)
      &\le\Theta_f(x)\le\Theta^{(1)}_m(x)\le m/(2\sqrt{\pi x}),\\
  0\le T_f(x)-\frac m{\sqrt{\pi x}}-\log\Pr(W_f)
      &\le \sum_{i:f_i>0}\operatorname{erfc}(f_i/\sqrt x) .
 \end{aligned}                                                       \tag{9}
$$
第一行左端用 (1) 或删去全部键，第二步用 (5) 将全部站接成一点。单站正根为 $(k+1/2)\pi/b$，$k\ge0$。高斯函数的 Poisson 求和给
$$
  \Theta^{(1)}_b(x)=\frac{b}{2\sqrt{\pi x}}\left(1+
            2\sum_{k\ge1}(-1)^k e^{-k^2b^2/x}\right).
$$
由交替级数得到最后一个上盖，及偏差至多为 $b e^{-b^2/x}/\sqrt{\pi x}$。所以 $D(x)=m/\sqrt{\pi x}-T_f(x)$ 非负且非增，$D(x)=\int_x^\infty[m/(2\sqrt{\pi s})-\Theta_f(s)]\,ds/s$。为识别 $D(0+)$，按 (1) 的 Laplace 计算有
$$
               v\int_0^\infty e^{-v x} D(x)\,dx
                     =m\sqrt v-P_f(v)\ \longrightarrow\ -\log\Pr(W_f).
$$
左边令 $s=vx$ 再用单调收敛即得 $D(0+)=-\log\Pr(W_f)$。最后从零积到 $x$，每枚单站误差的积分至多为 $\operatorname{erfc}(f_i/\sqrt x)$，得到 (9)。这里 $\operatorname{erfc}(a)=2\pi^{-1/2}\int_a^\infty e^{-s^2}ds$。

结合 (4) 与 $T_f(x)\le m/\sqrt{\pi x}$，还得到
$$
              |T_f(x)-T_g(x)|\le
                 \frac{\sum_i|f_i-g_i|}{\sqrt{\pi x}} .
$$
沿任一非负方向有凸性，上方线性增长斜率控制每条割线斜率，再用逐点最大值与最小值。原格有限支撑版本用自由耗尽即可。这个站权成本在格距趋零时不自动保持有界。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性
[hard]: ../../20261211-tangent-uniqueness/box/fixed.md

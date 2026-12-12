# 两磁点的角动量上界

本页用 02 的[端点自旋读数 (1)–(6)](../../20261211-ising-c4-02-entropy/front/mode.md)、[转动相位 (4)–(6)](../../20261211-ising-c4-02-entropy/review/chirp.md)、[单切线完整换轴](../../20261211-ising-c4-02-entropy/balance/vector.md)和本端[双磁波 (2)](../shellflux/pair.md)、[剖面插值 (1)–(2)](../shellflux/profile.md)为候选输入。固定实际切线 $X$。把二次读数的单侧 Fourier 支撑与随质量移动的换轴零点同时用于一个**端点**，因此所得界在平均后与外动量无关。这里的「平均」只对一个大外动量区间，不是切线平均。

同期 02 [端点边界 (1)–(3)](../../20261211-ising-c4-02-entropy/glide/edge.md)独立取得相同主门槛，给出先加端点窄窗后的向量范数版本。本页直接对全波和慢变振幅使用复积分。02 的[二粒子 (3)–(4)](../../20261211-ising-c4-02-entropy/glide/threshold.md)也说明只用双端支撑及角谱相位仍会保留常数阶边界读数。

## 结论

两个横窗 $I<J$ 有界且互隔。取 $\eta\in C_c^\infty(I\times J)$ 非零，记 $r=z-y$，
$$
     r_*=\max_{\operatorname{supp}\eta}(z-y),\qquad
     b(k)=\zeta_{\exp(iky)\eta}(k),\qquad D_R=(1+M^2/R^2)^{1/2}.
$$
$M>0$ 是内部质量，$S$ 的方向取 02 端点稿，$k$ 是横向动量。$b(k)$ 在 $k$ 处的取值和移动 $\eta$ 的方法见该稿 (3)–(4)。取 $f\in C_c^\infty(-\operatorname{dist}(I,J),0)$，符合该稿的空隙余量，写
$$
  L_v=\frac{-2MS}{v^2+M^2},\qquad
  A_v=-f(L_v)Y_v^\natural,\qquad
  Y_v^\natural=\mathscr R(v)\nu(v) Z .
$$
固定 $\eta,f$。用 $0<\gamma<1/2,\ \epsilon_R=R^{-\gamma}$，令
$$
             P_R=\mathbf1_{\{2S/M\ge r_*+\epsilon_R\}}.
$$
则对任一 $W\in C_c^\infty(1,2)$ 和任一整数 $N>0$ 有
$$
 \boxed{\quad
         \int W(t)\,\langle b(Rt),P_R A_{Rt}\rangle\,dt
                                                 =O_N(R^{-N}).
       \quad}                                                       \tag{1}
$$
界不变于 $P_R$ 再乘任一不随 $t$ 变化、范数至多一的 $(M,S)$ 谱乘子。对另一端相应的内段测试，用横反射及两腿互换，角动量反号。

于是若 $\int W=1$，02 端点稿 (1) 给出
$$
 \begin{aligned}
    \int W(t)\langle b(Rt),(1-P_R)A_{Rt}\rangle\,dt
                 &=c_{\eta,f}+O(R^{2\beta-3/2}),\\
    c_{\eta,f}
      &=\tfrac12\int\overline{\eta(y,z)}
          \int_0^{z-y} (1-\ell/r) f(-\ell)
                   \Lambda_{X,a}(r,\ell)\,d\ell\,dy\,dz .
 \end{aligned}                                                      \tag{2}
$$
若 $-\operatorname{supp}f\subset[\ell_0,\ell_1]\subset(0,\operatorname{dist}(I,J))$，左侧只需
$$
   \boxed{\quad
       0<2S/M<r_*+\epsilon_R,\qquad
       M/(Rt)\ \ge\
                 \sqrt{\ell_0/(r_*+\epsilon_R-\ell_0)} .
         \quad}                                                      \tag{3}
$$
确实 $-L_{Rt}=(2S/M)M^2/(R^2t^2+M^2)$。对任一固定内段几何，(3) 使过小的质量与大自旋的联合部分完全不必估。若能在各条切线各一处内段开集证出剩下谱带的平均趋零，则按[单条解析性和等价式](../light/single.md)、[全轨道选择](../light/selection.md)足以完成 C。本页未证在 (3) 中趋零。

## 整函数及符号

置 $\theta=2\beta-1<1/2$。由[端点稿 (4)](../../20261211-ising-c4-02-entropy/front/mode.md)，实 $x$ 有
$$
      \|D_R^{-1} b(x)\|\le C_\eta(R+|x|)^\theta,\qquad R\ge2 .
$$
常数可取 $C_{I,J}\|\eta\|_2$。事实上固定 $x$ 后端点稿 (3) 只使用 $\|\exp(ixy)\eta\|_2=\|\eta\|_2$，由二幂段求和即可。$b$ 是 $e^{-ik\ell}$ 约定下关于 $\ell=Y-y$ 的紧支分布的 Fourier 变换，支在 $[0,r_*]$。这一点也可由[半圆 (2)](arc.md)见到。先把 $\zeta_{y,z}(Y)$ 当作关于 $y,z,Y$ 的分布，直接在 $\ell$ 上推前，实际支撑有界，$Y=(1-W)y+Wz$ 且 $0\le W\le1$。以 $D_R^{-1}$ 乘后可取内部 Hilbert 值。具体地在 $Y$ 的固定紧盒上把 $D_R^{-1}$ 作用到内部测试，再乘光滑 $Y$ 测试，即得 $\mathcal H_*^s$ 图向量，$s<1$。关于 $y,z$ 分布的有限阶见[半圆稿的插值](arc.md#插值)。

从而 $D_R^{-1}b(k)$ 对 $k=x+i t$ 整，且满足
$$
      \|D_R^{-1}b(k)\|\le C_{I,J}\|\eta\|_2 (R+|k|)^\theta
                                            \exp(r_* t_+).          \tag{4}
$$
为说明常数对高阶导数无关，在上半平面先乘 $e^{ir_* k}(R-i k)^{-\theta}$，下半平面只乘 $(R+i k)^{-\theta}$。两者逐向量只剩固定多项式增长，由紧支分布上盖给出，允许这个初步上盖依赖 $\eta,R$。例如在支撑外宽 $(1+|k|)^{-1}$ 处平滑截断，有限阶分布范数只费多项式，指数损失至多固定常数。再分别除以 $(1\mp i a k)^n$，$a>0$，$n$ 足够大，在相应半平面取最大模，最后 $a\downarrow0$。由实轴值和对偶性即得 (4)，仅需 $\|\eta\|_2$。

按同一端点稿，$\mathscr R(x)b(x)=b(x)$，其中 $\mathscr R(x)$ 为横反射 $\mathfrak r$ 后在静止自旋 $j$ 上乘 $((x-iM)/(x+iM))^j$，$\mathfrak r$ 把 $j$ 变为 $-j$。所以对正自旋投影 $E_j$，在**上半平面**
$$
      E_j D_R^{-1} b(k)
           = \left(\frac{k-iM}{k+iM}\right)^j
                                  E_j\mathfrak r D_R^{-1} b(k).
                                                                    \tag{5}
$$
可先在质量正紧带、有限自旋上从实开区间作解析延拓。开半平面内的乘子模至多一，可再穷尽。同一式对任一正自旋子带用两端的共同输出限制即可。

## 从零动量开段到振荡区间

若 $f=0$，结论平凡。其余情形取 $\ell_0>0$ 如 (3)。$A_{Rt}$ 的支撑允许再加上固定投影
$$
       E_R=\mathbf1_{\{2MS\ge\ell_0(R^2+M^2)\}} .
$$
记 $\epsilon=\epsilon_R$。对 $k=x+i h,\ h>0$，有
$$
      \log\left|\frac{k-iM}{k+iM}\right|^S
          \le -\frac{2SMh}{|k|^2+M^2}
                         \quad\text{在 }S>0\text{ 上}.
$$
这是 $\frac12\log((1-u)/(1+u))\le-u$。在 $P_RE_R$ 上，若 $|k|\le 2aR\sqrt\epsilon$，则
$$
       \frac{|k|^2+M^2}{2MS}
           \le\frac1{r_*+\epsilon}+\frac{4a^2\epsilon}{\ell_0}
           \le\frac1{r_*+\epsilon/2}
$$
只须 $a>0$ 固定充分小。和 (4)–(5) 合用得 $u_R(k)=P_RE_R D_R^{-1}b(k)$ 的范数上盖 $C\|\eta\|_2 R^\theta e^{-h\epsilon/2}$。在同一圆盘的下半部，(4) 给无指数的同一上盖。以 $|x|\le aR\sqrt\epsilon$ 的实点为心，半径 $aR\sqrt\epsilon$ 作一次对数次平均。对每个单位向量作标量配对后，上半圆给严格的平均增益，下半圆不给损失，得到
$$
       \sup_{|x|\le aR\sqrt\epsilon}\|u_R(x)\|
                \le C\|\eta\|_2 R^\theta
                            \exp(-c R\epsilon^{3/2}).                 \tag{6}
$$

令 $x=Rt,\ 1\le t\le2$，$0<h\le1$。在下半平面将 $u_R(k)$ 除以 $(R+ik)^\theta$，用 (4) 的有界性、(6) 和两常数定理，得
$$
       \|u_R(R(t-i h))\|
           \le C\|\eta\|_2 R^\theta\exp(-c R\epsilon^2 h).           \tag{7}
$$
这里小实区间在 $t-i h$ 的调和测度至少为 $c h\sqrt\epsilon$，由 Poisson 核直接积分。实轴上控制的方向与 (5) 给出零点的方向相反。这个反向使用恰需 $\ell\ge0$ 的支撑，若只知支在一个对称区间内，损失的指数不能这样去掉。

## 对平滑振幅取平均

写 $B_R(t)=W(t)D_R A_{Rt}$。由[端点稿 (6)](../../20261211-ising-c4-02-entropy/front/mode.md)，它在 $(1,2)$ 的固定紧集内有支撑，且
$$
       \sup_t\|\partial_t^n B_R(t)\|\le C_n(1+\log R)^n
                                           \qquad(n\ge0).
$$
在 $0\le h\le1$ 用任一整数 $n>0$ 和光滑 $\chi$，$\chi=1$ 于 $h<1/4$、$\chi=0$ 于 $h>1/2$，作延拓
$$
       \widetilde B_R(t+i h)=\chi(h)
            \sum_{j=0}^{n-1}(ih)^j\partial_t^j B_R(t)/j! .
$$
则 $\|\partial_{\bar z}\widetilde B_R(t+i h)\|\le C_n h^{n-1}(1+\log R)^n$。由于第一槽反线性，$\langle u_R(R\bar z),\widetilde B_R(z)\rangle$ 的 $\partial_{\bar z}$ 只微分第二槽。沿矩形的边界积分，按 (7)，(1) 左边模至多
$$
       C_n\|\eta\|_2 R^\theta
                 \left(\frac{1+\log R}{R\epsilon_R^2}\right)^n .
$$
由 $2\gamma<1$ 可任取大 $n$，证 (1)。固定额外谱乘子在收缩情形只改变 $B_R$ 而不增导数界。

同一证明容许把 $r_*$ 换成 $r$ 并付一个外加 $O(\epsilon_R)$ 的宽度。具体将 $r$ 用间距 $\epsilon_R$ 的光滑分割，令 $r_i$ 为各片上端。对应的 $b_i$ 以 $\eta_i$ 代替 $\eta$。分别移去 $2S/M\ge r_i+\epsilon_R$ 的谱带时，全部误差相加仅多付 $O(\epsilon_R^{-1/2})$，因为 (6)–(7) 的常数只读 $\|\eta_i\|_2$。余下在每片上有 $2S/M\le r+C\epsilon_R$。这里对完整的端点稿 (1) 只需在未分片的总和上使用一次，避免其误差乘上片数。

## 按质量取窄带

还可在 $M\in[m,2m)$，$m\ge R$，把 (6) 中的 $\sqrt\epsilon R$ 换成 $\sqrt\epsilon m$。此时不需要 $E_R$，因 $P_R$ 已给 $2MS\ge r_*m^2$。记 $P_{m,\epsilon}$ 为该质量带与 $2S/M\ge r_*+\epsilon$ 的联合投影，$0<\epsilon\le1$。若 $m\sqrt\epsilon\ge C_0 R$，$C_0$ 为足够大的固定数，则不用平均，并且不需要先取端点窄窗，
$$
       \sup_{1\le t\le2}\|P_{m,\epsilon}D_R^{-1}b(Rt)\|
            \le C\|\eta\|_2\,m^\theta\exp(-c m\epsilon^{3/2}).
                                                                    \tag{8}
$$
确实此时 $|Rt|\le a m\sqrt\epsilon$。上面的整圆平均只在半径 $O(m)$ 的区间使用 (4)。若 $m\sqrt\epsilon<C_0R$，则 (7) 的右边可取
$$
            C\|\eta\|_2 R^\theta
                   \exp(-c m^2\epsilon^2 h/R).
                                                                    \tag{9}
$$
因为 (6) 的主指数为 $m\epsilon^{3/2}$，小区间在 $t-i h$ 的调和测度至少为 $chm\sqrt\epsilon/R$。对 $R\gg1$，(8) 允许在高质量端的界面误差为 $C_N(\log m/m)^{2/3}$，前提是 $m^{2/3}(\log m)^{1/3}\gtrsim R$。

## 用 Gevrey 测试保留平方根尺度

对任意 $p>1$，把 $f,W$ 取成紧支 Gevrey 测试，即所有 $n$ 阶导数上盖 $C A^n(n!)^p$。这种窗可放在任意开区间内。例如在单位区间取 $\exp[-(1-x^2)^{-1/(p-1)}]$ 后作仿射换元，区间外为零。对离边界距离 $d$ 的内点在半径 $c_p d$ 的复盘作 Cauchy 估计，得到 $n!(c_p d)^{-n}\exp(-c'_p d^{-1/(p-1)})$，优化 $d$ 即可。因此非零内段仍可用这类窗检出。此时 (1) 左边有上盖
$$
 \boxed{\quad C\|\eta\|_2 R^{\theta+1/2}
                       \exp\big(-c(R\epsilon^2)^{1/p}\big).\quad}      \tag{10}
$$
这里 $P_R$ 用任意 $0<\epsilon\le1$ 代替 $\epsilon_R$。对 $P_{m,\epsilon}$ 如在 (9) 的范围，则将 $R\epsilon^2$ 换成 $m^2\epsilon^2/R$。特别选
$$
              \epsilon_R=C_N (\log R)^{p/2}/\sqrt R
$$
即有 $O(R^{-N})$，固定 $p>1$ 可任意接近一。若把对数指数稍增大，则同一套截断已给全部 $N$。这些估计也适用于不拆出端点的两种振幅
$$
    W(t) h(-L_{Rt})\,(Rt)^2 \Lambda^2 Z_{Rt},\qquad
    W(t) h(-L_{Rt})\,(Rt)^2 G(g) Z_{Rt}
$$
代替 (1) 中的 $W(t) A_{Rt}$，其中 $h$ 取同样阶数的紧支 Gevrey 窗，$g\in C_c^\infty(\mathbb R^\times)$ 固定，$G(g)=\int g(x)\mu(dx)$ 是内部乘子。若 $h$ 支撑允许零值点，使用 (7) 时另加 $E_R$，否则仅需所用的正角窗下盖。后一类读数见 02 的[远位置公式 (1)](../../20261211-ising-c4-02-entropy/front/flux.md)。

证明 (10)。对 $1\le t\le2$，$\mathcal Y(Rt)$ 在统一复邻域有 $D_R$ 图上盖 $C\sqrt R$，由[转动相位 (4)](../../20261211-ising-c4-02-entropy/review/chirp.md)。仅保留长度项同样成立。对 $G(g)$，使用 $|G(g)|\le C_g\Lambda^2$ 以及 $\Gamma_{G(g)}\le C_g\Lambda^2$，代入该稿同一质量图公式即可。具体地在 $\Re u^2>0$ 的小复邻域，用 $(M^2+R^2 u^2)Z_{Ru}$ 只在零长度有源，得
$$
       \|M G(g) Z_{Ru}\|^2
            \le C_g\|\Lambda Z_{Ru}\|^2\lesssim R^{-1}.
$$
可先用调和近似保留半径 $e$ 的源，交叉项由 $\|G(g)\mathbf1_{\Lambda\le e}\|\le C_g e^2$ 和近似波与源的 $O_R(e^{-1/2}),O_R(e^{-5/2})$ 范数界趋零。图全纯性由闭算子的谱截断给出。

在各个谱点，若 $L_{Rt}$ 落在固定有界窗内，其关于 $t$ 的 $j$ 阶导数至多 $C A^j j!$，由分母 $R^2t^2+M^2$ 在统一小盘内的可比性即可。否则合成窗的导数为零。因此 $f(L_{Rt})$ 的 $n$ 阶导数在算子范数下至多 $C A_1^n(n!)^p$。例如将 Taylor 系数按 $k$ 阶外导数分组，内项的正整数组合数是 $\binom{n-1}{k-1}$，余下 $(k!)^{p-1}\le(n!)^{p-1}$。乘回 $W$ 和全纯振幅后，
$$
             \|\partial_t^n B_R\|\le C\sqrt R\,A_2^n(n!)^p .
$$
上段复积分的 $\partial_{\bar z}$ 误差这时至多 $C\sqrt R A_3^n (n!)^{p-1} h^{n-1}$。截断导数只在 $h\ge1/4$ 出现，可由增加 $A_3$ 吸收。在 $h$ 上积分 (7)，界成为
$$
          C\|\eta\|_2 R^{\theta+1/2}
                \left(\frac{A_4}{R\epsilon^2}\right)^n(n!)^p .
$$
取 $n$ 为 $(R\epsilon^2)^{1/p}$ 的一个充分小固定倍取整，得到 (10)。次数不满一时直接用实轴上盖。用 (9) 的推导完全相同。这组界没有排除 $2S/M=r$ 上的临界读数。

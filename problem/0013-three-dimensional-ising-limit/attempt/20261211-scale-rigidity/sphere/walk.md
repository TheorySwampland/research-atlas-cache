# 两份对数长度平均的刚性

本页为实变量引理，独立于 Ising。用它把[角平均](average.md)的取等改成[单一距离](angle.md)的单边条件。关键是比较参数可取不同指数，最后再把同一指数下两个半轴的边界项相加。

## 记号与结论

令 $1<u\le v<3/2$，$d>1$。对 $e\in[u,v]$ 有正连续函数 $F_e,h_e$ 定义在实轴上，满足
$$
   F_e(x)=e^{(e-u)x}F_u(x),\qquad
   C^{-1}F_e(x)\le h_e(x)\le C F_e(x),\qquad
   c e^{(e-v)y}\le\frac{F_e(x+y)}{F_e(x)}
                                \le C e^{(e-u)y}\quad(y\ge0).
                                                                    \tag{1}
$$
右端指数底数是自然常数，$e$ 在下标或指数中是比较参数。概率核 $P$ 作用为 $P f(x)=\int f(x+y)P(dy)$。令 $A$ 是 $t$ 在 $[0,\pi/2]$ 上均匀时 $\log(2\cos t)$ 的分布。再定义
$$
     W_{d,e}(dy)=c_{d,e}\,
               \frac{\exp((e+1)y)}{(1+\exp(2y))^{d+1/2}}\,dy,\qquad
     W_e=W_{e,e},\qquad
     C_{d,e}=\frac{\Gamma(e/2)\Gamma(d-e/2)}{\Gamma(d/2)^2}.
$$
$c_{d,e}$ 是概率常数。$\Gamma$ 的严格对数凸性给 $C_{d,e}\ge1$，等号恰为 $e=d$。所有核均有阶数严格超过 $v-u$ 的双侧指数矩。确实 $v-u<1/2$，且 $2d-e>1/2$。

假设对每一 $x,e$ 都有
$$
 \boxed{\qquad
       A F_e=W_e h_e,\qquad
          C_{d,e} F_e\,W_{d,e}(1/h_e)\le1 .
       \qquad}                                                      \tag{2}
$$
则 $d\in[u,v]$ 且 $F_d=h_d$ 是常数。

## 先锁定指数

由 (2) 及 Cauchy，
$$
                C_{d,e}F_e\le W_{d,e}h_e .
                                                                    \tag{3}
$$
先在正半轴选 $e$ 使 $\limsup_{x\to+\infty}x^{-1}\log F_e(x)=0$。由 (1)，取 $e=u-\limsup x^{-1}\log F_u(x)$ 即可。$h_e$ 也有这一性质。取小固定 $\epsilon>0$，权
$$
         \phi_n(x)=\mathbf1_{\{x\ge0\}}e^{-\epsilon|x-x_n|},
$$
其中 $x_n\to\infty$，$F_e(x_n)\ge e^{-\epsilon x_n/2}$。在此权下 $F_e,h_e$ 都可积，积分都至少为 $c_\epsilon e^{-\epsilon x_n/2}$，只用 (1) 及一段单位邻域。

对 $f=F_e$ 或 $h_e$ 和上述任一核 $P$，有
$$
 \left(\int e^{-\epsilon|y|}P(dy)\right)\int\phi_n f-O(e^{-\epsilon x_n})
 \ \le\int\phi_n P f\le\
 \left(\int e^{\epsilon|y|}P(dy)\right)\int\phi_n f+O(e^{-\epsilon x_n}).
$$
确实指标不跨零时按三角不等式换元。跨零时原坐标与移后坐标均至多 $|y|$，所需误差至多
$C e^{-\epsilon x_n}\int |y| e^{(v-u+\epsilon)|y|}P(dy)$。因此在 (2) 第一式和 (3) 积分，先送 $n\to\infty$ 再送 $\epsilon\downarrow0$ 得 $C_{d,e}\le1$。所以 $d=e$。

在负半轴用 $x=-r$、$r\to\infty$ 取 $e=u+\limsup r^{-1}\log F_u(-r)$ 并将三个核反射，即得同一结论。故写 $F=F_d,h=h_d,W=W_d$ 后，两函数在两端均至多次指数增长，即每个 $\epsilon>0$ 下有 $C_\epsilon e^{\epsilon |x|}$ 上盖。仍不假设有界或可积。

## 方差差额

记 $M_P(z)=\int e^{zy}P(dy)$。有
$$
   \mathbb E A=0,\quad
       \operatorname{Var} A=\pi^2/12,\qquad
       \operatorname{Var}W>\tfrac12\operatorname{Var} A .           \tag{4}
$$
前两式可用 $\log(2\cos t)=\sum_{k\ge1}(-1)^{k-1}\cos(2kt)/k$ 在该区间的二次收敛，先取半径小于一的对数幂级数，系数平方可和，逐点极限定出二次极限。用 $\sum k^{-2}=\pi^2/6$，或只用其小于二。后式只需粗下盖。$W$ 的密度为 $w$，其对数导数为 $d+1-(2d+1)U$，其中 $U=e^{2y}/(1+e^{2y})$ 按参数 $((d+1)/2,d/2)$ 的 Beta 律。故 $\int (w'/w)^2\,dW=d(d+1)/(d+3/2)$。与 $y-\mathbb E W$ 作分部积分后内积为 $-1$，得 $\operatorname{Var}W\ge(d+3/2)/(d(d+1))\ge4/5$。

## 两个半轴的边界项

在同一 $W$ 上，以 $e^{-zy}$ 和 (2) 的倒数项用 Cauchy 得
$$
        F\le P_z h,\qquad
             P_z(dy)=\frac{e^{-2zy}}{M_W(-z)^2}\,W(dy) .            \tag{5}
$$
$P_z$ 此处为有限正测度。对实数 $z\ne0$ 充分小，写
$$
      I_z(f)=\int_{zx>0}e^{-zx} f(x)\,dx,\qquad
      B_z(P,f)=\int P(dy)e^{zy}\int_0^y e^{-zt}f(t)\,dt .
$$
内积分有向。移变量给
$$
          I_z(P f)=M_P(z) I_z(f)
                              -\operatorname{sgn}(z) B_z(P,f).
$$
$P$ 可取 $A,W,P_z$。这三个 $B_z$ 都在零的双侧同一邻域光滑，值与一阶导数有界，用函数次指数上盖与核的指数尾即可。由 $A F=W h$ 与 (5)，
$$
 \begin{aligned}
 D(z) I_z(h)&\le \operatorname{sgn}(z) B(z),\\
 D(z)&=M_W(z)/M_A(z)-1/M_W(-z),\\
 B(z)&=[B_z(W,h)-B_z(A,F)]/M_A(z)-B_z(P_z,h).
 \end{aligned}                                                      \tag{6}
$$
这里 $M_{P_z}(z)=1/M_W(-z)$。由 (4)，
$$
      D(z)=\big(\operatorname{Var} W
                  -\tfrac12\operatorname{Var} A\big)z^2+O(|z|^3)
                     \ge c z^2 .
$$
不能单独保留一端 $O(1)$ 的误差。将 $z$ 和 $-z$ 两式相加，右侧为 $O(|z|)$，故
$$
        \int_{\mathbb R} e^{-\epsilon|x|} h(x)\,dx\le C/\epsilon .
$$
因此 $\int_{-R}^R(F+h)\le C R$ 对 $R\ge1$ 成立。

## 取等

(2) 给 $A F-F=W h-F\ge0$。令 $\chi_R(x)=\chi(x/R)$，$0\le\chi\le1$ 光滑支于 $[-2,2]$，在 $[-1,1]$ 等于一。用 $\mathbb E A=0$，把核移给 $\chi_R$ 后减掉一次项，
$$
  0\le \int\chi_R(A F-F)
    \le \frac C{R^2}\int y^2 A(dy)
                 \int_{|x|\le 2R+|y|} F(x)\,dx
    \le C'/R .
$$
于是处处 $A F=F=W h$。由 $F W(1/h)\le1$，Cauchy 取等使 $h$ 在一份处处正密度下为常数，连续性和 $F=W h$ 完成证明。

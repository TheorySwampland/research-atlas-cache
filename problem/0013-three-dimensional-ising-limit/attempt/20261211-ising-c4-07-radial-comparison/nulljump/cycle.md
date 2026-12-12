# 两层平滑后的三变量消去

Lacia，ising-c4-07。续[逐切线幂下盖 (1)–(11)](fiber.md)。全篇仅用第二份平均，省略其下标。剪切测度仍记 $D_2$，$D$ 是该页 (8) 中的常数。沿用 $\varepsilon$ 及 $O_*(1)$ 的约定，后者指绝对值被 $C\varepsilon^\eta$ 上盖，$C,\eta>0$ 一致，允许有限次缩小正指数。

## 两动量长度的近参考值

置
$$
      K(p,r)=\langle\Lambda Z_p,\Lambda Z_r\rangle,\qquad
      K_0(p,r)=2\pi_{\rm c}D\mathbf1_{pr>0}
                              \frac{|pr|}{(|p|+|r|)^3},\qquad
      k=K-K_0 .
$$
本页的目标是
$$
   \boxed{\qquad
      k(2,1),\quad k_p(2,1),\quad k_r(2,1),\quad
                k_{pp}(2,1),\quad k_{rr}(2,1)= O_*(1)
       \quad\text{逐项} .
         \qquad}                                                    \tag{1}
$$
没有使用 $k$ 的齐次性。中间步骤与 04 [逐切线稿](../../20261211-scale-information/relative/fiber.md#没有固定角标架时的三角公式)相同之处只说明所需的量化及修改。

## 反对称余项

取 $x,y,z>0$ 及 $s=x+z$，读
$$
   C_y(x,z)=\langle Z_{x,w},\nu(y) Z_{z,t}\rangle,\qquad
   a_y=\sigma^{-1}W^*\nu(y)Z,\qquad
   A_y(s)=\sigma^2\langle f_s,a_y\rangle ,
$$
$f_s(r)=e^{-sr}$，$\sigma=\sqrt{\pi_{\rm c}/2}$。以下一致于 $x,y,z$ 所用的任意固定正紧段。以 $z=0$ 表 $Z_{0,t}=Z$。有
$$
      C_y(x,0)=x A_y(x),\qquad
      C_y(x,z)=x A_y(x)-\sigma^2 xz
                               \langle W f_x,\nu(y)T f_z\rangle .
$$
确实 $Z_{x,w}=\sigma x W f_x$，$Z_{z,t}=Z-\sigma z T f_z$。这些式子不需把 $\Lambda$ 分解成同一个角纤维乘 $d\lambda$。

对紧支光滑输入或指数输入，令
$$
       R_y h=W^*\nu(y)T h-
                    a_y(r)\int_0^r h(l)\,dl .
$$
$W,T$ 在普通二次空间上一致有界，$\|a_y\|_2\le C$，故
$$
          \|R_y h\|_2\le C(\|h\|_1+\|h\|_2) .
$$
取小参数 $0<\tau<1/10$，两波 $f,h$ 支在 $[\tau,2/\tau]$，普通一次及二次范数有界，有限阶导数半范数受 $\tau^{-1}$ 的固定多项式上盖。若支撑分居两侧，间隙至少 $\tau$，则
$$
         |\langle f,R_yh\rangle|
                     \le C\tau^6+C\tau^{-C}\varepsilon^{\eta}
                                                  \quad(\eta>0).
       \tag{2}
$$

* $f$ 在低侧时积分项为零。按[分离波 (2)](power.md#分离支撑的量化)原样用 $W$，不再换 $I_b$。这里 $h$ 的过渡原函数仍放宽至 $4\tau^{-12}$，联合指数 $e^{tr^2},e^{-tr^2}$ 的微分估计用[逐切线稿末节](fiber.md#复旋转与混合式的可用范围)。真长度支撑及位置二阶矩给同样的正弦截断误差。$T$ 只要求算子范数上盖。
* $f$ 在高侧时取中间切口 $L$。由[零动量接触 (1)](../../20261211-ising-c4-02-entropy/balance/zero.md)，$\Pi_L T h=\sigma^{-1}\Pi_L Z\int h$，$\Pi_L=\mathbf1_{\Lambda>L}$。在 $f$ 的支撑上，原函数也恰是 $\int h$。所以差仅需用 $(1-\Pi_L)W f$ 与 $\nu(y)T h$、$\nu(y)Z\int h$ 配对。用[逐切线 (11)](fiber.md#单枚指数波给所有长度窗) 即得所示上盖。

按[反对称配对 (3)](power.md#只需消掉反对称配对)截断 $f_x,f_z$ 并作尺度 $\tau$ 的单位分割。$R_y$ 只在 $L^1\cap L^2$ 的上盖足够。两端大、小尾在两范数都为 $O(\sqrt\tau)$，对分割后近对的每个单波有 $\|h\|_1\le C\sqrt\tau\|h\|_2$，因此同样由指数比的常数项相消和有限重叠得 $O(\tau)$。远对数目 $O(\tau^{-4})$。用 (2) 再取 $\tau=\varepsilon^b$，$b>0$ 固定充分小，得
$$
      |\langle f_x,R_y f_z\rangle-\langle f_z,R_y f_x\rangle|
                                      =O_*(1).
$$
于是
$$
    \boxed{\quad
       C_y(x,z)-C_y(z,x)=(x-z)A_y(x+z)+O_*(1).
       \quad}                                                       \tag{3}
$$
这里 $a_y$ 是二次向量，上述全部积分都与指数波绝对可配。

## 参考项和轴误差

记 $Q(x,y,z)=\langle Z_x,\nu(y)Z_{-z}\rangle$，$Q_0$ 取 [06 三变量 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md#结论)以 $D$ 为谱系数的参照。由 [08 逐切线三参数式 (1)、(5)](../../20261211-ising-c4-08-even-spectrum/permutation.md)，
$$
 \begin{aligned}
     Q(x,y,z)&=Q_0(x,y,z)+y^2(x+z-y)^2 F(x,y,z)+J(x,y,z),\\
     J(x,y,z)&=\int G_m(x,-z,y)\,d\Delta(m),\qquad
          d\Delta=dD_2-D\,dm,\\
     G_m(p,r,u)&=
          \frac{m^2u^2(m^2+pr-u(p-r))}
                    {4(m^2+p^2)(m^2+r^2)(m^2+u^2)} .
 \end{aligned}                                                       \tag{4}
$$
$F$ 完全对称且同时变号不变。具体仅把 $D\,dm$ 对应的特解换成 $Q_0$；余项的相应改动按 08 式 (5) 后的计算是完全对称的。可先在所有线性分母非零的排列取平均读商。对只有一条分母消失的三元组，按另一排列取商再取连续极限。下文的循环和也可仅在稠密的非退化三元组上计算，消掉内部的 $F$ 后再按实连续性使用。

当 $|x|,|y|,|z|$ 在固定正紧段，或者 $x,z$ 恰有一枚为零而其余两枚在此紧段，$J=O_*(1)$。确实 $G_m$ 在零端有界，远端 $O(m^{-2})$，用[加权误差 (8)](fiber.md#第一次平均的-stieltjes-式)。对 $p,r$ 非零不等，取中槽 $u\to0$ 除以 $u^2$，有
$$
 \begin{aligned}
       k(p,r)&=2(p-r)^2 F(p,0,-r)+j(p,r),\\
       j(p,r)&=\int \frac{m^2+pr}{2(m^2+p^2)(m^2+r^2)}
                                                        d\Delta(m).
 \end{aligned}                                                       \tag{5}
$$
这是 $Q(p,u,-r)$ 的二阶位置读数，过到 $u=0$ 可用 $\Lambda Z_p,\Lambda Z_r$。实轴上 $j$ 及任一固定阶导数在离零紧片都是 $O_*(1)$。同号对角有 $(k-j)(p,p)=0$，理由是 $F(p,0,-r)$ 在 $r=p$ 附近有界。把零槽移至外端，另两槽为 $p,-r$，线性因子变成 $\pm(p+r)$，分母远离零，外端的 $Z$ 已在 $\nu$ 后使用。这也给对角有连续值。$k-j$ 对称解析，所以沿同号对角至少有二重零。

另取 $s,y>0$，由 (5) 的正负 $r$ 两式，
$$
             (s+y)^2F(s,y,0)-(s-y)^2 F(s,-y,0)=O_*(1).
       \tag{6}
$$
确实
$$
    \langle\Lambda Z_{s,w},\Lambda Z_{y,w}\rangle
       =\sigma^2 sy\,\langle W f_s,\kappa W f_y\rangle
       =\frac{\pi_{\rm c} D sy}{(s+y)^3}+O_*(1)
$$
由[逐切线 (4)、(5)、(8)](fiber.md)直接得出，刚好是 $[K_0(s,y)-K_0(s,-y)]/2$。故 $k(s,y)-k(s,-y)=O_*(1)$。连同 $j$ 的小量得到 (6)，无需整个 $F$ 有齐次律。

## 逐个固定和的消去

固定 $l\in[5/2,7/2]$，仍取 $x,y,z>0$，$x+y+z=l$。用 (3)、(4)、(6) 作[幂下盖稿 (5)–(6)](power.md#三份差式的误差)的同一循环。具体 $Q(x,y,-z)-Q(-x,y,z)$ 等于 $2(C_y(x,z)-C_y(z,x))$，而 $Q(s,y,0)-Q(-s,y,0)=2s A_y(s)$。用 $Q_0$ 消掉及 $J$ 的小量，令 $u_x=l-2x$，$B_z=F(x,y,-z)$，得
$$
  u_x^2 B_z-u_z^2 B_x
      =-8y(x-z)\frac{(l-y)^2+y^2}{l^2}F(l-y,-y,0)+O_*(1).
$$
乘 $u_y^2$ 循环相加，得
$$
 \begin{gathered}
      (x-z)H_l(y)+(y-x)H_l(z)+(z-y)H_l(x)=O_*(1),\\
      H_l(y)=\frac{y((l-y)^2+y^2)}{2l^2}\,
                               (k-j)(l-y,y).
 \end{gathered}
$$
这里只需 $x/l,y/l,z/l\in[1/5,1/2]$。$H_l(l t)$ 在 $0<\Re t<1$ 全纯且内紧片一致有界，第一槽以共轭变量延拓，使用两份剪切谱的上盖及参考长度支撑。由 (5) 对角核验，在 $t=1/2$ 有二重零。由于前置二次因子，在 $(1\pm i)/2$ 各有一零点。

因此[幂下盖稿 (7)–(8)](power.md#两个非实零点)的两常数和 Taylor 论证给 $H_l(l t)=O_*(1)$，在 $t$ 的任何预定内紧片上一致，参数 $l$ 不参与取极限。反推实 $t$ 在 $[1/4,3/4]$ 有 $k(l(1-t),lt)=O_*(1)$。于是 $k$ 在 $(2,1)$ 的固定实矩形邻域有幂小量。由内紧片全纯上盖，它的任意固定阶导数在稍小实矩形仍有幂小量，用实有限差分及更高阶导数的一致上盖即可。证明 (1)。下一节用[能量差](gap.md)恢复 $B_X(1)$，不会让 $t$ 逼近零。

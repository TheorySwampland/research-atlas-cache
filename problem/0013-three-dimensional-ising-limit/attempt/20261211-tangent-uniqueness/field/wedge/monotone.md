# 全临界角下改变场单位

取任意有限自由零场铁磁图，$Q$ 是一站磁化 $m_o$ 或其非负线性组合。沿用[最优双曲线比较 (1)](hyperbola.md)、[双流删图 (2)](../../../20261211-conformal-locality/choice/magnetic/delete.md)及[同向稿 (3)](endpoint.md)的射线核。以下证明给[场单位导数问题](../sector/colour.md)的解析解，不要求四份电流的逐系数非负性。

## 结论

记
$$
 \begin{aligned}
     H(z)&=Q(z)-DQ(z)[z],\\
     T(f)&=Q(f)+H(f)/2,\qquad H_5(f)=T(f)-DT(f)[f],\\
     b&=\tfrac12,\qquad Y=\tfrac{\sqrt3}{2},\qquad
     c=\cos(\pi/6)=\tfrac{\sqrt3}2 .
 \end{aligned}
$$
对任意 $f_\pm\ge0$，令 $f=f_++f_-$，$z=e^{\mathrm i\pi/6}f_++e^{-\mathrm i\pi/6}f_-$。这恰是逐站 $|\Im z|\le(\Re z)/\sqrt3$ 的闭角域，$f=(\Re z)/c$。则
$$
   \boxed{\qquad
       \Re H(z)\ \ge\ c_0 H_5(f/\sqrt2),\qquad
       c_0=\frac{2}{3}\left(\frac{61}{8}-3\sqrt6\right)>0 .
       \qquad}                                                      \tag{1}
$$
因而对任意 $t\ge1$，
$$
 \boxed{\quad
   \Re\!\left(Q(z)-\frac{Q(tz)}t\right)
             \ge c_0\left(T(f/\sqrt2)-\frac{T(t f/\sqrt2)}t\right)
             \ge0 .
        \quad}                                                       \tag{2}
$$
在题定原格和实际切线的磁荷上，可按下文传递，非零源且 $t>1$ 时严格。不可能放大半角，因为单站有 $\tanh z-z\operatorname{sech}^2 z=2z^3/3+O(z^5)$。只需在任意 $\pi/6<\arg z<\pi/2$ 取充分小的非零源。

## 两次使用删图式

以下取 $Q=m_o$，$\Gamma_{oi}=\partial_iQ$。对一对固定标签 $i,k$，有不依赖复源 $w$ 的有限正测度 $\mu_{ikl}$，使
$$
       -\partial_k\Gamma_{oi}(w)
             =\sum_l w_l\int E(w)\,d\mu_{ikl}(E).
                                                                    \tag{3}
$$
每个 $E$ 是若干删图因子的积，形如
$$
       E(w)=\exp\left(-2\sum_\nu
            A_{G_\nu,D_\nu}(s_\nu w)\right),\qquad
                0\le s_\nu\le1,\quad D_\nu\le G_\nu .
$$
缺站的源丢弃。这里 $A_{G,D}=\log Z_G-\log Z_D$，两图各按自身零场归一。实际只需删站、删键，不要求在 (3) 中再减弱保留站的场。恒等式可在下面所用全部复源上使用。

为核对正权，先对协方差的双流删根式求导，
$$
 -\partial_k\Gamma_{oi}(w)
       =2G_{oi}\,E_C\left[e^{-2A_{G,G-C}(w)}
                           (m_k^G(w)-m_k^{G-C}(w))\right] .
$$
对括号内的磁化差，先补孤站。如果 $k$ 为补回的站，增加量是
$\tanh w_k=w_k\int_0^1\operatorname{sech}^2(s w_k)\,ds$，其指数因子用一站图和空图。其余逐条补键。在当前图 $G'$ 补 $uv$ 时，磁化对键的导数是 $\partial_k E_{G',w}\sigma_u\sigma_v$。按删图次式，它是非负权下 $e^{-2A_{G',D'}(w)}m_j^{D'}(w)$ 的和。最后把余图磁化写成
$$
         m_j^{D'}(w)=\sum_l w_l\int_0^1
                                      \Gamma_{jl}^{D'}(s w)\,ds .
$$
用协方差的删根式即得 (3)。这些测度只含有限站与键的有限区间积分和零场概率，总质量有限。零二点的项直接为零，不作条件化。

在实轴上记 $S_i(\beta)=\Gamma_{oi}(\sqrt\beta f)$，$\beta\ge0$。由[正实强度的完全单调性](../../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性)，$S_i$ 完全单调。下文只用 $-S_i'\ge0$、$S_i''\ge0$ 及 $S_i''$ 非增。对 $E$ 记 $E_0(\beta)=E(\sqrt\beta f)$。由 (3) 对 $\beta>0$ 有
$$
 \begin{aligned}
      -S_i'(\beta)&=\tfrac12\sum_{k,l} f_k f_l
                                       \int E_0(\beta)\,d\mu_{ikl},\\
       S_i''(\beta)&=\tfrac12\sum_{k,l} f_k f_l
                                      \int -E_0'(\beta)\,d\mu_{ikl}.
 \end{aligned}                                                       \tag{4}
$$

## 固定平方实部的弧

先假设每个站至多有一种标签，符号为 $\eta_i\in\{-1,1\}$，取
$$
      \zeta_i(y)=\sqrt{b+\mathrm i\eta_i y}=R(y)+\mathrm i\eta_i I(y),
      \qquad w_i(y)=f_i\zeta_i(y),\qquad 0\le y\le Y .
$$
平方根取正实部，$I\ge0$，$R\ge\sqrt b$。所有 $\zeta_i$ 的模相同，记为 $\rho(y)$。弧从 $\sqrt b f$ 到 $z$，对每站有 $(\Re w_i)^2-(\Im w_i)^2=b f_i^2$。

对 (3) 中每枚 $E$，
$$
       |E(w(y))|\le E_0(b),\qquad
       \left|\frac{d}{dy}E(w(y))\right|\le -E_0'(b).
                                                                    \tag{5}
$$
第一式正是[逐坐标双曲线 (1)](hyperbola.md)。对于一枚 $A(s w)$，其导数含 $s f_j/(2\rho)$ 乘以两图的磁化差。该稿 (3) 给差的模至多 $\rho/\sqrt b$ 倍的两图在 $s\sqrt b f$ 处的实差。因此
$$
 \left|\frac{d}{dy}A(s w(y))\right|
       \le\sum_j\frac{s f_j}{2\sqrt b}
                         \big(m_j^G-m_j^D\big)(s\sqrt b f)
       =\left.\frac{d}{d\beta}\right|_b A(s\sqrt\beta f).
$$
与第一式相乘即得 (5)。有限图的相关分母模都有共同正下盖，允许在这些有限测度下求导。

写 $G_i(y)=\Gamma_{oi}(w(y))$，则 (3) 给出
$$
      G_i'(y)=\frac12\sum_{k,l} f_k f_l
              \left(-\mathrm i\eta_k\frac{\zeta_l(y)}{\zeta_k(y)}\right)
                       \int E(w(y))\,d\mu_{ikl}.
$$
括号中的数模一。若两色相同，其实部为零。若相反，其实部为 $-y/\sqrt{b^2+y^2}\le0$。因此由 (4)–(5)，
$$
 \boxed{\quad
         |G_i'(y)|\le-S_i'(b),\qquad
          \Re G_i'(y)\le y S_i''(b),\qquad
          \Re G_i(Y)\le G_i(0).
       \quad}                                                       \tag{6}
$$
第二式只需在积分中先减 $E_0(b)\ge0$，误差模至多 $y(-E_0'(b))$。最后一式再用双曲线的协方差上盖。此处没有要求 $\Re G_i'$ 在整弧上逐点非正。

## 分部积分

沿实射线从零到 $\sqrt b f$，再沿弧到 $z$。把弧上 $Q$ 的一次导数分部积分，端点与 $DQ(z)[z]$ 抵消，得
$$
 \begin{aligned}
       \Re H(z)&=\sum_i f_i (B_i-C_i),\\
       B_i&=\int_0^{\sqrt b}2 r^2 \big(-S_i'(r^2)\big)\,dr,\qquad
       C_i=\int_0^Y\Re\big(\zeta_i(y)G_i'(y)\big)\,dy .
 \end{aligned}                                                       \tag{7}
$$
这里实轴部分在分部以前为
$\int_0^{\sqrt b} S_i(r^2)\,dr-\sqrt b S_i(b)$。

由 $S_i''$ 非增，
$$
 \begin{aligned}
       B_i&=L_i+W_i,\quad L_i=\frac{2 b^{3/2}}3(-S_i'(b)),\\
       W_i&\ge S_i''(b)\int_0^{\sqrt b}2r^2(b-r^2)\,dr
                            =J S_i''(b),\qquad J=\frac{4 b^{5/2}}{15}.
 \end{aligned}                                                       \tag{8}
$$
在 $C_i$ 中把乘 $\Re G_i'$ 的 $R$ 换成 $R-\sqrt b$，按 (6) 的末式只会增大积分。于是
$$
 \begin{aligned}
 C_i &\le
     \int_0^Y \big((R-\sqrt b)\Re G_i'-\eta_i I\Im G_i'\big)\,dy\\
     &\le (-S_i'(b))\int_0^Y I(y)\,dy
                  + S_i''(b)\int_0^Y y(R(y)-\sqrt b)\,dy
       =L_i+J_* S_i''(b).
 \end{aligned}                                                       \tag{9}
$$
两枚初等积分的常数是
$$
        \int_0^Y I(y)\,dy=\frac{2 b^{3/2}}3,\qquad
        J_*=\frac{\sqrt3}5-\frac{4 b^{5/2}}{15}
                                     -\frac{\sqrt b\,Y^2}2 .
$$
第一式用 $\Re(b+\mathrm iY)^{3/2}=0$。第二式用
$$
    \int y\sqrt{b+\mathrm i y}\,dy
       =-\tfrac25(b+\mathrm i y)^{5/2}
                    +\tfrac{2b}3(b+\mathrm i y)^{3/2}+\mathrm{const}.
$$
特别地 $0<J_*<J$，且
$$
              1-\frac{J_*}J=\frac{61}8-3\sqrt6>0 .
$$
合并 (7)–(9)，每站都保留 $B_i-C_i\ge(1-J_*/J)W_i$。这里的角度正好使一次导数项 $L_i$ 完全相消。

## 严格余量

置 $q(r)=Q(r f)$，则 $\sum_i f_i S_i(\beta)=q'(\sqrt\beta)$。故
$$
 \begin{aligned}
      \sum_i f_i W_i
           &=H(\sqrt b f)+\frac b3 q''(\sqrt b)
             =\frac23 H_5(\sqrt b f).
 \end{aligned}
$$
最后等式直接对 $T=Q+H/2$ 求导。因 $W_i\ge0$，(1) 成立。对正倍数 $t$ 分别微分 $Q(tz)/t$ 和 $T(t\sqrt b f)/t$，沿 $[1,t]$ 对 (1) 积分即得 (2)。

两种标签同站时，可以把每站拆成两站，原键接第一站，两站间接同一大正键，源分别加到两站。压差上盖保证复配分模至少一。送大键到无穷，有限自旋和只保留两站相等的项，(1) 与 (2) 的全部读数和导数收敛到原图所需值。零源站可任取标签。非负组合由线性性立即成立。

## 极限与选择

在固定原格有限支撑上先按自由耗尽传递。对实际磁切线用格胞积分、固定窗的指数矩及一至二阶导数的收敛，复分母模至少一。对固定非负探测窗，(1)–(2) 成立。按[远端读数 (1)–(3)](../../transport/charge.md)将探测窗送远并除以相应的零场二点，即得原格及实际切线的磁荷版。非负有界紧支体窗可由固定窗逼近，所用输入同[临界角插值](../sector/edge.md)。由[六点 (1)](six.md)及[五次射线核 (3)](endpoint.md)知非零正窗的 $H_5$ 严格正。有限图若探测站与源不连通，读数可为零，故不对所有图断言严格性。

对[角度接触稿 (5)](../sector/tangent.md)中的 $d_*(X,Y)$，(2) 说明可行常数集合若非空，即为 $[d_*(X,Y),+\infty)$。每个严格较大的单位在每个非零闭角域源上都有严格余量。这个结论没有确定最佳常数是否等于二点核给出的下界，也未解决 C。

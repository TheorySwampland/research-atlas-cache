# 任意窄的对数 Gaussian 平滑去掉端点校正

ising-10（t17r）内部稿。采用[单热波](heat.md)、[平衡稿 (1)–(5)](balance.md)的候选输入、两种不变测度和记号。这里保留回归测度总质量可能无穷的情形。点为沿 $\sigma_s$ 的导数，$s$ 是长度的对数。

## 结果

取任意 $\varepsilon>0$，以 $\psi_\varepsilon$ 表标准差 $\varepsilon$、均值零的实 Gaussian 概率密度。对
$$
           I(X)=\frac{\pi D(X)}{h_X(1)A(X)},\qquad
           I_\varepsilon(X)=\int_{\mathbb R}\psi_\varepsilon(s)
                                           I(\sigma_s X)\,ds ,
$$
有**普通**绝对可积性及
$$
 \boxed{\quad
      I_\varepsilon\in L^1(m),\qquad
      \int I_\varepsilon\,dm=\int G\,dm+
       \begin{cases}
          0 &\text{回归测度},\\
          \Delta_+-\Delta_- &\text{单条轨道}.
       \end{cases}
       \quad}                                                       \tag{1}
$$
$G$ 为[平衡稿](balance.md#结论)的逐点严格正项。式 (1) 的右边与宽度无关。没有给出 $\varepsilon\downarrow0$ 时一致的 $L^1$ 上盖。核心是
$$
   \boxed{\qquad
      \int_{\mathbb R}\psi(s)
           [\delta(\sigma_s X)-d(X)]\,ds\in L^1(m)
           \quad\big(\psi=\psi_\varepsilon\text{ 或 }\psi_\varepsilon'\big).
      \qquad}                                                      \tag{2}
$$
这里 $\delta$ 是用磁质量热核选择的根，$d=\nu-1/2$ 是用磁二点选择的根。只有两者之差的二次界时，不能直接用绝对值求和得到 (2)。

## 两种积分的换元

固定 $X$，令
$$
    H(s)=h_X(e^{2s}),\qquad K_*(s)=e^s K_X(e^s)/(2\pi),\qquad
    d=d(X),\qquad v(s)=u(\sigma_s X)-d ,
                        \quad u(X)=-h'_X(1)/h_X(1).
$$
于是 $(\log H)'=-2(v+d)$。由[平衡稿 (3)–(4)](balance.md#换到热窗选取的参数)和 $\dot d\in L^1\cap L^\infty$，
$$
         \|v(s)\|_{L^2(m)}\le C(1+|s|),\qquad
         \|d(\sigma_s X)-d\|_{L^1(m)}\le C |s|.                    \tag{3}
$$
常数允许依测度。用 $e^{-a}=\pi^{-1/2}\int_0^\infty t^{-1/2}e^{-t-a^2/(4t)}dt$，
$$
 \begin{aligned}
     K_*(s)&=\int p(b)H(s+b)\,db,\qquad
          p(b)=\pi^{-1/2}\exp[-b-e^{-2b}/4],\\
     p_d(b)&=Z_d^{-1}p(b)e^{-2db},\qquad Z_d=\int p(b)e^{-2db}db .
 \end{aligned}                                                       \tag{4}
$$
$Z_d$ 在所用正紧段上下有正界。两份根分别取 $Y=H,K_*$ 代入
$$
          \int_0^\infty k(l)
                \left[e^{-2\lambda l}Y(s-l)/Y(s)-1\right]dl=0 .
$$
$Y=K_*$ 时因已多乘一次长度，根正好为 $d(\sigma_sX)$。两种 $Y$ 都满足 $Y(s-l)/Y(s)\le C e^{2\delta_+ l}$。对 $K_*$ 用滑动幂，对 $H$ 用归一切线上的质量上盖和 $h(1)$ 的正下界，再按换元回到 $s$。$k(l)=2/\sqrt{e^{2l}-1}$，$2\delta_+<1/2$。

## 在一个共同参数处展开

令 $A_*=2\int_0^\infty l k(l)dl$，
$$
        V(s)=\frac{2}{A_*}\int_0^\infty
                         k(l)\int_{s-l}^s v(y)\,dy\,dl .
$$
两种根在**固定的 $d=d(X)$** 处有一阶式
$$
 \boxed{\begin{aligned}
        \delta(\sigma_s X)-d &= V(s)+R_H(s),\\
        d(\sigma_s X)-d &=\int p_d(b)V(s+b)\,db+R_K(s),\\
        \|R_H(s)\|_{L^1(m)}+\|R_K(s)\|_{L^1(m)}
                                     &\le C(1+|s|)^2 .
       \end{aligned}}                                                \tag{5}
$$

核对误差。写
$$
        r_s(a)=-2\int_s^{s+a} v(y)dy,\qquad
        E_s(a)=e^{r_s(a)}=e^{2da}H(s+a)/H(s).
$$
由 (3)，$\|r_s(a)\|_2\le C |a|(1+|s|+|a|)$。记 $d_{\min},d_{\max}$ 为根所处共同紧段的两端。$E_s(a)$ 在 $a\ge0$ 由 $e^{2da}$ 上盖，在 $a<0$ 由 $C e^{2da+2\delta_+|a|}$ 上盖。用
$$
  |e^r-1|\le |r|(1+e^r),\qquad
  |e^r-1-r|\le C r^2(1+e^r)
$$
即可按二次范数控制线性误差，按一次范数控制二次余项。若 $a=b-l,\ l\ge0$，则
$$
      p_d(b)(1+E_s(b-l))\le C e^{2\delta_+ l} p_*(b)
$$
可取 $p_*(b)=p(b)e^{(2d_{\max}+2\delta_+)|b|\mathbf1_{\{b<0\}}}$，具有全部多项式矩。此式先把 $p_d$ 的 $e^{-2db}$ 与 $E_s$ 的 $e^{2db}$ 相消，允许 $d$ 随 $X$ 改变。

对 $Y=H$，令 $B_Y(l)=e^{-2dl}Y(s-l)/Y(s)$，则 $B_H(l)=E_s(-l)$。对 $Y=K_*$，
$$
         B_K(l)-1=
             \frac{\int p_d(b)[E_s(b-l)-E_s(b)]db}
                  {\int p_d(b)E_s(b)db} .
$$
分母等于 $K_*(s)/(Z_d H(s))$，由换单位后一致上下界可知其逆有界。分母减一的二次范数至多 $C(1+|s|)$。分子的线性部分恰为 $\int p_d(b)\,2\int_{s+b-l}^{s+b}v(y)dy\,db$。除以分母时保留这个线性部分，新增余项由分母减一和线性部分的二次范数乘积控制。因 $k(l)e^{2\delta_+ l}$ 有全部多项式矩，得到
$$
 \begin{aligned}
   \int k(l)[B_Y(l)-1]dl &= A_* V_Y(s)+O_{L^1(m)}((1+|s|)^2),\\
   \int (1+l)k(l)\|B_Y(l)-1\|_{L^2(m)}\,dl &\le C(1+|s|),
 \end{aligned}
$$
其中 $V_H=V$，$V_K(s)=\int p_d(b)V(s+b)db$。在第二式中可直接对原分子两项各自减一，再用分母下界。

最后将根方程由 $d$ 展开到根。对参数的一阶导数在共同紧段有统一严格负上界，二阶导数一致有界。第二式给根减 $d$ 的二次范数至多 $C(1+|s|)$，且在 $d$ 处的一阶导数与 $-A_*$ 之差也满足此估计。二阶余项和一阶系数误差乘根差均按一次范数计，即得 (5)。

## 固定正宽度上的反演

用 $\widehat p_d(\xi)=\int e^{-i\xi b}p_d(b)db$，在 (4) 置 $t=e^{-2b}/4$ 得
$$
        \widehat p_d(\xi)=4^{i\xi/2}
           \frac{\Gamma(1/2+d+i\xi/2)}{\Gamma(1/2+d)} .
$$
故对 (2) 中每枚 $\psi$，由 $\widehat\eta_d=\widehat\psi/\widehat p_d$ 得 $\eta_d*p_d=\psi$。Gamma 函数无零点，由 Stirling 公式及固定小复圆的 Cauchy 估计，倒数的任一固定阶导数在实轴上至多为 $C(1+|\xi|)^C e^{\pi|\xi|/4}$，紧段 $d$ 一致。因 $\widehat\psi$ 有正宽度 Gaussian 衰减，$\eta_d$ 有全体一致的 Schwartz 半范数上盖，且关于 $d$ 连续。

在每个 $X$ 单独固定 $d=d(X)$，由 (5)
$$
 \begin{aligned}
    \int\psi(s)[\delta(\sigma_sX)-d]ds
       &=\int\eta_d(s)[d(\sigma_sX)-d]ds\\
       &\quad +\int\psi(s)R_H(s)ds-\int\eta_d(s)R_K(s)ds .
 \end{aligned}
$$
逐条换序可用 $v,V$ 一致有界。右侧由 (3)、(5) 和一致的 Schwartz 上盖属于 $L^1(m)$，得 (2)。

取 $J_\varepsilon(X)=\int\psi_\varepsilon(s)(\delta-d)(\sigma_s X)\,ds$。由 (2) 及 (3)，$J_\varepsilon,\dot J_\varepsilon\in L^1(m)$。后者用 $-\psi_\varepsilon'$，其积分为零。由不变性及单位段积分，$\int\dot J_\varepsilon\,dm=0$。故
$$
        I_\varepsilon=\int \psi_\varepsilon(s)B(\sigma_s X)ds
                                      +\dot J_\varepsilon ,
$$
对[平衡稿 (1)](balance.md#结论)用绝对可积换序即得 (1)。只在两份已绝对可积的项上对 $m$ 积分。这给等维返回、反向连接以及回归三者共同的严格正平均，仍缺真实标记桥上的反向控制。

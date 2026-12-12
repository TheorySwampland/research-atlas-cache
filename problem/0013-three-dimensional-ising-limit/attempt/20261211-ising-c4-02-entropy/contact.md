# 三维两光线在零动量和大动量的接触项

ising-c4-02，Lacia。引用 ising-c4-08 的 [核表示](../20261211-ising-c4-08-even-spectrum/parabola.md)、[余项](../20261211-ising-c4-08-even-spectrum/tail.md)、[有界剖面](../20261211-ising-c4-08-even-spectrum/ward/measure.md) 和 [色散式 (3)–(4)](../20261211-ising-c4-08-even-spectrum/ward/dispersion.md) 为条件输入。以下只需标量和自旋二的输出。采用伸缩不变概率、增广局域网和 $2du\,dv-dy^2$。此页中的 $q,r$ 是动量，$q_\kappa$ 是待消去的尾系数。

## 零质量边界值

沿用 $j f=J_j f$，$j=t,w,\ell$，$J_t^*J_t=J_w^*J_w=D I$。写
$$
 [u]_\pm=(J_t^*\pm iJ_w^*)u,\quad [u]_\ell=J_\ell^*u,\quad
 \nu(q)=I-\int e^{iqx}\mu(dx),\quad P=I-\mu(\{0\}).
$$
其中 $P$ 不要求是投影。记 $\Lambda=\sqrt\kappa$。在 $\Lambda>0$ 的局部谱带定义
$$
 Z=t1,\qquad
 v_r=t\frac{r^2}{M^2+r^2}-w\frac{Mr}{M^2+r^2},\qquad
 Z_r=Z-v_r,\qquad v_0=0.                                          \tag{1}
$$
具体地，$Z$ 是 $t H_0(\epsilon M)$ 在每个 $\Lambda>\delta$ 上的稳定值，其中 $H_0$ 为光滑紧支偶窗的余弦变换且 $H_0(0)=1$。由 [08 余项 (3)](../20261211-ising-c4-08-even-spectrum/tail.md)，
$$
 \mathbf1_{\Lambda>\delta} Z=-\tfrac12\mathbf1_{\Lambda>\delta}\ell1,
 \qquad \|\mathbf1_{\Lambda>\delta}Z\|^2=\pi q_\kappa/(8\delta).
$$
$Z_r$ 的表达只在正谱上使用。对任意 $r$，$v_r$ 是整个内部空间中的向量，$\|v_r\|^2=\pi D|r|/2$，在实轴连续。以下各式中 $Z_r$ 总被 $\kappa$ 或 $\nu(q)$ 作用，零空间不贡献。

对 $r\ne0$ 有
$$
 \begin{split}
 \|\kappa Z_r\|&\le C|r|^{-3/2},&
 \|\Lambda Z_r\|&\le C|r|^{-1/2},\\
 \|\nu(q)Z_r\|&\le C\min(|q|^{1/2},q^2 |r|^{-3/2}),&
 \|\nu(q)Z\|&\le C|q|^{1/2}.                                    \tag{2}
 \end{split}
$$
用三半阶核 $\mathcal H$ 和正弦核 $\mathcal S$ 在 $\Lambda>\delta$ 求 (1) 的值即可。参考长度变量为 $s$，置 $a=|r|$，则
$$
 Z_r=\sqrt{\pi/2}\left\{
        J_t\mathcal H[(s^{-1}+a)e^{-as}]
                  +J_w\mathcal S[r e^{-as}]\right\}.               \tag{3}
$$
等号按先截去 $s\le\delta$ 再投影的意义成立。确实，$\mathcal H\mathcal C$ 是 Hardy 平均减恒等算子，故 $t1$ 项给 $\sqrt{\pi/2}/s$。其余各项由余弦变换 $a^2/(M^2+a^2)\mapsto\sqrt{\pi/2}a e^{-as}$，及对长度求导。由参考投影比较逐层积分得前两条界。共同交换表示中 $|\nu(q)|\le\min(2,q^2\kappa/2)$，用 (3) 的尾上盖 $\|\mathbf1_{\Lambda>\delta} Z_r\|\le C\delta^{-1/2}$ 及 $Z$ 的同一上盖得其余两条。又 $\nu(q)/q^2\to\kappa/2$ 于 $\operatorname{Dom}\kappa$ 逐向量成立。对 (3) 这一结论仍可用，先去小长度部分，误差由 $\|\mathbf1_{0<\Lambda\le\delta}\kappa Z_r\|$ 一致控制。

## 不含多项式歧义的交换式

令 $v=q+r$。对 $qr\ne0$，有
$$
 \boxed{\begin{aligned}
  r^2[\nu(q)Z_r]_\ell &=q^2[\nu(r)Z_q]_\ell,\\
  \frac{(v+iM)^2}{q^2}[\nu(q)Z_r]_+ -C(r)
       &=\frac{(v-iM)^2}{r^2}[\nu(r)Z_q]_- -C(-q).
 \end{aligned}}                                                     \tag{4}
$$
这里 $C(0)=0$，对 $r\ne0$ 有
$$
 \boxed{\begin{aligned}
    [\nu(r)Z]_\ell&=\tfrac{r^2}2[\kappa Z_r]_\ell,\\
    C(r)&=\tfrac12(r+iM)^2[\kappa Z_r]_+
                     -\frac{(r-iM)^2}{r^2}[\nu(r)Z]_- .
 \end{aligned}}                                                    \tag{5}
$$
带 $M$ 因子的式子可先在输出质量的任一正紧带上读。

**证明。** 08 的减项波等于 $8 r^2 v_r$。在其色散式中将 $\mu(q)v_r$ 改成 $\nu(q)Z_r$，两者之差为 $v_r-\nu(q)Z$，乘上 $r^2$ 后仍只改变分离多项式。反向同理。由 (2)，标量式左减右在任一变量趋于无穷时至多平方根增长，另一变量固定。故它是一个 $q$ 函数与一个 $r$ 函数之和。两坐标轴上均为零，得第一行。

所用的分离次数缩减可如下验证。若一连续函数为两个有限次分离多项式之和，且每次固定另一变量时在无穷处增长为 $o(|x|^{n+1})$，对第一变量取去掉 $0,\ldots,d$ 次的插值余项，$d$ 盖住原次数和 $n$。所剩关于第二变量的多项式由增长至多 $n$ 次。故反序对第二变量取去掉 $0,\ldots,n$ 次的插值余项，得到关于第一变量次数至多 $d$ 的多项式，对第一变量用增长再降为 $n$。两个 $n$ 次插值余项算子的乘积于是为零。

对第二行，先不加 $C$ 项且乘回 $q^2 r^2$。增长至多 $O(|q|^{5/2})$ 或 $O(|r|^{5/2})$，故两次分离已足够。固定另一变量，在任一轴附近为 $O(|q|^2)$ 或 $O(|r|^2)$。可在各轴用保留函数值、零点一阶导数及一处非零值的二次插值，先对各自变量取通常插值来保证系数可微。除回 $q^2r^2$ 后得到
$$
 \frac{(v+iM)^2}{q^2}[\nu(q)Z_r]_+
       -\frac{(v-iM)^2}{r^2}[\nu(r)Z_q]_-=F(r)+G(q).
$$
沿 $q=-r$，由横向反射 $\nu(q)Z_r\mapsto\nu(-q)Z_{-r}$，两种输出互换，左边为零。因此 $G(q)=-F(-q)$。在固定 $r\ne0$ 下令 $q\to0$，(2) 后的强极限给 $G$ 在零点有极限。取 $C(r)=F(r)-F(0)$ 就得到 (4)–(5) 的自旋二式。标量式除以 $q^2$ 再取同一极限即可。

## 大动量剩下的极限

按 $L^{-1}\int_L^{2L}$ 记均值 $\operatorname{av}_q$。对每个固定 $r,s\ne0$，
$$
 \begin{split}
  C(r)-C(s)+[P(v_r-v_s)]_+
    =-\lim_{L\to\infty}\operatorname{av}_q\,
            q^2\left[\left(
                  \frac{\nu(r)}{r^2}-\frac{\nu(s)}{s^2}
                       \right) Z_q\right]_- .                      \tag{6}
 \end{split}
$$
极限在输出质量任一正紧带上强收敛。确实对 (4) 取 $r,s$ 两式相减，第一项的有理因子可由 (2) 去掉，均值在剩下的 $\nu(q)$ 上强趋于 $P$，且 $Z_r-Z_s=v_s-v_r$ 在正谱上成立。另一项 $(q+r-iM)^2$ 换作 $q^2$ 只损失 $O(L^{-1/2})$。这证明 (6)。

若对正质量紧带上的光滑测试 $f$ 有
$$
     \|\mathbf1_{0<\Lambda\le\delta}(J_t\pm iJ_w) f\|
                                 =O_f(\sqrt\delta),                \tag{7}
$$
则 (6) 右端为零，因而 $C(r)=-[P v_r]_+$。证明如下。共同交换表示和伸缩给 $\mu$ 关于 $x/\Lambda$ 的测度与长度变量独立，见 [08 径向传递](../20261211-ising-c4-08-even-spectrum/radial.md)。反向伸缩把 $Z_q$ 换成 $\sqrt q Z_1$，把 (6) 括号内的测度差乘 $q^2$ 换成
$$
         B_q=q^2\left(\frac{\nu(r/q)}{r^2}
                            -\frac{\nu(s/q)}{s^2}\right).
$$
故 $\|B_q Z_1\|\to0$，在 $\Lambda$ 的每段 $[\ell,2\ell]$ 上也成立，同时由 (3) 可用 $C\ell^{3/2}e^{-c\ell}$ 上盖。另一侧的测试在此段由 (7) 为 $O_f(\sqrt{\ell/q})$，任意大的 $\ell/q$ 可用原范数。乘积恢复 $\sqrt q$ 后仍能按二幂段求和，逐段趋零。令 $s\to0$ 给所称结论。若 $f$ 支在任意正紧带且 (7) 仅以稠密族成立，利用 (6) 的强收敛同样足够。

**核验边界。** (1)–(6) 为上游条件下的推导，未证明 (7)。只用小长度二阶矩不能把 $C(r)$ 直接认成 $-[P v_r]_+$，(2) 给 (6) 均值前的范数上盖尚有 $O(\sqrt q)$。即使 (7) 成立，仍需从交换等式排除 $q_\kappa>0$。

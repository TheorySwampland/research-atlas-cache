# 近常数的标记函数与记录平均

采用[梯度商 (1)–(6)](quotient.md)、c4-03 [随机测度微分 (1)–(6)](../../../20261211-ising-c4-03-even-channel/regular.md)、[小片负矩](../../../20261211-ising-c4-03-even-channel/mass.md)、c4-07 [全位置二次变差 (2)](../../../20261211-ising-c4-07-radial-comparison/review-heat/regular.md)、[二次位置谱隙 (1)](../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md)、本组[质量估计 (1)–(3)](density.md)及候选输入。$\rho(y)=1+|y|^2$，$B=D^*\rho D$ 按[完整有限能域](radial.md)取。写 $\|v\|_\rho^2=E\int\rho |v|^2dM$，$\mathscr V$ 是不变速的联合型域。用
$$
    \mathcal G_\rho(v)=E\iint \rho_y\rho_z
                  (|D_z v_y|^2+k(y,z)|v_y-v_z|^2) M_y M_z
$$
计量纯记录和位置跳能。它先在 $v\in\mathscr V$ 取值，允许无穷。此处不要求它就是全空间上某个特定的标记自伴实现的无势部分。

## 结论

对 $v\in\mathscr V$，$|v|\le1$，$\mathcal G_\rho(v)\le1$，有
$$
        \boxed{\qquad
          \inf_{m\in[-1,1]} \|v-m\|_\rho^2
                       \le C\,\mathcal G_\rho(v)^{1/4} .
                \qquad}                                             \tag{1}
$$
指数只取方便值，常数一致于实际切线。不施加哪一种记录可观测性的额外要求。因而沿切线变化的序列，位置差和记录差在此纯型下同时趋零就足够，不会遗留只依赖记录的随机指标。

## 固定小片

取确定 $0\le\chi\le1$ 光滑紧支，在原点附近等于一，置
$$
       Z=\int\chi(y) M_y,\qquad Y_z=\int\chi(y)|c_H(y,z)| M_y .
$$
常数可依赖该片。下列各项一致于实际切线，
$$
 \begin{gathered}
      E[Z^{-q}+M(\rho)^q]<\infty,\qquad
      E\int\rho_z (1+Y_z)^q M_z<\infty\quad(1\le q<\infty),\\
      k(y,z)\ge c_0>0,\qquad |c_H(y,z)|^2\le C k(y,z)
                    \quad(y\in\operatorname{supp}\chi,\ z\ne y).    \tag{2}
 \end{gathered}
$$
第一项对 $Z$ 用固定片的负矩，对 $M(\rho)$ 用[权能量高矩 (5)](flux.md)。若 $z$ 在固定扩大紧片，末行由[双点核 (2)、(4)](../../../20261211-ising-c4-05/energy/kernel.md)及固定距离处的逐图样比较得出。此时还有
$$
          \sup_z Y_z\le C_\eta U\sum_{j\ge0}2^{-j(p-1-\eta)}
$$
其中 $z$ 限在该紧片，$0<\eta<p-1$，$U$ 具有所有固定有限阶的一致矩。事实上在 $l=2^{-j}$ 环内，$|c_H|\lesssim w_l(z)^{-1}$，质量至多 $C U l^{-1-\eta} w_l(z)^2$，$w_l(z)\lesssim l^p$，见[质量估计 (1)–(3)](density.md)。网格最大值可用高阶矩支付 $l^{-\eta}$，再对各档求和。尺度较大时可用固定片的 $M$ 质量。若 $z$ 在远处，$k\asymp1$、$|c_H|\lesssim1$。确实在[全平面尾的分离两端](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)中 $y$ 离原点有固定上盖，低根至 $H$ 的两份分母分别与近处振幅 $U$、远处振幅乘中间段 $V W$ 可比。两根协方差与 $U V W$ 可比，三点截断至多 $C U V W$，下盖由[贴壁两端比较](../../../20261211-ising-c4-05/wall.md)的逐图样版本。故此处 $Y_z\le C Z$。证明 (2)。

## 把标记位置积分掉

令 $0<\delta<1$，
$$
           s_\delta(\xi)=\frac{1}{Z+\delta}\int\chi(y)v_y M_y .
$$
它满足 $|s_\delta|\le1$ 且
$$
  \|v-s_\delta\|_\rho^2
      \le C\left(\delta^{-1}\mathcal G_\rho(v)+\delta^2\right).
                                                                      \tag{3}
$$
在 $z$ 处，将差拆成 $\int\chi(y)(v_z-v_y)M_y/(Z+\delta)$ 及 $\delta v_z/(Z+\delta)$。首项平方用 Cauchy、$Z/(Z+\delta)^2\le1/\delta$、(2) 的 $k$ 下盖；次项用 (2) 的负矩即可。

标量 $s_\delta$ 属于 $\operatorname{Dom}\sqrt B$，有
$$
  \begin{split}
   D_z s_\delta
      &=\frac{1}{Z+\delta}\int\chi(y)D_z v_y M_y\\
      &\quad+\frac{2}{Z+\delta}\int\chi(y)(v_y-v_z)c_H(y,z)M_y\\
      &\quad+\frac{2(v_z-s_\delta)}{Z+\delta}\int\chi(y)c_H(y,z)M_y .
  \end{split}                                                        \tag{4}
$$
先对标记代数成立，由[测度梯度 (1)](../../../20261211-ising-c4-03-even-channel/regular.md)及乘积法则。对一般有界 $v\in\mathscr V$，取统一有界的代数逼近，允许先作平滑截断；截断后可在有限个预测坐标及位置上作一阶多项式逼近并支在共同紧片。先在不变速的型中传递。首项用 $Z/(Z+\delta)^2\le1/\delta$，第二项用 (2) 的 $|c_H|^2/k$ 和同一不等式，故都随型逼近在二次中收敛。$s_\delta$ 本身由 Cauchy 在无权二次中收敛。第三项用 (2) 的矩及有界性传递。这样由 $D$ 的闭性确认 (4)，未要求代数在带 $\rho$ 的纯型中稠密。

现在用带 $\rho_z$ 的范数测量 (4)。前两项的范数平方之和至多 $C\delta^{-1}\mathcal G_\rho(v)$。末项用 Cauchy 和 $|v_z-s_\delta|\le2$，范数平方至多
$$
             C\|v-s_\delta\|_\rho
                      \left(E\int\rho_z Z^{-4}Y_z^4 M_z\right)^{1/2}
             \le C'\|v-s_\delta\|_\rho .
$$
于是 $s_\delta$ 在完整有限能域。取 $\delta=\mathcal G_\rho(v)^{1/3}$，零值情形令 $\delta$ 趋零，得
$$
         \|v-s_\delta\|_\rho^2\le C\mathcal G_\rho(v)^{2/3},\qquad
         \|\sqrt B s_\delta\|_2^2\le C\mathcal G_\rho(v)^{1/3}.
$$
二次位置谱隙给 $\operatorname{Var}_\pi(s_\delta)\le C\mathcal G_\rho(v)^{1/3}$。在 $\|s_\delta-E s_\delta\|_\rho^2=E[M(\rho)|s_\delta-E s_\delta|^2]$ 用 $M(\rho)$ 四次矩及差的有界性，得 $C\mathcal G_\rho(v)^{1/4}$，证 (1)。

## 撤去二次位置速度的上截断

应用时先固定一条切线。设 $a,b$ 是两份中心化的二次空间向量，在 $\operatorname{Dom}\sqrt B$，$D a,D b\ge0$，$\|a\|_2+\|b\|_2\le C$。记
$$
    a'=e^{-B} a,\qquad b'=e^{-B} b,\qquad
    G=D(a'+b'),\qquad V=D(a'-b').
$$
考虑一列这样的切线和向量，另设 $0\le\lambda\le C$，且每列余量
$$
          \eta=\|(B-\lambda)a\|_2+\|(B-\lambda)b\|_2
                    \longrightarrow0 .                              \tag{5}
$$
故这里 $a,b$ 还属于 $\operatorname{Dom} B$。令 $r=V/G$，零点取零。则 $G\ge0$、$|V|\le G$，并可沿序列取 $\delta_n\downarrow0$ 使
$$
      \boxed{\quad
         \inf_{s,t\in[-1,1]}
            \big(\|l_{\delta_n}(G)-s\|_\rho+
                \|l_{\delta_n}(G)r-t\|_\rho\big)\longrightarrow0 .
           \quad}                                                     \tag{6}
$$
注意 $\rho$ 无上截断。为证，先用 $f_N=1+\min(|y|,N)^2$，取 $a'_N=e^{-B_{f_N}}a$、$b'_N=e^{-B_{f_N}} b$。由[椭圆标记传递 (2)](elliptic.md)，相应 $G_N,V_N$ 有正性及支配，且
$$
    \|(K_{f_N}-\lambda)D a'_N\|_{f_N}
       =\|\sqrt{B_{f_N}}(B_{f_N}-\lambda)e^{-B_{f_N}}a\|_2 .
$$
对 $b$ 同理。令 $N\to\infty$，由递增型强预解收敛和有界连续谱函数，右边趋于 $\|\sqrt B e^{-B}(B-\lambda)a\|_2\le C\eta$。并且 $D a'_N\to D a'$ 在 $L^2(\mu)$ 强收敛。确实 $\sqrt{f_N}D a'_N$ 总范数由谱演算收敛到 $\|\sqrt\rho D a'\|$，弱极限由 $D$ 的闭性在每一紧片识别，故强收敛，乘 $f_N^{-1/2}$ 即可。因此 $G,V$ 有同一正性及支配。

固定 $\delta$。两枚函数 $l_\delta(G_N)$ 与 $l_\delta(G_N)V_N/G_N$ 在无权标记二次空间强收敛，因为它们在闭锥上 Lipschitz。由[商估计 (3)–(6)](quotient.md)，两枚的 $\mathcal G_{f_N}$ 上极限都至多
$$
       C\frac{1+\eta/\delta}{\log(1/\delta)^2}+C_\delta\eta .
$$
所以两枚在无权 $\mathscr V$ 中有界。对每个固定有限截断 $f_M$，$\mathcal G_{f_M}$ 的弱下半连续性给同一上盖，再取 $M\uparrow\infty$，由非负积分得到两份真正的 $\mathcal G_\rho$ 上盖。这一步在**每条切线内**完成。沿原序列用 (5) 取足够慢的 $\delta_n\downarrow0$，再用 (1)，证 (6)。并未给有界截速 $B_{f_N}$ 使用整平面统一谱隙。

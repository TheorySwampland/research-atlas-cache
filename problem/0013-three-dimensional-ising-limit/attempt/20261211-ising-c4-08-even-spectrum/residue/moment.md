# 一般联络下由自旋矩推出位置矩

采用[质量差稿](phase.md)的候选输入和任一等价域条件，特别 $T v_1\in\mathscr X_2$，$T=iC$。另用 02 [指数波扣除 (1)、(2)、(8)](../../20261211-ising-c4-02-entropy/infinite/free.md)及本端[标量右逆 (1)–(2)](inverse.md)、[角梯度提升](../ward/lift.md)的条件结论。允许 $m(S)=\infty$。**不预设 $Cd=0$，也不把高质量主项 $e$ 当作 $d$ 的三半阶像。** 以下只给一个方向的矩推论。

## 结论

记 $a_j=\|\mathbf1_{\{S=j\}}e\|^2$，$S$ 在此为自旋。$d\ne0$，令 $Y$ 按 $d_0=d/\|d\|$ 的无量纲位置边缘律 $\rho$ 取样，$X=|Y|$。$\rho$ 是偶概率，$\mathbb E X^2=1$。如[角域稿](angle.md)，$L_A=\sqrt{1+A}$。有
$$
 \boxed{\begin{aligned}
    &\int_{[1,\infty)} \frac1{1+\log t}\,
                       d\|\mathbf1_{\{L_A\le t\}}Td\|^2<\infty,
            \qquad d\in\bigcap_{0<\epsilon<1}\operatorname{Dom}A^{1-\epsilon},\\
    &\sum_j |j|^\alpha a_j<\infty
                 \quad\Longrightarrow\quad
                      \mathbb E X^{2+\alpha}<\infty
                           \qquad(0<\alpha\le1).
 \end{aligned}}                                                     \tag{1}
$$
第一行左侧用各有限角窗上的向量读数，$Td$ 起初只在 $\mathcal N_{-1}$。端点前提等价于 $R(s):=s^2 N_1(s)-e\in L^2(ds;\mathcal W)$。在该端点还有
$$
   \boxed{\quad
   \|R\|^2\ge
      \frac{\pi^2}{6}\|d\|^2
        \left(\mathbb E X^3-\mathbb E\!\left[
                       \mathbf1_{\{YY'>0\}}\min(X,X')^3\right]\right).
           \quad}                                                  \tag{2}
$$
$Y'$ 为同一角谱点的第二个条件独立样本，$X'=|Y'|$。在 $Cd=0$ 的有限片上，另有[换轴临界矩](../crest/moment.md)同时给两个端点矩的有限性。本页没有在一般情形推导自旋矩有限。

## 对数权的角域

置 $c=\sqrt{\pi/2}\,d$。仍用 $v=v_1,\ z=Z_1=c/\lambda-v$，下文的大长度均指真长度。先证明某个 $\gamma>0$ 有
$$
        \int_1^\infty e^{2\gamma\lambda}
                          \|Tz(\lambda)\|_{\mathcal N_{-1}}^2d\lambda<\infty .
                                                                    \tag{3}
$$
这里必须先扣掉自由剪切波。由 02 指数波扣除，存在角图局部平方可积的 $u$，以及 $k,l\in\mathcal N_{-1}$，满足
$$
    (\mathcal L+\lambda^2)u=\phi k+(2\lambda+1)\phi l,\qquad
       Tz=Tu-\phi l,\qquad \phi=\sqrt2 e^{-\lambda}.
$$
其中 $\mathcal L=-D^2+D+A-1/4-2T(D-1/2)$，$D=\lambda\partial_\lambda$。第二式按该稿的 $u_h=z_h+\phi c_h$ 和 $Tc_h\to l$ 得出。确实先在正长度紧带和紧中心上使用 $TQ_h=Q_hT+Q_{\dot h}$，中心窗在所取支撑开邻域最终恒一。此处 $Tz$ 也可直接由 $Tc/\lambda-Tv$ 定义，两者在局部测试上一致。由该稿 (8) 与本端右逆稿 (2)，$u,Du$ 在长端都具有底空间指数二次尾。

取实光滑二幂环截断 $\chi$，支在 $[L/2,4L]$，$L\ge2$，在 $[L,2L]$ 恒一，各对数导数一致有界。写 $g=\chi u$。按 $d\lambda$ 取实配对，
$$
 \Re\langle g,(\mathcal L+\lambda^2)g\rangle
      =\|Dg\|^2-\tfrac54\|g\|^2+\|\sqrt A g\|^2
                           -2\Re\int T(g,Dg)d\lambda+\|\lambda g\|^2 .
$$
联络项的绝对值去掉系数二后至多 $\|\sqrt A g\|\,\|(D+1/2)g\|$，用 02 指数波稿 (6) 即可。右端方程的截断交换项中 $-2(D\chi)Tu$ 与 $g$ 的实配对为零。其余项由 $u,Du$ 和右端的指数尾控制，故 $\|\sqrt A g\|^2\le C e^{-\gamma_0 L}(1+\|\sqrt A g\|)$。对各环求和并用 $T:\mathcal N_1\to\mathcal N_{-1}$ 有界即得 (3)，$\gamma$ 取充分小的正数。

现在在每个 $\lambda\ge1$ 只取角窗 $P(\lambda)=\mathbf1_{\{L_A\le e^{\gamma\lambda}\}}$。由 $Z=z+v$，
$$
 \int_1^\infty\lambda^{-2}\|P(\lambda)Tc\|^2d\lambda
     \le2\|Tv\|^2+
       2\int_1^\infty e^{2\gamma\lambda}\|Tz(\lambda)\|_{\mathcal N_{-1}}^2d\lambda .
$$
对左边用 Tonelli，每个谱点 $t$ 的权为 $1/\max(1,\gamma^{-1}\log t)$。这给 (1) 第一行，角域结论另用 $(A-9/4)c=-3Tc$。

## 自旋和质量

用 $\mathscr G^\theta=\operatorname{Dom}(1+\mathsf M^2)^{\theta/2}$，负指标为关于底空间的图对偶。对 $0<\alpha\le1$，置 $\epsilon=(1-\alpha)/2$。由[质量差式 (1)](phase.md)及 $R_0 e=e$，
$$
     R(s)=\big(e^{2iS\arctan(1/s)}-I\big)e+
                         R_1(s)E_1(s)-N_1(s),\qquad E_1\in L^2 .
$$
故
$$
             \sum_j |j|^\alpha a_j<\infty
                        \quad\Longleftrightarrow\quad
                                   R\in\mathscr G^{-\epsilon}.
                                                                    \tag{4}
$$
确实对 $|j|\ge1$，$s\ge1$ 的逐行积分权
$$
        \int_1^\infty s^{\alpha-1}
                  \left|e^{2ij\arctan(1/s)}-1\right|^2ds
$$
至多 $C_\alpha|j|^\alpha$，因为平方因子至多 $C\min(1,j^2/s^2)$。下界只积 $2|j|\le s\le4|j|$，相位离开 $2\pi\mathbb Z$。$s<1$ 时图对偶权有界。特别 $\alpha=1$ 得普通二次空间。

先设 $0<\alpha<1$。记 $H_*=1+\mathsf M^2$，[角域稿 (4)](angle.md)的 $\Gamma$ 从底空间到 $\mathcal N$ 有界，亦从 $\mathscr G^1$ 到 $\mathcal N_{1/2}$ 有界。Hilbert 空间插值得 $\Gamma:\mathscr G^\epsilon\to\mathcal N_{\epsilon/2}$。例如在两侧有限谱窗上对 $L_A^{z/2}\Gamma H_*^{-z/2}$ 用三线定理，再去窗即可。由 (1) 第一行，$Tc\in\mathcal N_{-\epsilon/2}$，故[角域稿 (6)](angle.md#端点和对偶)给出
$$
                   e-H_*v_c\in\mathscr G^{-\epsilon}.
$$
因此在 (4) 的条件下，$F=N_1-v_c$ 满足
$$
    \mathsf M^2 F=R+e-H_*v_c+v_c\in\mathscr G^{-\epsilon},\qquad
                     F\in\operatorname{Dom}\mathsf M^{(3+\alpha)/2}.
                                                                    \tag{5}
$$
当 $\alpha=1$ 时左边不直接作此断言。此时用下面的循环压缩先消去 $e-H_*v_c$。

## 循环方向

令 $\mathcal N_0$ 为 $\nu(g)$ 在 $d_0$ 上的交换循环闭包，本节下标 $0$ 只表示这个子空间。在[角梯度稿 (1)](../ward/lift.md)的循环表示中，$d_0=1$，$\omega$ 表角谱点，$\mathbf E_\omega$ 为条件平均，$\mathcal K_{\rm cyc}=L^2(d\lambda;\mathcal N_0)$。$H_{\rm cyc}$ 为压缩的闭型算子 $-\partial_\lambda^2+(2+L)/\lambda^2$。该稿的梯度提升记作 $\mathscr T$，以区别于联络 $T$。

$N_1,v_c$ 及 $F$ 在这个压缩型域中，见[质量差稿末节](phase.md#主项的严格代价)。若 $0<\alpha<1$，由 (5) 及[角梯度稿的压缩方向](../ward/lift.md#压缩的方向)，
$$
                F\in\operatorname{Dom} H_{\rm cyc}^{(3+\alpha)/4}.
                                                                    \tag{6}
$$
具体用 $x^2/(x+t)$ 的压缩上盖，乘 $t^{(3+\alpha)/2-2}$ 后对 $dt$ 积分，常数约掉给该幂。若 $\alpha=1$，则由 $R\in L^2$，在任一压缩型测试上
$$
       H_{\rm cyc} F=P_{\rm cyc}R+v_c,\qquad
          P_{\rm cyc}\text{ 为 }\mathcal K_{\rm cyc}\text{ 的正交投影}.
                                                                    \tag{7}
$$
因为 $e-H_*v_c$ 按型消去全部这些测试。它等于 $-2\Gamma^*Tc$，而 $Tc$ 与位置乘子作用在 $c$ 后的所有向量虚实两个配对都为零，见[循环压缩 (1)](../ward/cyclic.md)。先取紧支光滑张量及乘子多项式，随后按图稠密性推广。故 $F$ 在 $H_{\rm cyc}$ 算子域中，(6) 仍成立。

## 读出矩

设 $x=|y|$，
$$
 A_*(u)=\frac u2\log\frac{1+u}{|1-u|},\qquad
 K(s,y)=y\big(A_*(s/x)-1\big)+i\frac{\pi s}{2}\mathbf1_{\{s<x\}},
                      \qquad K(s,0)=0 .
$$
按[角梯度提升 (2)](../ward/lift.md)取 $m=2+\alpha$，其允许范围的下端可扩至 $2$，见[临界矩稿 (5) 的说明](../crest/moment.md#离零剖面的两个界)。由 (6) 得
$$
           \int_0^\infty s^{\alpha-1}
                     \|s^2\mathcal H\mathscr T F(s)\|^2ds<\infty,
                                                                    \tag{8}
$$
其中 $\mathcal H$ 为三半阶变换。在此变换中有
$$
       \frac{s^2\mathcal H\mathscr T F(s)}{\|d\|}
                = K(s,y)-\mathbf E_\omega K(s,Y)
                                  +\frac{y}{1+s^2}.                 \tag{9}
$$
为核实常数，对 $N_1$ 作提升得到
$$
       \mathscr T N_1=\sqrt{\pi/2}\,\|d\|\,
        \left(\frac{1-e^{i\lambda y}}{\lambda y}
             -\mathbf E_\omega\frac{1-e^{i\lambda Y}}{\lambda Y}\right).
$$
由提升稿的 $1,y$ 正交分解，第一项 $y N_1$ 与积分梯度恰好补齐上式。在零点用连续值。按[三阶提升稿 (3)–(4)](../ward/gain.md#两个分量的变换)逐 $y$ 变换，条件常量自动扣除，得到 $K-\mathbf E_\omega K+y$。而 $\mathscr T v_c=y v_c$，其三半阶变换为 $y\|d\|/(1+s^2)$，由[角域稿](angle.md)中 $\psi_c$ 的微分式与三半阶变换 $\mathcal H[\sqrt{\pi/2}/\lambda]=1$ 即得，故有 (9)。这些计算先在正质量紧支光滑测试上作，长度侧对偶测试在两端有 $O(\lambda^2)$ 与迅降上盖。$K$ 在任一正质量紧段平方可积，因为 $x$ 大时只需二阶矩，小端衰减，中段的对数奇性关于 $s$ 局部平方积分一致有界。无需预设三阶矩。

对每个 $y$，
$$
   \left(\int_0^\infty s^{\alpha-1}|K(s,y)|^2ds\right)^{1/2}
                  =C_\alpha x^{1+\alpha/2},\qquad
                 0<C_\alpha<\infty .
$$
这是 $s=xu$ 的直接换元。由条件二阶矩为一、Minkowski，条件常量项在 (8) 所用范数中一致有界，$y/(1+s^2)$ 亦然。故 (8)–(9) 推出 $\mathbb E X^{2+\alpha}<\infty$，完成 (1)。

最后在 $\alpha=1$ 时，对 (7) 的 $v_c$ 项可精确扣除。因为 $H_{\rm cyc}$ 在常角方向为三半阶算子，$\mathscr T$ 在这份方向只乘 $y$，变换后 $s^2\mathcal H\mathscr T$ 在该分量的范数恰等于 $H_{\rm cyc}$ 的范数。其余角方向在提升后与全局 $y$ 方向正交。于是
$$
      \|R\|^2\ge\|P_{\rm cyc}R\|^2
        \ge \|d\|^2\int_0^\infty
                       \mathbb E|K(s,Y)-\mathbf E_\omega K(s,Y)|^2ds .
$$
由[高能稿 (2)](../crest/energy.md#角梯度的下界)的 Hilbert 变换计算，右端正是 (2)。这一步只引用实虚部积分恒等式，不引用该稿的 $Cd=0$。

**限制。** (1) 尚未给出反方向，也没有控制 $a_j$ 的临界尾。若只给 $Tv_1\in L^2$ 而不给 $Cd=0$，高质量表示中 $e$ 与 $E_1$ 未知逐质量正交，不能直接沿用有限片[临界矩稿 (3)](../crest/moment.md)的相位损失计算。

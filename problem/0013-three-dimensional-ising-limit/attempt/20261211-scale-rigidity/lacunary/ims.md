# 零质量初值的长度截断和磁端变分

采用主端[全重数零质量 (1)–(3)](../sphere/rest.md)和[双楔初值 (1)](../sphere/initial.md)、02 [内部二次型 (1)–(3)][internal]、t16w [单磁质量与长度支撑 (1)–(2)][scalar]及相应候选前提。本页只需这些输入给出的如下数据，不要求确定历史上盖的来源。

* $M,\Lambda$ 是光向内部二次空间 $\mathcal K$ 的质量与长度，$I:L^2(d\rho_X)\to\mathcal K$ 是单磁等距嵌入，$MI=I m$。$\mathfrak m(v,w)=\langle Mv,Mw\rangle$，内积对第二槽线性。
* $C$ 是长度局部二次向量，即 $C_L=\mathbf1_{\Lambda\le L}C$ 相容，并有 $\|C_L\|\le C_0(1+L)^b$ 对某个固定有限 $b$ 成立。对偶配对至少在长度图 $\operatorname{Dom}(1+\Lambda)^d$ 上成立，$d>b$ 足够大。
* 对任意偶 Schwartz 窗 $\phi$ 以及紧长度支撑的 $w$，
$$
      \langle\phi(M)w,C\rangle=\overline{\phi(0)}\langle w,C\rangle,
          \qquad \langle I\phi,C\rangle=\kappa\overline{\phi(0)} .
$$
主端无穷远源规范 $\kappa=1/(2\sqrt{2\pi})$，下文任意实 $\kappa>0$ 均可。另用 $\cos(tM)$ 在长度上速度一。若采用变化起点，须另给这些数据，不在本页交换弱极限。

## 局部调和

令 $d\nu(S)=d\|C_S\|^2$，零点质量按跳量计。则
$$
         W:L^2(d\nu)\to\mathcal K,\qquad Wg=g(\Lambda)C
$$
是等距映射，先对紧支阶梯函数定义。对任给 $L>0$，存在紧长度支撑的 $v$，属于全部 $\operatorname{Dom}M^j$，使
$$
      \boxed{\qquad
          \mathbf1_{\Lambda\le L}v=C_L,\qquad
          \mathbf1_{\Lambda\le L} M^2v=0 .
          \qquad}                                                  \tag{1}
$$
取 $\phi$ 实偶 Schwartz，$\phi(0)=1$，Fourier 支撑在 $[-1,1]$。令 $v=\phi(M)C_{L+2}$。用长度不超过 $L$ 的任意二次向量测试，$\phi$ 和 $m^2\phi$ 的 Fourier 支撑相同或更小，由速度一可将 $C_{L+2}$ 换为 $C$，得到 (1)。同理 $v$ 的长度至多 $L+3$。此外两枚质量型域向量若长度支撑有正间隔，则 $\mathfrak m$ 配对为零，用 $2(1-\cos(tM))/t^2$ 在型中趋于 $M^2$ 即得。

## 径向质量型

对光滑紧支偶函数 $g,h$ 有
$$
 \boxed{\qquad
           Wg\in\operatorname{Dom} M,\qquad
           \mathfrak m(Wg,Wh)=
                 \int_{[0,\infty)}\overline{g'(S)}h'(S)d\nu(S).
            \qquad}                                                \tag{2}
$$
这里的导数是对长度，不是对其平方。结论包括复交叉项。

具体地写 $R=\Lambda^2$，$D_0=[M^2,R]$ 由 02 型公式定义。对实光滑紧支函数 $F,G$ 有
$$
 \begin{aligned}
        [M^2,F(R)]&=F'(R) D_0-4 R F''(R),\\
        [G(R),[M^2,F(R)]]&=8 R G'(R) F'(R).
 \end{aligned}                                                     \tag{3}
$$
均为 $\operatorname{Dom} M\cap\operatorname{Dom}\Lambda$ 的连续型。首式用 02 [内部型 (3)][internal]先对 $e^{iuR}$ 验证，再作 Fourier 积分。共轭在交图上的范数至多线性增长。次式用两次指数的计算，或按 (3) 首式取差。半轴上光滑且紧支的 $F$ 可向负半轴作光滑延拓。$g(S)=F(S^2)$ 的写法对偶光滑函数适用，由零点的偶 Taylor 展开。乘子在这里只用到固定有限阶光滑性，亦可由 Taylor 多项式接上负半轴截断再磨光。

取 (1) 的 $L$ 超过所有支撑，$Wg=g(\Lambda)v$。在 $v$ 上用 (3) 次式，同槽 $M^2 v$ 项为零，故得 (2) 的实平方和实极化。为排除实函数的虚交叉，令 $J'=F G'-G F'$，$J$ 在半轴无穷端为零。按 (3) 首式，
$$
        F(R)[M^2,G(R)]-G(R)[M^2,F(R)]=[M^2,J(R)] .
$$
该式在 $v$ 上的期望为零，再用 (1)，得到两种次序的质量型配对相等。由此证 (2)。按 (2) 的两范数闭包可用于紧支且在零附近常数的逼近及下文指数下降的试探。

## 磁端的最小能量

记 $I1$ 是 $\operatorname{Dom}M$ 的反对偶或相应线性泛函，按
$$
         \langle I1,w\rangle=\int (I^*w)(m)\,d\rho_X(m)
$$
取值。因 $\int(1+m^2)^{-1}d\rho_X<\infty$，配对连续。取实偶 Schwartz 函数 $\chi$ 满足 $\chi(0)=1$，Fourier 支撑在 $[-1,1]$。则 $I[\chi(m/n)]$ 在质量图反对偶中趋于 $I1$，且按[单磁支撑 (2)][scalar]长度至多 $1/n$。故对紧支、零附近常数的 $g$，
$$
                      \langle I1,Wg\rangle=\kappa g(0).             \tag{4}
$$
同样 $I1$ 对任何长度离零的质量型域测试消失。(4) 可传至按 (2) 两范数收敛且零点值收敛的极限。

对 $t>0$，令
$$
    r_t(m)=\frac{t^2}{t^2+m^2},\qquad
    V_t=I r_t,\qquad n_X(t)=\int r_t\,d\rho_X,\qquad
    \|w\|_t^2=\|Mw\|^2+t^2\|w\|^2 .
$$
$V_t$ 在质量型域中，$(M^2+t^2)V_t=t^2 I1$ 按型成立，$\|V_t\|_t^2=t^2 n_X(t)$。在上文闭包内取 $g(0)=1$，则
$$
 \boxed{\quad
    \int\big(|g'|^2+t^2|g|^2\big)d\nu-
                   \frac{\kappa^2 t^2}{n_X(t)}
           =\left\|Wg-\frac{\kappa}{n_X(t)}V_t\right\|_t^2 .
       \quad}                                                      \tag{5}
$$
只须在 (2)、(4) 中展开平方。特别，右边还控制 $V_t$ 到整个闭空间 $\operatorname{Ran}W$ 的二次距离。即使 $C$ 在完整空间有许多额外重数，(5) 也不丢弃这些方向。

此式给能量下盖，不给上盖。下一页[单半径取等](bessel.md)给一族指定的实试探，其中只要一枚取等便可辨认整场。

[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md

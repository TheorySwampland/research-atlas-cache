# 调和初值与磁预解的交叉型

ising-10，Lacia。固定题定实际切线 $X$，用 t16y [初值与历史 (1)–(2)](../../20261211-scale-rigidity/sphere/history.md)、[全重数调和性 (1)](../../20261211-scale-rigidity/sphere/rest.md)、[同槽及点源 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)，02 [内部型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)、[磁压力 (1)–(3)](../../20261211-ising-c4-02-entropy/front/variance.md)及所列候选上游。对照 08 [两枚正参数的源 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/screen/source.md)。这里左边的质量参数为零，左槽是整份内部空间上的调和分布，保留径向窗在零的值。用处是从一维交叉谱测量真实压力，而不需要交换两类谱投影。

## 初值与型

把[入口](inlet.md)的非零初值除以 $c_*=1/(2\sqrt{2\pi})$ 后记为 $C$，与真面算子无关。只要求 t16y 同槽稿的输入，
$$
   \|\mathbf1_{\Lambda\le l}C\|\le C_0(1+l)^\tau,\qquad
    \cos(tM)C=C,\qquad \langle C,I f\rangle=f(0)
$$
对有限 $\tau$、所有实 $t$ 和所有偶 Schwartz 磁质量窗成立。复内积右线性。可取楔反酉内部实结构的实部，使涉及的实波配对均为实。也可一直对复配对取实部，在实 Hilbert 空间中运算。以下全用这一实约定。一个充分前提是 t16y 历史 (1) 取 $N_j=1$，包括[动量入口 (1)](inlet.md)的权。若相对归一后磁标定为零，不采用本页。

记 $u=\Lambda^2,\ H=M^2,\ L=H+z,\ z>0$，并置
$$
 \begin{aligned}
   \Phi&=I1,\qquad U_z=I[(m^2+z)^{-1}],\\
   \mathcal E_z(v,w)&=\langle Mv,Mw\rangle+z\langle v,w\rangle,\\
   d\omega(u)&=d\|\mathbf1_{\Lambda^2\le u}C\|^2,\qquad
   a_z(f)=\langle C,f(\Lambda^2)U_z\rangle ,\\
   D_z(f)&=\int(4u|f'(u)|^2+z|f(u)|^2)d\omega(u).
 \end{aligned}
$$
$a_z$ 是实有号测度作用于函数，和 07 的系数 $a_X(d)$ 区分。由磁预解的余弦展开，$U_z$ 有 $e^{b\Lambda}$ 的普通图上盖，$0<b<\sqrt z$，其 $z$ 导数也有相同的局部上盖。因此 $a_z$ 有全部多项式矩。通过光滑正则化或[磁极点稿 (5) 之后](residue.md)的分片，
$$
                          a_z(1)=1/z .
$$

对实光滑紧支 $f,g$ 在半轴上取值，允许零端非零，记 $P_{f,g}(u)=\int_0^u f(v)g'(v)\,dv$。有
$$
 \boxed{\begin{aligned}
 \mathcal E_z(f(u)C,f(u)C)&=D_z(f),\\
 \mathcal E_z(f(u)C,g(u)U_z)
       &= f(0)g(0)+a_z\big(4u f'g'+z P_{f,g}\big).
 \end{aligned}}                                                     \tag{1}
$$
第二式对 $g=1$ 或 $g(u)=u$ 也成立。这里 $u$ 在乘子中为长度平方，导数均对这一实变量。

第一行及 $\langle f(u)C,\Phi\rangle=f(0)$ 来自同槽稿 (2)、(4)，从零端常值窗换到一般窗可在 $0\le u\le\epsilon$ 磨平，导数一致有界，误差在 $D_z$ 中趋零。证明第二行时，先按同稿 (1) 在测试所需长度带外把 $C$ 换成通常向量 $v$，带内 $H v=0$。由 (3) 的乘法公式和 $F'(u)=f'(u)g(u)$，
$$
 \begin{split}
  \langle M(f v),M(g U_z)\rangle
    &=\langle M v,M(fgU_z)\rangle+
      \langle M(Fv),M U_z\rangle-\langle M v,M(F U_z)\rangle\\
    &\hspace{2em}+\langle v,4u f'g' U_z\rangle .
 \end{split}                                                       \tag{2}
$$
这里取 $F=fg-P_{f,g}$ 再加一常数使其在无穷远为零。确实 $f[H,g]-[H,fg]=-[H,F]+4u f'g'$。含 $M v$ 的两项可移回 $H v$ 后消失。余下一项用 $LU_z=\Phi$，加上 $z\langle f v,gU_z\rangle$ 得 $F(0)+a_z(4u f'g'+z(fg-F))$。由于 $z a_z(1)=1$，$F$ 的附加常数恰好抵消。由此得 (1)。

$g=1$ 直接用点源配对。$g=u$ 时 $uU_z\in\operatorname{Dom}M$，由 02 的磁压力稿 (2) 给出。令 $g$ 在扩大带外光滑截断即可。对截断差 $h$，同槽点源计算给
$\mathcal E_z(hU_z,hU_z)=\int 4u|h'|^2d\|(\mathbf1_{\Lambda^2\le u})U_z\|^2$，右边用 $U_z$ 的指数尾过极限。该式对支撑有限、在零处消失的 $h$ 也直接由二重对易子和 $\langle h^2 U_z,\Phi\rangle=0$ 得出。

## 两种可以直接观测的投影

跟随 02 压力稿的记号，
$$
 \begin{gathered}
       N=\int (m^2+z)^{-3}d\rho_X,\qquad
       \delta=\frac3N\int m^2(m^2+z)^{-4}d\rho_X,\qquad
       \xi=L^{-1/2}U_z,\\
       T=\tfrac14 L^{1/2}uU_z,\qquad
       B=(2H L^{-1}-\delta)\xi,\qquad W=T+B,\qquad
       A=\|T\|^2/N,\quad e=\delta/3-A,\quad E=\|W\|^2/N .
 \end{gathered}
$$
采用同一 $z$ 下的实正交投影 $\Pi_z$，投向全部 $L^{1/2} f(u) C$ 的闭张成，$f$ 如上。定义线性泛函
$$
 \boxed{\begin{aligned}
    t_z(f)&=a_z\left(u f'+\tfrac z4\int_0^u f(v)\,dv\right),\\
    b_z(f)&=(2-\delta)a_z(f)+2z\,\partial_z a_z(f),\\
    w_z(f)&=t_z(f)+b_z(f).
 \end{aligned}}                                                     \tag{3}
$$
微分时固定 $C,f$。三者分别为 $T,B,W$ 同 $L^{1/2} f(u) C$ 的配对。首式取 (1) 中 $g=u$ 再除四。第二式用 $HL^{-1}U_z=U_z+z\,\partial_z U_z$。因此任取实系数的线性组合，投影的范数平方恰为相应泛函的
$$
          \|l\|_{z,*}^2=\sup_{f:D_z(f)>0}|l(f)|^2/D_z(f).
$$
特别
$$
 \boxed{\begin{aligned}
        N e&=N\delta/3-\|t_z\|_{z,*}^2-\|(1-\Pi_z)T\|^2,\\
        N E&=\|w_z\|_{z,*}^2+\|(1-\Pi_z)W\|^2 .
 \end{aligned}}                                                     \tag{4}
$$
一维数据只用 $d\rho_X,d\omega,da_z$ 与最后一项对参数的导数。这里没有将 $T$、$W$ 本身当成径向向量。

## 两个方向共用一份正交余量

按 02 压力稿 (1)、(3) 有 $\langle T,W\rangle=N\,\partial A$，$\|B\|^2=N(\delta+\partial\delta)/3$，其中 $\partial=z\,d/dz$。因此
$$
 \boxed{\quad
   4\,\partial A
      =\frac{\|2t_z+b_z\|_{z,*}^2}{N}
          -\frac{\delta+\partial\delta}3
          +\frac{\|(1-\Pi_z)(T+W)\|^2}{N}.
     \quad}                                                        \tag{5}
$$
确实 $T+W=2T+B$ 而 $W-T=B$。当需要 (4) 的两项之和时，(5) 将两个正交余量合为一个。

有两个只需一次单位的充分条件，均保留上游的候选状态。

* 若每枚实际 $X$ 有一份上述 $C$ 使 $\|t_1\|_{1,*}^2\ge N\delta/3$，则 $e_X(1)\le0$。由 08 [单磁判据 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)得完整 C。
* 也可以只在非固定部分每枚 $X$ 找一份 $C$ 使 $\|2t_1+b_1\|_{1,*}^2>N(\delta+\partial\delta)/3$。此时 $\partial A>0$ 处处，与 02 [回归平衡](../../20261211-ising-c4-02-entropy/balance/return.md)矛盾。具体地若 C 失败，取 02 [压力平衡 (1)–(2)](../../20261211-ising-c4-02-entropy/front/balance.md)所用的非零不变 Radon 测度。其上 $e,E,\partial\delta$ 都可积，$2\partial e=e+\partial\delta-E$，故 $\partial A=\partial\delta/3-\partial e$ 的积分为零。无需给 $C$ 作可测选择。

在尺度固定的切线上第一条门槛可以取等。取 t16y [Bessel 交织 (2)](../../20261211-scale-rigidity/lacunary/bessel.md)右侧所给的参考径向实现，在此处直接用固定点[长度投影及伸缩](../../20261211-conformal-locality/light/fixed.md)和参考 Hankel 变换构造，即可取使 $I f$ 成为径向函数的归一 $C$。此时 $U_z=g_z(u)C$，$g_z$ 是径向预解核。$u g_z$ 在 (1) 型域的闭包内，可用零端与无穷端的光滑截断逼近，故 $T$ 在投影内。又 $W=0$，两处比较均取等。上述两个充分条件在一般实际切线上都未证。特别不把对全部 $f$ 的上确界无故换成磁零点评价。

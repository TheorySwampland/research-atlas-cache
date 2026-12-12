# 真面径向位置的分位数速度

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 使用[红外缺口核验 (1)–(4)](primitive.md)、[原点测量 (1)–(5)](origin.md)和 02 [位置分布的导数 (2)–(5)](../../20261211-ising-c4-02-entropy/front/variance.md)及其候选输入。固定一条实际切线 $X$、一个比较指数 $\delta\in[\delta_-,\delta_+]$。下面的缩放变量是正实预解参数的平方根。03 [内部作用量 (2)–(3)](../../20261211-ising-c4-03-even-channel/action.md)处理的是另一条实时间相位路径。

## 真面量和结论

令 $q=s^2$，$s>0$。沿用缺口稿的 $U_q=(\mathsf M^2+q)^{-1}$、正高斯 $g_R$、真面二次标记 $M_0$ 和 $I_\delta(s)=s^{5-2\delta} E_\delta(s^2)$。定义有限正测度 $P_s$ 于 $[0,\infty)$，对连续且至多二次增长的 $f$ 取
$$
      P_s(f)=s^{4-2\delta}
           \lim_{R\to\infty} E_\pi\!\int f(s|z|)
                    |D_z U_q\xi(g_R)|^2 M_0(dz).
$$
由原点稿，若 $w_q=J f_q$、$f_q(m)=(m^2+q)^{-1}$，$\mu$ 为去质心的内部位置概率，则
$$
          P_s(f)=s^{4-2\delta}
                 \langle w_q,\mu(f(s|x|))w_q\rangle .
$$
记单调非增的尾分位数
$$
       p_s(u)=\inf\{r\ge0:P_s((r,\infty))\le u\},\qquad u>0 .
$$
多出的质量在原点计为零，不强求不同 $s$ 有同一总质量。该定义有
$\|p_s\|_2^2=P_s(r^2)=s^{6-2\delta}k(s^2)$。则 $s\mapsto p_s$ 局部绝对连续到 $L^2((0,\infty),du)$，且
$$
 \boxed{\begin{aligned}
    \|\partial_s p_s\|_2^2&\le-I_\delta'(s)
                                &&\text{几乎处处},\\
    \|p_t-p_s\|_2^2
       &\le(t-s)(I_\delta(s)-I_\delta(t))
                                &&(0<s<t).
 \end{aligned}}                                                     \tag{1}
$$
若 $I_\delta(0+)<\infty$，有某个非负单调不增 $p_0\in L^2$ 满足
$$
         \|p_s-p_0\|_2^2\le s(I_\delta(0+)-I_\delta(s))=o(s).
                                                                    \tag{2}
$$
端点的质量另在末节处理。

## 剖面速度与两次扣除

只用实偶光滑有界 $f$，$f(0)=0$，导数各阶有界。写 $G=M^2+q$，$M$ 为内部质量，$\kappa=\Lambda^2$，$\zeta=G^{-1/2}w_q$，
$$
     F=q^{-1}\mu(f(\sqrt q\,x)),\qquad
     V_f=G^{1/2}F w_q,\qquad
     W_\delta=G^{1/2}[\kappa w_q/4-G^{-1}(\delta-2M^2/G)w_q].
$$
$A=\|\zeta\|^2=F_3(q)$，$\delta_*=d-e_2$ 是[缺口稿](primitive.md)的最优系数。02 位置导数式加上标量归一换元给
$$
 \begin{aligned}
    \partial_s P_s(f)&=2s^{5-2\delta}\Re\langle V_f,W_\delta\rangle ,\\
    s^{6-2\delta}\|V_f\|^2
        &=P_s(|f'|^2)-s^{4-2\delta}\|\mu(f'(s x))w_q\|^2 .
 \end{aligned}                                                      \tag{3}
$$
确实 $P_s(f)=q^{3-\delta}\langle w_q,F w_q\rangle$，由 $q\partial_q\log A=d-3$，参数 $d$ 换成固定 $\delta$ 是在 02 余向量上加 $(d-\delta)\zeta$。第二式正是该稿的质量图恒等式。特别由 $4s^{4-2\delta}L_\delta=-I_\delta'$，
$$
       |\partial_s P_s(f)|^2\le
            -I_\delta'(s)\,[P_s(|f'|^2)-s^{4-2\delta}
                                      \|\mu(f'(s x))w_q\|^2].
                                                                    \tag{4}
$$
另外 $W_{\delta_*}\perp\zeta$。先将 $V_f$ 投至 $\zeta$ 的正交补可得
$$
 \boxed{\begin{split}
    \left|\partial_s P_s(f)
          -\frac{2(\delta_*-\delta)}s P_s(f)\right|^2
       &\le 4s^{4-2\delta}L_*
         \left[P_s(|f'|^2)
              -s^{4-2\delta}\|\mu(f'(sx))w_q\|^2
              -\frac{|P_s(f)|^2}{s^{6-2\delta}A}\right].
 \end{split}}                                                       \tag{5}
$$
这两份扣除分别来自同一内部概率上的两次取样和沿磁波 $\zeta$ 的投影。由 $\langle V_f,\zeta\rangle=s^{-6+2\delta}P_s(f)$ 可直接核对最后一项。没有把第一份扣除误作取完平均后的标量平方。

## 变质量的量化

在任意正紧段 $[a,b]$，取 $C>\sup_s P_s(1)$，在实直线上将 $P_s$ 平分到正负两侧成为偶测度，并加 $(C-P_s(1))\delta_0$，记作 $\bar P_s$。任意有界光滑实测试 $g$，导数各阶有界，可先取偶部再减去 $g(0)$ 用 (4)，得
$$
             |\partial_s\bar P_s(g)|^2
                   \le -I_\delta'(s)\,\bar P_s(|g'|^2) .
$$
偶部的导数在零处为零，其余位置用两点 Cauchy 即可。现在将 $\bar P_s$ 与方差 $\epsilon^2$ 的 Gaussian 卷积，写 $F_s(x)$ 为所得分布函数，$\rho_s(x)>0$ 为其密度。上式对卷积后的测度仍成立，先在测试上卷积再用 Jensen。$F_s(x)$ 对 $(s,x)$ 局部连续可微，可用未经卷积的谱测度表示及有界光滑的 Gaussian 分布函数。以 $g'$ 为任意光滑紧支函数，积分分部和二次对偶给
$$
       \int_{\mathbb R}|\partial_s F_s(x)|^2/\rho_s(x)\,dx
                                        \le -I_\delta'(s) .
$$
这里 $g$ 可在两端取不同常数，$\int g\,dF_s=Cg(+\infty)-\int g'F_s dx$，因此没有对无穷边界的导数作假设。逆分布函数 $Q_s:(0,C)\to\mathbb R$ 满足 $\partial_sQ_s=-(\partial_s F_s)/\rho_s$ 在 $x=Q_s$ 的取值。换元得 $\|\partial_sQ_s\|_2^2\le-I_\delta'(s)$。先在内区积分再穷尽，得到
$$
      \|Q_t-Q_s\|_2\le\int_s^t\sqrt{-I_\delta'(v)}\,dv .
$$
送 $\epsilon\downarrow0$，由分布函数弱收敛，逆函数在原分位数的连续点收敛，故可用 Fatou。对未卷积的偶分布，正半边的分位数为 $p_s(2(C-u))$，$C/2<u<C$，负半边由奇性给出。因此左侧恰回到 $\|p_t-p_s\|_2$，多余零点的补质量不影响它。由 Hilbert 值绝对连续函数的微分定理和积分 Cauchy，得到 (1)。若 $I_\delta(0+)<\infty$，则 $s\downarrow0$ 时为 Cauchy，取左端极限给 (2)。

## 端点非零和预解谱振幅

仍假设 $I_\delta(0+)<\infty$。令 $Y_s=X_{[1/s]}$，并设
$$
 \begin{aligned}
    m(s)&=s^{6-2\delta}C_{\delta,s^2}^{\rm r}
                          =\|p_s\|_2^2+sI_\delta(s),\\
    b(s)&=s^{6-2\delta}A(s^2),\qquad
    n(s)=s\int_s^\infty b(v)\,\frac{dv}{v^2}.
 \end{aligned}
$$
本节 $m(s)$ 是标量读数，质量变量改记 $u$。存在 $c=\|p_0\|_2^2>0$ 和 $b_0=3c/(4\delta)$，使得
$$
 \boxed{\begin{aligned}
    m(s)&=c+o(\sqrt s),\\
    b(s),\ n(s)&=b_0+o(\sqrt s),\qquad
    d(s^2)-\delta,\ e_2(s^2)=o(\sqrt s),\\
    E_{\delta,1}^{\rm r}(Y_s)&=O_X(s).
 \end{aligned}}                                                      \tag{6}
$$
特别，任意红外积点均是指数为 $1/2+\delta$ 的整场固定点，仍采用 02 和 03 的连续性及等号选择输入。

先由 (2) 得 $m(s)=c+o(\sqrt s)$。由[实预解换元 (3)–(5)](resolvent.md)，
$$
    b(s)=a(s)A_{Y_s}(1),\qquad
    m(s)=a(s)C_{\delta,1}^{\rm r}(Y_s),\qquad
    a(s)=s^{-1-2\delta} K_X(1/s).
$$
右侧两个单位读数均上下有共同正常数界。上盖用[单向积分稿末式](../../20261211-ising-c4-03-even-channel/support/primitive.md)和磁质量增长。下盖用 $K_Y(1)=1$，故 $\rho_Y$ 在固定质量紧段 $[0,U]$ 有共同正质量。参考读数的内层积分即使只在 $1\le h\le2$ 积也有正下盖，因为 $(\delta-2u^2/(u^2+h))^2$ 在该 $h$ 段不能恒为零，且对 $(u,\delta)$ 属于紧集连续。若 $c=0$，则 (2) 给 $m(s)=O(s)$。这与滑动指数下盖 $m(s)\gtrsim s^{2(\delta_+-\delta)}$ 矛盾。故 $c>0$，在小端 $a,b$ 均有双边正常数界，且 $E_{\delta,1}^{\rm r}(Y_s)=s I_\delta(s)/a(s)$ 如 (6)。按 02 [范数稿末段](../../20261211-ising-c4-02-entropy/front/variance.md)对 $k(1)$ 的连续性、上面参考积分的共同尾上盖及 03 [单窗等号](../../20261211-ising-c4-03-even-channel/support/bessel.md)给出积点结论。

现在给 $b$ 的速率。用 $\mathscr D=s\,d/ds$，由 03 [尺度分解 (2)](../../20261211-ising-c4-03-even-channel/support/splitting.md)及 $e_2=d/3-k/(4A)$ 得
$$
      m=(4\delta/3-1)b-\mathscr D b/3+n,\qquad
      \mathscr D n=n-b.
$$
确实 $\mathscr D\log b=2(d-\delta)$，而该式 (2) 中的 $\frac12 b\int_0^\infty w(t)dt$ 在 $v=se^{t/2}$ 后成为 $n$。大端收敛因 $b(v)\lesssim v^{2(\delta_+-\delta)}$。因此 $b,n$ 都在小端有界，且
$$
     \mathscr D\binom{b-b_0}{n-b_0}
          =H\binom{b-b_0}{n-b_0}-3\binom{m-c}{0},
       \qquad H=\begin{pmatrix}4\delta-3&3\\-1&1\end{pmatrix}.
$$
$\det H=4\delta>0$，$\operatorname{tr}H=4\delta-2<0$。在 $\log s$ 时间中从左无穷端解该线性系统，齐次项消失，得到
$$
        \binom{b(s)-b_0}{n(s)-b_0}=
              -3\int_0^\infty e^{uH}
                              \binom{m(se^{-u})-c}{0}\,du .
$$
指数衰减与首行估计给向量及其 $\mathscr D$ 导数都是 $o(\sqrt s)$，即得 $d$ 的速率。再用 $4b e_2=4bd/3-m+s I_\delta$，证明 (6)。

## 磁二点与位置测度

因为所有红外积点的磁二点都是同一幂，单位磁质量律在紧支测试及 $F_2,F_3$ 下收敛到该幂的质量律 $\rho_\delta$。这也可直接由对每个 $r>0$ 有 $b(rs)\to b_0$、预解变换唯一性和归一化得到。记 $A_\delta=\int(1+u^2)^{-3}d\rho_\delta(u)$。则
$$
       \lim_{s\downarrow0}s^{-1-2\delta}K_X(1/s)=b_0/A_\delta.
                                                                    \tag{7}
$$
这里未把 (6) 的速率直接传给 Laplace 变换。另一方面，$P_s(1)=a(s)F_{2,Y_s}(1)$ 有有限极限 $m_0$。由 (2)，$p_0$ 在 $(m_0,\infty)$ 为零几乎处处，$P_s$ 弱收敛到 $p_0$ 将 $(0,m_0)$ 上的 Lebesgue 测度推出所得的有限测度。确实在固定的共同有限长度区间上以零补齐，$L^2$ 收敛足以对有界连续测试取极限，再减回多添的原点质量即可。

(6)–(7) 是附加有限性下的结果。即使 $I_\delta(0+)$ 有限，也没有从 (2) 排除 $I_\delta(0+)>0$。特别，不能仅凭一条轨道的红外积点固定便断言轨道本身固定。

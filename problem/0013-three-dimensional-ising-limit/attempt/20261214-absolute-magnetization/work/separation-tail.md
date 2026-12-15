# 一份距离律中的形状、指数和慢变振幅

取[分离距离](separation.md) $L_p$，规定 $n$ 为格距离，$R$ 为输入窗的格半径，$G(n)=E\sigma_0\sigma_{n e_3}$。下文使用[原格全宽比较](../../20261211-critical-magnetic-path/paper/scale.tex)、[远端上盖](../../20261211-tangent-uniqueness/transport/charge.md)及[两团相对合并 (2)](../../20261211-tangent-uniqueness/defect/merge.md)的候选输入。完整 C 的断言同时保留[分离定律反演](separation-limit.md)的前提。所有渐近振幅均要求正且有限。

## 一枚自旋

令 $p=\delta_0$。单站磁荷为 $\tanh s$，而
$$
       q(s\delta_0+s\delta_{n e_3})
                 =\frac{2\tanh s}{1+G(n)\tanh^2 s}.
$$
因为分子、分母按 $\prod (1+\tanh(s)\sigma_i)$ 展开后分别只有奇、偶项。$n=0$ 时同样成立。由[分离稿 (1)](separation.md)，
$$
 \boxed{\quad
     \Pr(L_{\delta_0}>n)=\Psi(G(n)),\qquad
     \Psi(x)=\frac{x}{\log2}\int_0^\infty
            \frac{\tanh^3 s}{1+x\tanh^2 s}\,\frac{ds}{s^2}.
 \quad}                                                            \tag{1}
$$
$\Psi$ 在 $[0,1]$ 上严格增，$\Psi(1)=1$，且 $\Psi(x)=\Psi'(0)x+O(x^2)$，$\Psi'(0)>0$。这是精确的，甚至不需两团输入。单点读数把标量二点问题原样保留下来。

## 形状和距离分离

设 $p_R=p_{R,f}$ 来自固定有界紧支的竖向偶、逐柱递减概率窗，格点采样后质量调成一。假定 Riemann 可积且有正平台。亦允许[反演稿](separation-limit.md)的高斯小扰动。写
$$
      Z_{R,f}(n)=\Pr(L_{p_R}>n),\qquad
      J_R(f)=\int_0^\infty q(s p_R)^3\frac{ds}{s^2}.
$$
注意 $J_R(f)$ 在本篇是磁荷三次积分。对 $n/R$ 充分大有
$$
  \boxed{\quad
      Z_{R,f}(n)=\frac{G(n)J_R(f)}{\log2}
                      (1+O_f((R/n)^\eta)),\qquad
      J_R(f)\asymp_f G(\lfloor R\rfloor)^{-1} .
  \quad}                                                           \tag{2}
$$
$\eta>0$ 与两尺度之比无关。第一式只在相对误差小的区间使用。

紧支版直接在[熵稿 (5)](entropy.md)的积分中用两团合并。两团同形同权，三次项为 $2G(n)q(sp_R)^3$。第二式的下盖在 $s\asymp1/g_R$ 用 $q(sp_R)\ge s e^{-s^2 Q(p_R)/2}$，其中 $g_R=\sqrt{G(\lfloor R\rfloor)}$，$Q(p_R)\lesssim_f g_R^2$。上盖用 $q(sp_R)\lesssim_f\min(s,1/g_R)$。

对高斯扰动，先截到半径 $A R$，$A=(n/R)^{1/2}$，不改质量。截掉的总质量 $\delta\le C e^{-cA^2}$。合并损失的改变至多 $C\delta\log(e/\delta)$，同[位置稿 (12)](pair.md)的加回尾部估计。完整磁荷在 $v=s g_R\ge1$ 时有上盖 $C g_R^{-1}(1+\log v)^{3/4}$，见[平滑稿 (4)](spread.md)。截掉量使磁荷改动至多 $s\delta$。在 $v\le\delta^{-1/2}$ 用此差和上述上盖比较三次积分，在更高带直接估完整尾，可得 $J_R$ 相对误差至多 $C\delta^{1/3}$。由 $G(n)/G(\lfloor R\rfloor)\gtrsim (R/n)^3$，这些指数小量均可吸收。对截断窗用 $(A R/n)^\eta$ 的相对误差，减小指数即得 (2)。

## 只用一张窗的整条尾部

若对**一张**这样的固定窗，每个充分大固定 $d$ 都有
$$
              Z_{R,f}(\lfloor dR\rfloor)\longrightarrow Z_f(d),
$$
则存在 $\alpha$ 使 $G(\lfloor R\rfloor)$ 正则变化、指数为 $-\alpha$，并有常数 $c_f>0$ 使
$$
    G(\lfloor R\rfloor)J_R(f)\to c_f\log2,\qquad
                 Z_f(d)=c_f d^{-\alpha}(1+O_f(d^{-\eta})).
                                                                    \tag{3}
$$
这一条不以 C 为前提。固定 $b>0$，把 (2) 在 $dR$ 与 $bdR$ 的读数相除。对足够大的 $d$，分母极限严格正，由固定倍率上下盖。于是
$$
   \frac{\limsup_{x\to\infty} G(\lfloor b x\rfloor)/G(\lfloor x\rfloor)}
        {\liminf_{x\to\infty} G(\lfloor b x\rfloor)/G(\lfloor x\rfloor)}
           \le 1+C_{f,b}d^{-\eta}.
$$
这里 $x=dR$ 仍遍历全部充分大实数。送 $d\to\infty$，得到每个倍率的比值极限。极限正、可测、乘法，故为 $b^{-\alpha}$。在 (2) 中把这份极限代回，再以同样的上、下极限比论证，就得到 (3)。只凭这张窗的本段假设，没有识别全部高阶律。

## C 成立时，纯幂还差什么

取 C 下的真实单位 $U_R$，使 $M_{1/R}/U_R$ 收敛到非零场 $X$。例如用[远端熵 (9)](entropy.md)的指数。由单窗传递，$U_R^2 J_R(f)$ 趋于 $X$ 的同窗磁荷三次积分，正且有限。由 C 可以对每张上述窗用 (3)。于是
$$
             G(\lfloor R\rfloor)/U_R^2\longrightarrow c>0,
      \qquad U_R=R^{-\Delta}\ell_0(R),\qquad 2\Delta=\alpha,
$$
其中 $\ell_0$ 正且慢变。特别地，在任意 $R\to\infty$、$n/R\to\infty$ 的联合极限中，
$$
 \boxed{\quad
    (n/R)^{2\Delta} Z_{R,f}(n)
         =c_f\,\frac{\ell_0(n)^2}{\ell_0(R)^2}\,(1+o(1)).
 \quad}                                                            \tag{4}
$$
这是远尾中的慢变损失。先固定 $d=n/R$ 送格距到零再送 $d$ 到无穷，(3) 永远看不到这一损失。

因此在 C 成立时以下条件等价。

* 在 $R^\Delta$ 纯幂下有非零全场极限及全部混合矩。
* 单点距离满足 $n^{2\Delta}\Pr(L_{\delta_0}>n)$ 有正有限极限。
* 对一张上述固定窗，$(n/R)^{2\Delta}Z_{R,f}(n)$ 在 $R\to\infty$ 且 $n/R\to\infty$ 时有正有限的共同极限。

前两条由 (1) 和单位换算。由第一条到第三条用 (4)。反向若第三条成立，取任意两列 $R_j,S_j\to\infty$，选同一整数 $n_j\gg R_j+S_j$，分别代入 (4) 再相除。这就给 $\ell_0(R_j)/\ell_0(S_j)\to1$，从而 $\log\ell_0$ 满足尾部 Cauchy 条件。没有使用慢变因子在无界倍率上自动趋平这一错误推断。

由此可把两个目标完全用同一类概率陈述。先在[任意一个固定阈值](separation-limit.md)上比较高斯小扰动的距离概率，解决场形状。若还要纯幂，再看单点尾或 (4) 的任意远联合极限。两步的实际收敛都尚待证明。

# 正半面单独升高一层的对数位移

在[分界行](step.md)的半空间中，零层 $i<0$ 钉正、$i\ge0$ 钉负，写 $E_*,\Gamma_*$。记 $W=\{(i,j,1):i<0\}$，$E_{W}$ 表再将 $W$ 全钉正后的状态。这是只把正半面升高一层。采用[任意强底场相对导数 (5)–(6)](wall-log.md)、[两半壁的二次幂 (1)–(7)](step.md)、[过渡 (8)](step-kernel.md)、05 端[全正壁位移 (1)–(7)](../../../20261211-ising-c4-05/shift.md)、[两段对数混差 (1)](../../../20261211-ising-c4-05/evolution/distortion.md)及[半环 (2)](../../../20261211-ising-c4-05/annulus.md)。均按研究候选前提。

## 结论

记 $v_d=(-d,0,1)$，$e=(0,0,1)$，$z_n=(0,0,n)$，$m_*(i,n)=E_*\sigma_{(i,0,n)}$。定义
$$
       \rho(d)=\lim_{N\to\infty}
          \frac{\Gamma_*(v_d,z_N)}{\Gamma_*(e,z_N)},\qquad
                B(n)=\sum_{d=1}^n\rho(d).
$$
则
$$
          \boxed{\qquad
                    \rho(d)\asymp d^{-1},\qquad B(n)\asymp\log(1+n).
                \qquad}                                            \tag{1}
$$
令 $c_{\rm pl}>0$ 为[全正壁升高 (3)](../../../20261211-ising-c4-05/shift.md)的每站常数，$\kappa_*>0$ 为[交线 (2)](step-kernel.md)的横向位移常数。对任意固定 $L$ 和 $|i|\le Ln$，$w=(i,0,n)$，
$$
 \boxed{\qquad
       E_W\sigma_w-E_*\sigma_w
        =\frac{c_{\rm pl}}{\kappa_*} B(n)
                      [m_*(i-1,n)-m_*(i,n)] +O_L(g_n/n) .
         \qquad}                                                     \tag{2}
$$
即单侧竖直升高一格的效应为横移交线 $c_{\rm pl} B(n)/\kappa_*$ 格的一阶读数，**误差在横移单位下有界**。两边的效应均指磁化差。左侧量级为 $g_n\log(1+n)/n$。这里没有断言 $B(n)/\log n$ 有极限。

## 从正壁借取局部常数

按固定字典序对 $W$ 逐点加钉。对 $v=(-d,j,1)\in W$，写 $B$ 为 $W$ 中严格排在 $v$ 之前的点，$E_B,\Gamma_B$ 指同时保留 $*$ 底壁条件。令
$$
       D_v^B(w)=E_{B\cup\{v\}}\sigma_w-E_B\sigma_w
                    =\frac{\Gamma_B(v,w)}{1+E_B\sigma_v}.
$$
任意 $B\subset W\setminus\{v\}$ 时分母一致离零，由有限能。对任意这样的 $B$，按[任意强底场 (6)](wall-log.md)有 $D_v^B(w)\asymp\Gamma_*(v,w)$。对上述字典序，则有一致的
$$
      \frac{D_v^B(w)}{\Gamma_*(v,w)}
                   =c_{\rm pl}+O((d\wedge n)^{-\epsilon}) .
                                                                    \tag{3}
$$
这里 $n\ge2$，高端可水平偏离任意距离。

记 $D=d\wedge n$，只看 $D$ 大，取 $K=\lfloor\sqrt D\rfloor$。将 $B$ 截为 $B_K=B\cap Q_K(v)$，分子协方差的相对误差至多 $C(K^{1-p}+n^{1-p})$，由[底场比较 (6)](wall-log.md)。分母的相对误差至多 $C K^{-p}$，直接用第一层根的自由壁臂。

比较两种背景下在 $Q_K(v)$ 内将 $B_K$ 补钉的协方差改动比。第一种背景为 $*$ 且外标为 $w$，第二种为完整正底壁且外标在 $v$ 正上方很远处。两背景在半径 $D/2$ 内相同，两个外标都在半径 $D/3$ 外。由[对数混差 (1)](../../../20261211-ising-c4-05/evolution/distortion.md)，改动比之比为 $1+O((K/D)^\gamma)$。该稿用有界第一层场，应用到内区硬钉时先取有限场。其证明中内区改变只进入[该稿 (2)](../../../20261211-ising-c4-05/evolution/distortion.md)的递增内函数及分隔壁的边际。内函数只需 FKG，边际比较用任意实场交叉比。所有半环都在 $Q_K(v)$ 外，第一层场仍在 $[-\beta_c,\beta_c]$。故常数与内场大小无关，可以送到硬钉。分母 $1+E_{B_K}\sigma_v$ 在两背景的变化为 $O(D^{-p})$，同样用任意场的自由壁臂。

在全正底壁把外标送至无穷，所得完整比即[正壁升高 (6)](../../../20261211-ising-c4-05/shift.md)的 $c_v(B_K)$。由于 $K<d$，该局部表等于完整正面按相同字典序截断的表，由该稿 (2) 有 $c_v(B_K)=c_{\rm pl}+O(K^{-1})$。各误差相加即得 (3)。

## 逐排求和

写 $e_j=(0,j,1)$，$v_{d,j}=(-d,j,1)$。先将 $v_{d,j}$ 与 $e_j$ 包入相同内半盒，应用[半环 (2)](../../../20261211-ising-c4-05/annulus.md)，用法同[位移核 (7)](step-kernel.md)。对任何两个远端距 $(0,j,0)$ 至少 $R\gg d$ 的自旋，两个协方差比的相对差至多 $C(d/R)^\gamma$。故 $\rho(d)$ 存在，且
$$
      \frac{\Gamma_*(v_{d,j},w)}{\Gamma_*(e_j,w)}
             = \rho(d)[1+O((d/n)^\gamma)]\qquad(d\ll n).
                                                                    \tag{4}
$$
在 $N$ 为充分大固定倍 $d$ 时，分子低端振幅 $\asymp d^{-3}$，分母低端振幅 $\asymp d^{-2}$，由[过渡 (8)](step-kernel.md)。高端均在清洁内区，得 (1)。

再由[过渡 (8)](step-kernel.md)及[两段远点界 (5)](../../../20261211-ising-c4-05/second.md)，令 $r=n+d+|j|$，对 $|i|\le Ln$ 有
$$
 \begin{aligned}
       \Gamma_*(v_{d,j},w)
            &\le C_L g_n\, r^{-2}d^{-1}(n/r)^p,\\
       \sum_j\Gamma_*(v_{d,j},w)
            &\le C_L \frac{g_n}{n\,d}
                        \left(\frac{n}{n+d}\right)^{1+p},\\
       \sum_j\Gamma_*(e_j,w)&\asymp_L g_n/n .
 \end{aligned}                                                       \tag{5}
$$
距离 $n+|i+d|+|j|$ 与 $r$ 在常数 $C_L$ 内可比，低端振幅可按固定倍率调整。第三行上盖同第一行取 $d=1$，下盖只计 $|j|\le n$。

先对 $W$ 的有限子集加钉，再按方片耗尽。每一固定站的先前钉集趋向整个字典序下的 $B$，相应响应由远壁影响消失取得极限。任一先前钉集的增量均有 (5) 的可和上盖乘常数。故可按 (3) 求和，得
$$
          E_W\sigma_w-E_*\sigma_w
              = c_{\rm pl}\sum_{d\ge1,j}\Gamma_*(v_{d,j},w)
                                                +O_L(g_n/n).
$$
确实 $d\le n$ 时误差级数由 $\sum d^{-1-\epsilon}$ 支付，$d>n$ 时整份总和也为 $O_L(g_n/n)$。只在 $d\ll n$ 用 (4)，误差按 $\sum_{d\le n}d^{-1}(d/n)^\gamma$ 支付。其余 $d$ 至 $n$ 占固定倍数区间，同样只花 $O_L(g_n/n)$，因此
$$
          E_W\sigma_w-E_*\sigma_w
                 =c_{\rm pl}B(n)\sum_j\Gamma_*(e_j,w)+O_L(g_n/n).
$$
最后由[整行位移 (6)](step.md)及[底场稿末段的统一比值](wall-log.md)，
$$
       m_*(i-1,n)-m_*(i,n)
                  =[\kappa_*+O(n^{-\epsilon})]\sum_j\Gamma_*(e_j,w).
$$
$B(n)=O(\log(1+n))$，所剩误差可吸收。证明 (2)。

这个对数项来自正负两侧的分界。若两侧各按本来符号同时升高，两种贡献异号，不可把 (2) 改成共同升高的正下盖。若要将微观一层的读数变成固定物理高度的读数，另须控制已经升高多层的外域。此处没有据此断言宏观导数发散。

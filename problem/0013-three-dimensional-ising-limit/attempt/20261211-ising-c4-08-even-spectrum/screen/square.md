# 虚度平方比至近倒数对数

本端 ising-c2-08，Lacia。取[趋零虚度 (1)–(5)](logarithm.md)的三维临界 Ising 模型、记号和全部候选前提。新用 11 [长条递归 (1)–(7)][divide]及其[树 (1)–(3)][tree]，本端[截尾高度 (1)–(2)](height.md)。以下写 $q$ 为横向频率，$d$ 为虚度平方比，$W,\Phi,h_X$ 归一同 07 [正实紧段][sector]，$V=dW$，$b_X(d)=d\,a_X(d)$。

## 常数

存在固定 $\eta>0,A<\infty$，对全部实际磁切线、$0<d\le1,\ 1\le L\le q$，
$$
 \begin{split}
   H_0(d)&=d^{-1}\log^A(2e/d),\\
   |b_X(d)|&\le C \exp(C H_0(d)),\\
   \|P_L(V_{X,q}(d)-b_{X^{[q]}}(d)\Phi_X)\|
              &\le C \exp(C H_0(d))\,h_X(L)(L/q)^\eta .
 \end{split}                                                        \tag{1}
$$
尤其记 $N_L=\log(q/L)\to\infty$，$d\ge (\log N_L)^{A+1}/N_L$ 时第二个上盖的指数因子可吸收入任意小的余幂。此处没有将 $d$ 降到 $(L/q)^\alpha$。

取 11 [长条 (2)][divide] 中的充分大常数 $A_0$。令 $A>A_0+2$。沿用[趋零虚度稿的纪录](logarithm.md)，权改为 $\exp(H_0(d))$。若 (1) 中 $P_1$ 到实直线的余项估计不成立，按该稿取近纪录，$N=\log q\to\infty$，则 $H_0(d)\le C N$，从而
$$
                 d\ge d_-=c\,(\log N)^A/N.
$$
确实 $d<N^{-1/2}$ 时 $\log(2e/d)\ge\tfrac12\log N$，其余直接成立。比较较小横向频率时仍固定这一枚 $d$，约去纪录权。所得波保持[原 (4)](logarithm.md)的全部性质。由固定实紧段的余项结论，只须处理 $d\le1/2$。

## 两组删区

### 变宽区

[原 (3)](logarithm.md) 及两岸差和真空腿的估计仍有效。该部分的小参数只按 $d_-^{-1}=O(N)$ 的固定幂收费。增长阶导数用宽度 $c d_-$ 的频窗或 Cauchy 圆，阶数 $O(N)$，真管取 $O(N/d_-)$，抵消后固定精度的费用仍是 $q$ 固定幂。输入长度尾在 $\Lambda>q^{-1/2}$ 时有 $e^{-c\sqrt{dq}}$。以 $b_0=N^{-4}$、$b_1=N^4$ 所得真管半径至多 $C N^6$，真面终端仍可选多对数。角平均、定宽列和低端长度图不变。

令
$$
       Y_0=\tfrac14 N^2/(\log N)^{A_0},\qquad
       r=Y N^{-\kappa},\qquad r_0=C_0 N^{1-\kappa},
              \quad 1/2<\kappa<1-1/(2p)
$$
其中 $p>1$ 为壁臂幂。与[接合 §8][glue]合用，$Y\ge Y_0/2$。总窗按 $r_0$ 取，保持 $R_*\asymp N^\kappa$ 趋无穷，低端 $b_0=k_0^2/(6R_*)$，上端 $3R_*$。在[原 (5)](logarithm.md)中实际所需的是
$$
        \frac{rT}{Y^2}
              \le \frac{C_J}{k_0^2}\frac{N}{Yd_-}
              \le C'_J k_0^{-2}(\log N)^{A_0-A}=o(1).
                                                                    \tag{2}
$$
法向外溢和横宽仍分别为 $o(1)$ 和 $O(N)$，小倾角段仍有 $r_0R_*+N|\theta|R_*\le C N$，$|\theta|\le C N^{-\kappa}$。第一槽复快度下的分母按 $c d_- (1+m^2/q^2)$ 一次上盖即可，由 $k=O(N^\kappa)$。其余与[原变宽段](logarithm.md#接回全正虚度证明)完全相同。

### 真面联合检验

定宽端保留到 $2Y_0$，在长条递归中满足长度要求。外区正侧覆盖数 $o(N)$ 和相邻半档留缝仍取原合并法。需同时做到两件事。

* 对任意固定精度，按 t16x [面读数截尾 (2)][tail]以固定实横窗和固定正光频带近似。由[真管 (3)](logarithm.md)的半径 $O(N/d_-)=O(N^2)$，普通能量紧和条件二阶矩的 $q$ 幂上盖，用[截尾高度](height.md#任意多对数半径)得任一投影的实读数近似，允许取高度 $\exp(N^2)$。
* 对同一份待测波，在所有所用正侧覆盖数 $n=o(N)$ 的子表上取联合二次范数一、高度 $\le\exp(2N^2)$ 的读数。[换腿 (2)](height.md)取 $D_0=4$，代入 07 [菱形 (3)–(6)][diamond]。于是配对至多 $C q^{-\nu}\exp(Cn)$，$\nu>0$，用 (1) 的纪录归一后仍有共同严格负幂。总窗可取任意小开盒内固定 Gevrey 窗，横向延展只付多对数。这里若有平滑横频与锐高通的普通误差，或预先换成固定精度的实横窗，仍按[分块检验 (2) 后](sparse.md#几何与命题)在合并后只付一遍。不能把无速率的逼近误差分给各表。

由 11 [长条 (2)、(7)][divide]的高度版本，整表实投影误差趋零。与变宽端接合后，余下步骤只用[原 (4)](logarithm.md)及固定窗的真空和实性比较。故仍得强预紧、磁偶极识别与正交矛盾。由量纲换元和相邻倍率求和回到全部 $L$，首项唯一性在每个固定 $d$ 上用 07 的结果，得 (1)。

## 全一假设下的位置窗

取 $B>A/2$，定义 $F(N)=\sqrt N/(\log N)^B$。在[短长度 (1)–(3)](focus.md)中可同时将 $N^\theta$ 换成 $F(N)$，$L^\theta$ 换成 $F(L)$。即 $c_j$ 全一时，测试用的硬窗半宽可为 $a r/F(N)$，软窗为
$$
             \exp\big(-B_1(N F(N)|x|/r)^\gamma\big),\qquad
                  0<\gamma<1,\quad B_1>0.                          \tag{3}
$$
在固定频带的两个下盖中则用 $h_X((L F(L))^{-1})$。确实两处的实参数 $d\asymp F(N)^{-2}$ 或 $d\asymp F(L)^{-2}$，故 $H_0(d)=o(N)$ 或 $o(L)$，余下 Cauchy 费用及 Fejér 多项式完全不变。关于[实际剪切探测器](../charge/detector.md)同理。未证全一，也未得到真实长度的普适小窗反向估计。

[divide]: ../../20261212-ising-11-scale-rigidity/divide.md
[tree]: ../../20261212-ising-11-scale-rigidity/tree.md
[glue]: ../../20261212-ising-11-scale-rigidity/glue.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[tail]: ../../20261211-ising-kac-fold/mirror/tail.md
[diamond]: ../../20261211-ising-c4-07-radial-comparison/pole/diamond.md

## 分开两个纵向宽度

11 进一步指出，真面参考半宽 $r$ 和总窗的支撑尺度 $r_0$ 可用不同的幂。由此可把 (1) 和 (3) 中的参数加强为
$$
 \boxed{\quad
      H_0(d)=d^{-1/\zeta},\qquad F(N)=N^\theta,\qquad
      1<\zeta<2-\frac1{2p},\qquad 0<\theta<\zeta/2 .
       \quad}                                                      \tag{4}
$$
新的固定常数可依赖 $\zeta,\theta$。这里仍保留 (3) 中关于系数全一的假设。

确实取 $\zeta-1<\kappa<1-1/(2p)$ 且 $\kappa>1/2$，再取 $0<\xi<1+\kappa-\zeta$。近纪录只需 $d\ge d_-=cN^{-\zeta}$。此时[真管与图费用](logarithm.md#真管)在固定阶仍为多对数，真面终端所用 $b_0=N^{-4}$ 的半径至多 $C N^7$，固定正光频带的半径为 $O(N^{1+\zeta})$。截尾高度及 (2) 前后的能量图常数可重新选定，因 $2(1+\zeta)/3<2$，仍可取 $\exp(N^2)$。

保留 $Y_0,r$，只在 [11 总窗 (9)][glue] 改为 $r_0=C_0 N^{1-\xi}$。对 $Y\ge Y_0/2$ 有 $r_0=o(r)$，$R_*\asymp N^\xi$，$b_0\asymp k_0^2 N^{-\xi}$，$b_1\asymp N^\xi$。代替 (2) 的是
$$
            \frac{rT}{Y^2}
       \le C_J k_0^{-2} N^{\zeta-1-\kappa+\xi}
                                   (\log N)^{A_0}=o(1).
$$
固定紧支总窗的高能尾在 $R_*$ 以上仍为任意 $N$ 负幂。检查 t16v [第一槽 (1)–(3)](../../20261211-tangent-uniqueness/shell/ground/tomita.md)时，仅对该稿的 $r_0,R_*$ 和倾角上限将 $\kappa$ 改为 $\xi$。那里高阶导数所需的是 $R_*=O(N)$、$r_0 R_*+N|\theta_{\rm tilt}|R_*=O(N)$ 和 $N^\xi\to\infty$，三者保持，因为实际倾角 $O(N^{-\kappa})$ 更小。具体地，复快度固定小圆内 $b_s,a_s,k_s=O(R_*)$，平移指数至多 $\exp(C[r_0+N|\theta_{\rm tilt}|]R_*)$，能带实截窗前 $N$ 阶导数上盖仍为 $(CN)^j$。解析逼近取 $N$ 阶平顶及平移到 $\pm i\pi$ 后的任一固定阶图只再付 $(1+R_*)^m$ 和原有 $q$ 固定幂。该处无需 $\xi>1/2$。要求 $\kappa>1/2$ 的 [11 反射 (3)][glue] 仍用 $e^S=c_0 N^{2\kappa}$。其余证明同上。特取 $\zeta>3/2$ 可行，因此 (3) 的软窗分母幂 $1+\theta$ 可严格超过 $7/4$。

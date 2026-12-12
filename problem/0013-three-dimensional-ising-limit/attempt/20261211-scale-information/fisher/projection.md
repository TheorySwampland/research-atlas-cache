# 去掉与仪器线性相关的预测

在 [精度积分](precision.md) 的前提下，以标准化报告 $Y_t=\sqrt t X+W$ 预测 $X$。本页把 $q_t=t b_t$ 的对数导数分成一项正的先验误差和一项负的高阶噪声误差。两项分别都有不依赖切线和精度的严格余量。

## 正交投影

令 $m_t(f)=E[X(f)\mid Y_t]$，$S_t(f)=E[W(f)\mid Y_t]$，并写
$$
      F_t=I-tB_t,\qquad L_t=F_t^{-1},\qquad R_t=L_t B_t .
$$
$F_t$ 是报告的平移 Fisher 信息算子。由 [严格缺口](../zero.md)，$L_t=\sum_{j\ge0} t^j B_t^{*j}$ 为有限非负卷积测度。在任意精度正紧区间上，$L_t$ 和 $R_t$ 都有一致的全部多项式位移矩，因为 $t b_t\le1-\delta$ 使级数中的任意固定次卷积阶矩可和。本文的 $R_t$ 是连续核算子，和原格半径无关。对任意紧支光滑实 $f$，定义
$$
 \begin{split}
     Z_t(f)&=m_t(f)-\sqrt t S_t(R_t f),\\
     e_t(f)&=X(f)-Z_t(f)
            =X(L_t f)-m_t(L_t f)+\sqrt t W(R_t f).
 \end{split}                                                        \tag{1}
$$
$L_t f$ 和 $R_t f$ 仍为 Schwartz 窗。令 $\mathcal H_t$ 为所有与 $W(g)$ 对每个 $g\in L^2$ 正交的报告平方可积函数。则
$$
 \boxed{
  \begin{aligned}
    Z_t(f)&=\operatorname{proj}_{\mathcal H_t}X(f),\\
    E e_t(f)e_t(g)&=E e_t(f)X(g)=\langle f,R_tg\rangle.
  \end{aligned}}                                                     \tag{2}
$$
确实 $E S_t(f)S_t(g)=\langle f,F_t g\rangle$。由 $S_t=Y_t-\sqrt t m_t$ 得 $E m_t(f) S_t(g)=\sqrt t\langle f,B_t g\rangle$，故 $Z_t$ 与全部 $W(g)$ 正交。第一行再用 $X(f)-m_t(f)$ 与报告正交。第二行用正交分解 $R_t=B_t+t B_t F_t^{-1} B_t$。特别
$$
      \widehat R_t(0)=\frac{q_t}{t(1-q_t)},\qquad
      \widehat R_t(p)=1/M_t(p)
$$
就是 [精度积分 (1)](precision.md) 的逆量。

也有直接的多项式变分式。对任意实磁窗柱多项式 $a(X)$，以 $D^na$ 表沿确定的物理场平移的 $n$ 阶导数张量，采用 $L^2((\mathbb R^3)^n)$ 范数。则
$$
 \boxed{\quad
 \langle f,R_t f\rangle
   =\inf_{a:\,E Da=0}\left\{
       E|X(f)-a(X)|^2+
         \sum_{n\ge1}\frac{t^{-n}}{n!}E\|D^n a(X)\|^2
                      \right\} .
 \quad}                                                               \tag{3}
$$
证明需处理约束下的稠密性。先由固定有限组报告上的指数矩和增大坐标鞅收敛，以柱多项式逼近 $G\in\mathcal H_t$。若只用有限个坐标并对这些坐标去掉仪器线性相关，误差未必一致，原因是额外未读坐标也会提供信息。这里用 $S_t$ 的谱下界或下述紧支校正。

具体地，对一串逼近多项式 $P_j$，其与 $W$ 的交叉系数 $v_j$ 满足 $\|v_j\|_2\to0$，但 $E Y_t(v_j)^2$ 未必趋零。为绕过这一点，先在完整报告上把待逼近目标写成
$$
  \operatorname{proj}_{\mathcal H_t} X(f)
         =m_t(f)-\sqrt t S_t(R_t f).
$$
改为只读 $D$ 内报告，$D$ 为包含 $\operatorname{supp} f$ 的大立方。此时 $B_{t,D}$ 为只用盒内报告得到的平均条件协方差在 $D$ 上的限制，$F_{t,D}=I-tB_{t,D}$，$L_{t,D}=F_{t,D}^{-1}$。线性预测给 $F_{t,D}\succeq (I+tK_D)^{-1}$。故在每一枚固定盒上，$S_{t,D}$ 的正交投影公式如 (1)。此时 $E Y_t(v_j)^2\le (1+t\|K_D\|)\|v_j\|^2$，可直接减去 $Y_t(v_j)$ 校正。盒内最佳误差为 $\langle f,L_{t,D} B_{t,D} f\rangle$。

说明该误差趋于 (2)。以 $P_D$ 表示乘 $\mathbf1_D$，把 $B_{t,D}$ 补零延到全空间。对 $D$ 边长 $d\to\infty$，有
$$
     \|(B_{t,D}-B_t)L_t f\|_2=O_j(d^{-j})\qquad(j<\infty) .          \tag{4}
$$
这里立方同心。因两者算子范数均至多 $1/t$，先将 $L_t f$ 截在 $D/4$。对截断输入，$(P_D B_{t,D}P_D-P_D B_tP_D)$ 为非负定，算子范数至多 $1/t$，其二次型就是增添外报告的预测增益。该增益为任意幂小，由 [撤去真外自旋 (5)](../posterior.md#撤去真外自旋)，对有界截断目标先取截断门槛 $d$，余项用 Wick 任意阶矩。格上增添外报告的增益首先由给出真外自旋的增益上盖，传到连续空间时只须依次先对每个更大的固定报告盒取格极限，再将该盒穷尽。原文的 (5) 可在 $D/4$ 与 $\partial D$ 的固定宽度比之间取壳。剩下的 $(I-P_D)B_t L_t f$ 是 Schwartz 函数的尾。由谱界 $\|L_{t,D}\|\le1+t\|K_D\|$ 至多多项式增长，预解式差公式与 (4) 给 $L_{t,D} f\to L_t f$，证得上述误差收敛。

最后，将任意报告多项式写成 $P(X+W/\sqrt t)$。其条件均值 $a(X)=E_W P(X+W/\sqrt t)$ 与 $P$ 之间的高斯热算子在多项式上可逆。其给定 $X$ 时的第 $n$ 阶噪声 Hermite 系数为 $t^{-n/2}D^n a(X)/n!$，由分部积分。特别与 $W$ 的交叉系数为 $t^{-1/2}E Da$。正交展开得 (3)。

## 噪声阶数分解

以 $e_{n,t}(f)$ 表 $e_t(f)$ 对 $W$ 作条件于 $X$ 的第 $n$ 阶正交投影。各阶系数均允许依赖 $X$。记其协方差算子为 $R_{n,t}$，并写
$$
       T_t=\sum_{n\ge1} n R_{n,t},\qquad
       D_t=\sum_{n\ge2} (n-1) R_{n,t}.
$$
由正交性 $R_t=\sum_{n\ge0} R_{n,t}$，各和按非负二次型理解。沿噪声微分 (1) 得
$$
   \nabla_W e_t(f)=\sqrt t (B_t-C_t)L_t f,\qquad
   \widehat T_t(p)=t\,\widehat L_t(p)^2 V_t(p).
                                                                    \tag{5}
$$
对导数，固定紧支方向可用给定所有正交补后的标量平移公式。其平方积分由 [核的二次界 (4)](precision.md#核与尾部) 支付。对任意有限组正交光滑坐标分部积分并将坐标穷尽，Hermite 导数等距式给 $T_t$。特别 $T_t$ 在物理空间有绝对值的全部多项式位移矩，因为 $V_t$ 是 [精度积分 (6)](precision.md) 中 $\widehat H_t-\widehat B_t^2$，两个位移核各有这一性质。

由 [精度积分 (1)](precision.md)，在任意正紧精度区间上，
$$
          -t\partial_t R_t=T_t,\qquad
          \frac d{d\log t}(t R_t)= t (R_{0,t}-D_t)                 \tag{6}
$$
按积分理解。在零动量和附近也有
$$
 \boxed{\quad
     \frac d{d\log t}\frac{q_t}{1-q_t}
               =t\widehat R_{0,t}(0)-t\widehat D_t(0),
       \qquad
       c\le t\widehat R_{0,t}(0),\ t\widehat D_t(0)\le C .
 \quad}                                                              \tag{7}
$$
最后一式指两项都在同一正紧区间。下文给出零动量连续代表并证明双侧界。

## 原场条件均值也有严格余量

先取 $t=1$。$R_{0,1}$ 是 $E[e_1(f)\mid X]$ 的协方差。为证明其位移二阶矩，写
$$
        R_{0,1}=R_1-\sum_{n\ge1}R_{n,1}.
$$
右端后项是给定 $X$ 时噪声协方差的平均。其核可由两份相关噪声之间的插值得到。给定 $X$，两份标准噪声 $W,W'$ 相关系数 $s\in[0,1]$，报告各自据此计算。对 $s$ 求导后积分，得该后项在 $f,g$ 上等于
$$
        \int_0^1 E\langle\nabla_W e_1(f;W),
                    \nabla_{W'} e_1(g;W')\rangle\,ds .              \tag{8}
$$
由 Hermite 系数逐阶计算即得，(5) 允许绝对求和。代入 (5)，两个 $C$ 的乘积以 $E[C_1(x,z;W) C_1(z,y;W')]$ 的非负核计算，其任意位移矩由 (4) 和 Cauchy 一致控制。含 $B_1$ 的项更直接。故 (8) 是绝对值有一致任意位移矩的卷积核。$R_{0,1}$ 与 $D_1=T_1-R_1+R_{0,1}$ 也如此。各有连续的非负 Fourier 代表，可按精度直接缩放。(6) 从二次型送到每个固定动量的积分等式可先取窄频测试，再用一致上界与支配收敛。

由 (2)，$E[E(e_1(f)\mid X)X(g)]=\langle f,R_1g\rangle$。谱 Cauchy 给
$$
       \widehat R_{0,1}(p)\ge\widehat R_1(p)^2/k(p)
                              \quad\text{几乎处处}.
$$
低频 $\widehat R_1$ 有一致正下界，$k(p)\lesssim |p|^{-2+\epsilon}$。又 $\widehat R_{0,1}$ 为偶函数且有一致二次模，故
$$
           \widehat R_{0,1}(0)\ge c |p|^{2-\epsilon}-C|p|^2 .
$$
选一个固定充分小的环带得严格下界。这一步沿用 [严格平移信息的论证](../zero.md#零动量的缺口)，此处比较对象是已对仪器噪声平均后的预测残差。

## 高阶仪器误差的严格余量

令
$$
    V^{\rm noise}_1(p)=
        E\int_Q |A_1(x,p)-E[A_1(x,p)\mid X]|^2\,dx .
$$
[强实场证明](precision.md#每个有限动量的严格方差) 对此量仍然给 $V^{\rm noise}_1(p)\ge c_L$ 当 $|p|\le L$。原因在于平移只作用于独立噪声，故 $J_p$ 的平移前后期望之差可写成
$$
     E\big[(J_p-E[J_p\mid X])
      (\exp\{u W(\mathbf1_Q)-u^2/2\}-1)\big].
$$
这把原来的 Cauchy 上盖换为噪声条件方差的平方根乘同一常数。对 (5) 的梯度只留去掉其给定 $X$ 均值后的方差，恰是 $\sum_{n\ge2} nR_{n,1}$，于是
$$
   \widehat D_1(p)\ge\tfrac12 \widehat L_1(p)^2 V^{\rm noise}_1(p)
                        \ge c_L/2 \qquad(|p|\le L).
$$
Fourier 公式用同 (8) 的位移矩论证，可取逐点版本。上界由 $D_1\preceq T_1$ 与 $R_{0,1}\preceq R_1$ 得到。换空间单位时 $e_t$ 如原场缩放，噪声正交阶数不变。故两项都按 [精度积分 (7)](precision.md) 中 $\widehat B$ 的方式缩放，得 (7)。

## 范围

(7) 展示了两项可单独估计的误差，精度对数积分中的差在任意区间上有统一常数界。若所有方差一切线都具有各自尺度律，两项在每条切线上必然相等。现有严格界仍允许两项反复交换大小，也没有排除不同切线同时各自配平。

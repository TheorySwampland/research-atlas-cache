# 全轨道上剪切长度核的 Fourier 上盖

采用[单切线的窗 (1)–(3)](window.md)、02 [回归平衡](../../../20261211-ising-c4-02-entropy/balance/return.md)、[双动量核 (1)–(4)](../../../20261211-ising-c4-02-entropy/infinite/kernel.md)、[全轨道能量 (3)](../../../20261211-ising-c4-02-entropy/infinite/speed.md)及各自的候选前提。取非固定实际磁切线集上的伸缩不变正 Radon 测度 $m$，满足上述回归平衡，$0<\int\sqrt{b_X(1)}dm<\infty$。总量允许无穷。记
$$
 \begin{aligned}
    A_*&=\int a_X(1)\,dm,\qquad
    A_0=\frac{\pi^2}{48}\int b_X(1)\,dm,\\
    P_\pm(s)&=k(e^{s/2},\pm e^{-s/2}),\qquad
    P_{\rm e}=(P_++P_-)/2,\qquad P_{\rm o}=(P_--P_+)/2 ,
 \end{aligned}
$$
$k$ 取 02 扣去纯剪切后的长度核。$a_X$ 是[上一页](window.md)对迹谱的长度窗变分值，区别于 02 的单剪切常数。实线 Fourier 取 $\widehat f(\xi)=\int e^{-i\xi s}f(s)ds$。则
$$
 \boxed{\begin{aligned}
       0<A_*&\le A_0,\qquad
       0<P_{\rm o}(0)=P_{\rm e}(0)<A_*,\\
       \widehat P_{\rm o}(\xi)&\ge0,\qquad
       \widehat P_{\rm e}(\xi)\le 2\pi A_*/\cosh(\pi\xi).
 \end{aligned}}                                                     \tag{1}
$$
第二行的首项已由 02 取得。这里的新约束为第二项和尖锐窗系数的选取。$A_*=A_0$ 当且仅当 $m$ 几乎每个 $X$ 的逆质量迹谱都是常数乘 $dM$。未由 (1) 得到矛盾。

## 全轨道的长度窗

按 02 [单位换元](../../../20261211-ising-c4-02-entropy/balance/dispersion.md#回到单条切线)，$a_X(l)=l^{-1}a_{\sigma_{\log l}X}(1)$。逆质量迹的平均谱因伸缩为常数乘 $dM$。由 $b_X(1)=\int M^4 e^{-M}d\rho_{0,X}/(4\pi)$ 和 Tonelli，该常数为 $\pi\int b_X(1)dm/6$。故用常窗及 $\int_0^\infty(\sin u/u)^2du=\pi/2$ 即得 $A_*\le A_0$，
$$
                    \int F_X(t)dm=2 A_*/t .
$$
实际非固定部分的正长度 $Z$ 非零，使用 02 [截锥归约](../../../20261211-ising-c4-02-entropy/balance/cone.md)及[混合积分](../../../20261211-ising-c4-02-entropy/balance/mixed.md)的 $\int B_X(1)dm>0$ 即够，故 $A_*>0$。

对[单条式 (3)](window.md#截断核)作中心积分。左端各项据对角 $F_X(2p)$ 和 Cauchy 可积。为处理另两项，先取 02 [中心截断 (4)](../../../20261211-ising-c4-02-entropy/infinite/cutoff.md)的 $h^2$。两份 $c$ 是 $M^2$ 的有理函数，极点仅在负实轴，无穷端 $O(M^{-2})$，故可用 02 [双动量核 (2)](../../../20261211-ising-c4-02-entropy/infinite/kernel.md#纯剪切的质量参照)换成平坦剪切参照，误差趋零。对参照测度 $(4a_h/\pi)dM$，同号项积分为 $8a_h pr/(p+r)^3$，由
$\int_0^\infty \Re(pr/((p+iM)(r-iM)))\,dM=\pi pr/(p+r)$。
异号项为零，可把实部积分换为整轴复核积分的一半，再向下闭合。两者正是扣除量 $a_h K^0(\sigma p,\sigma' r)$。故
$$
 \boxed{\quad
    \int \Delta_{\sigma\sigma'}(p,r)\,dm
       = \frac{2A_*}{p+r}-k(\sigma p,\sigma' r) .
        \quad}                                                      \tag{2}
$$
没有给两项发散的剪切范数单独赋极限。

以 $\sqrt{pr}$ 乘 (2)，按对数差 $s=\log(p/r)$ 读。两符号求和再除以二及作差再除以二给 $A_*/\cosh(s/2)-P_{\rm e}(s)$ 和 $P_{\rm o}(s)$ 两枚正定核。按 02 [能量稿 (3) 后](../../../20261211-ising-c4-02-entropy/infinite/speed.md#公式)将 07 [压力上盖 (1)](../../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#由两槽能量给逐点下界)用于两符号，有 $P_\pm(s)=O(e^{-|s|/2})$。故两个 Fourier 结论逐点成立，使用 $\widehat{\operatorname{sech}(\cdot/2)}(\xi)=2\pi/\cosh(\pi\xi)$。

由 $P_+(0)=0$ 及 (2) 的对角，$P_{\rm o}(0)=P_{\rm e}(0)=\int\mathcal G_X(1)dm/2$。正下盖由 06 [逐条奇部判别](../../../20261211-c4-06-exterior-response/pencil/single.md#结论)。若 $P_{\rm e}(0)=A_*$，则两符号和的对角对每个 $p>0$ 都为零，故几乎每个 $X$ 在所有正有理数上有 $\mathcal G_X(p)=2F_X(2p)$。由[单条等号](window.md#等号)，正长度 $Z$ 消失，与 $\int B_X(1)dm>0$ 矛盾。得到严格上盖。

## 常窗何时最优

平坦单条迹谱使常窗最优，由余弦 Plancherel 和 $\int f=1$ 即知。反过来若 $A_*=A_0$，则以伸缩及 Fubini 得几乎每枚切线上对几乎每个 $l>0$ 常窗最优。固定这样的切线，令
$$
               H(t)=\int_0^\infty\frac{1-\cos(Mt)}{M^2}\,d\rho_{0,X}(M).
$$
这是偶连续函数，$H(0)=0$，$H(t)=O(|t|)$，由质量增长界可知。对常窗取零均值的实紧支变分，得
$$
              H'(l+s)+H'(l-s)=\text{与 }s\text{ 无关的常数},
                          \qquad 0<s<l .
$$
等式按 $s$ 的分布读取，由 $\sin(Ml)\cos(Ms)$ 的和差式直接得出。再取一次 $s$ 导数，得到 $H''(l+s)=H''(l-s)$。对 $l$ 用紧支测试时，原变分可选在各自的共同内段，质量端有任意逆幂，因此可以在 $0<s<l$ 的开域上作为二元分布使用。换成 $u=l+s,v=l-s$ 即得 $H''(u)=H''(v)$ 于 $u>v>0$，从而 $H''$ 在正轴恒定。增长上盖令此常数为零，故 $H(t)=c|t|$。再取两次分布导数及 Fourier 反演，$\rho_{0,X}$ 为常数乘 $dM$。这一步不将单份迹谱的平坦性提升为切线有尺度律。

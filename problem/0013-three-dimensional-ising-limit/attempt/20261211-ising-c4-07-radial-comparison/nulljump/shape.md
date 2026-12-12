# 变形切口给联合角形状的定量收敛

Lacia，ising-c4-07。采用[正核 (1)–(4)](pick.md)、[大频率假设 (1)](rate.md#结论)及其候选输入，另用[无穷远角能流 (1)–(4)](../metric/celestial.md)、[形状读数 (1)–(2)](../metric/shape.md)和 03 [两光面间的上确界 (3)](../../20261211-ising-c4-03-even-channel/distance.md#任意终点的剖面)。本页需要这些切口公式对所用中心测度有效。在不变概率上照原输入。无穷总量时，若采用 03 [逐纤维结论 (1)–(2)](../../20261211-ising-c4-03-even-channel/outgoing.md)，应按正核稿对含中心的实图先以有限中心支撑穷尽。只用单迹输入的一次平方范数，不积分剪切标签。

## 结论

取单位迹列 $m$，$h(z)=z^{iL}v$，$\nu$ 为真长度处的单位位置概率，$\eta$ 为标准部分静止标架上的单位天球概率，均按[形状稿](../metric/shape.md)的约定。对任意有限个 $g_j\in C_c^\infty(\mathbb R)$，
$$
 \boxed{\displaystyle
     \left\langle m(Nz),\prod_j\nu(g_j)\,m(Nw)\right\rangle
       -
     \left\langle h(z),\prod_j\eta(g_j)\,h(w)\right\rangle
                     =O\left(\frac{\log N}{N}\right)
       \qquad(\Im z,\Im w>0).}                                     \tag{1}
$$
沿用[频率稿 (1)](rate.md#结论)，若其中 $\beta=0$，所有误差可改成 $O(1/N)$。误差在两变量取开上半平面紧片时一致，也适用于对两变量作任意固定阶混合导数。单份测量时，右边所减项就是
$$
            \int_{\mathbb R} g_1(y)\frac{2\,dy}{\pi_{\rm c}(1+y^2)^2}
                               \ \langle h(z),h(w)\rangle.
$$
这是[形状极限 (3)](../metric/shape.md#联合极限)在三迹反交换分支上可用的收敛速度。证明保留多次联合测量，03 [二次输运](../../20261211-ising-c4-03-even-channel/distance.md)比较的是在同一向量下取过一次平均的概率。

## 有界变形的正核

在[正核稿 (3)](pick.md#物理模群中的精确换元)的 $d,r$ 乘积空间，置 $S=-\partial_d^2+H_2$，
$$
        A(z)=1\otimes A_N(z),\qquad
        T(z)f=h(z)\otimes e^{-iS/(4Nz)}f .
$$
在输出上用两份乘子
$$
   F_g=\mu(g(d+x)),\qquad
   G_g=\eta(g(d+ry)).
$$
具体 $x$ 是伸缩后的真横位移，正长度 $\Lambda=\lambda$ 处 $F_g=\nu(g(d+\lambda y))$。$d$ 是外横向坐标，真长度在零时用 $\mu=\delta_0$。$G_g$ 的 $r$ 是右侧参考坐标。每份各自强交换、正且幺。取实光滑紧支 $g$，允许加实常数，记
$$
 Qg(l)=\sup_y\{g(y)-N(l-y)^2/2\},
       \qquad 0\le Qg-g\le\|g'\|_\infty^2/(2N).
$$
可先减共同常数使 $g\le0$，于是 $Qg\le0$。则
$$
  \begin{aligned}
       A^g(z)&=e^{-2iz F_{Qg}}A(z),&
       T^g(z)&=e^{-2iz G_g}T(z),\\
       K^g(z,w)&=
          \frac{A^g(z)^*A^g(w)-T^g(z)^*T^g(w)}
                        {-i(w-\bar z)}
  \end{aligned}                                                     \tag{2}
$$
仍为正定核。若加回共同常数，两列都乘相同的标量全纯函数，按核共轭仍正定。

确实在 $u=N$ 的光面切出的剖面为 $l^2/(2N)+(Qg)(l/N)$，对应整个区域 $O_g$ 在 $u<N$ 的截锥。这个上确界代换不要求 $N>\sup g''$，因用[几何式 (2)](../metric/celestial.md#外截面的精确几何)直接作两次上确界，$g$ 有界即可。小图块的模酉增加一份光面剖面，按同一光面的强交换和正核稿的横向 Fourier 及内部伸缩，原来 (3) 的像要乘 $e^{-ibF_{Qg}}$，$b=2\gamma$。大图块的模酉为 $e^{i(1-e^t)\mathcal A(g)} e^{itD_+}$，而 $\mathcal A(g)=b G_g$，$G_g$ 与 $L$ 强交换。故大图块用 $e^{-ib G_g}$ 乘原来的像。按正核稿的实轴证明和正轴稠密性即得 (2)。在物理图块上只用正实参数，负实参数由全纯收缩及闭边界给出。

对实 $t\ne0$ 在紧支光滑测试上求对角，
$$
       K^g(t,t)=K^0(t,t)+
                   2 A(t)^* F_{Qg} A(t)-2 T(t)^* G_g T(t).
$$
这里 $K^0$ 表 $g=0$ 的核，带上横向自由群。求实轴导数时，指数差商取算子范数极限，余项只需两列强连续。将 $g,-g$ 的等式相加，正性及 $Q$ 的上盖给
$$
  \boxed{\quad
       0\le K^g(t,t)\le 2K^0(t,t)+
                             {2\over N}\|g'\|_\infty^2 I .
           \quad}                                                    \tag{3}
$$
不要求 $g$ 的振幅小。由[实边界式 (4)](rate.md#实边界的小差)，$K^0$ 的对角在每个固定测试上至多
$$
             C\,\frac{\ell_N(t)}{Nt^2},\qquad
                   \ell_N(t)=1+\log_+(N|t|) .
$$
精确地说，对横向变量积分原实边界公式，再加 $\|\partial_d f\|^2/(4Nt^2)$ 即可。同紧支上常数只需有限阶波半范数。若 $\beta=0$，取 $\ell_N=1$。

## 从任意实频率差到全部内点

固定两枚紧支光滑波 $f_1,f_2$，及实光滑紧支 $g_1,\ldots,g_j$。对 $\Phi\in C_c^\infty(\mathbb R^j)$ 设
$$
 \begin{split}
    B_\Phi(z,w)&=\left\langle A(z)f_1,
                         \Phi(F_{g_1},\ldots,F_{g_j}) A(w)f_2\right\rangle\\
          &\hspace{12mm}-
             \left\langle T(z)f_1,
                         \Phi(G_{g_1},\ldots,G_{g_j}) T(w)f_2\right\rangle .
 \end{split}
$$
对任意两枚非零实参数 $t,t'$，写 $s=t'-t\ne0$。在 (2) 取
$$
                     g=-\frac1{2s}\sum_j\omega_j g_j .
$$
于是 $e^{-2is G_g}=\exp(i\sum_j\omega_j G_{g_j})$。光面一边把 $Qg$ 换为 $g$ 的代价至多 $|s|\|g'\|_\infty^2/N$。用 (3) 在 $t,t'$ 的对角上作 Cauchy 估计再乘 $|s|$，按 $\Phi$ 的 Fourier 积分得
$$
 |B_\Phi(t,t')|\le \frac C N
   \left(
    {|s|\sqrt{\ell_N(t)\ell_N(t')}\over |tt'|}
        +{\sqrt{\ell_N(t)}\over|t|}
        +{\sqrt{\ell_N(t')}\over|t'|}
        +{1\over |s|}
    \right).
       \tag{4}
$$
常数只需 $\widehat\Phi$ 的带二阶权一次范数、$g_j$ 的一次导数上盖及波的有限阶半范数。参数可以异号。若仅在同号边界有此式，下述步骤不能直接得到相同的速度。

单独的 $B_\Phi$ 有界反全纯、全纯。先乘有界因子
$$
                   (w-\bar z)\frac{\bar z}{(\bar z-i)^3}
                                      \frac{w}{(w+i)^3}.
$$
在实边界此因子消去 (4) 中近两条轴和对角的所有分母，且足以吸收远处的多项式与对数。故边界上有 $O((1+\log N)/N)$ 一致上盖，按两变量 Poisson 积分，去掉在开内紧片上不为零的因子，得 $B_\Phi$ 的同阶上盖。若 $\beta=0$ 取无对数版本。

特别可用 $\Phi$ 在各 $[-1,1]$ 中取各变量之积。每一 $g_j$ 先除以 $\|g_j\|_\infty+\|g'_j\|_\infty$，最后乘回。于是对乘积的误差上盖是多线性的范数乘积。对复 $g_j$ 分解实虚两部即可。

## 去掉两份外坐标

用[频率稿 (6)](rate.md#在开半平面恢复内部标签)和 $T$ 中自由群的 $O(1/N)$ 误差代入 $B_\Phi$。对乘积读数，得到下式在开半平面紧片的绝对值至多 $C\log N/N$，
$$
 \begin{aligned}
     \int \overline{f_1(d,r)} f_2(d,r)
       \bigg[&
         \left\langle m(2Nr^2z),
                       \prod_j \nu(g_j(d+r\,\cdot))\,m(2Nr^2w)\right\rangle\\
        &-\left\langle h(2r^2z),
                       \prod_j \eta(g_j(d+r\,\cdot))\,h(2r^2w)\right\rangle
           \bigg]\,dd\,dr .
 \end{aligned}                                                       \tag{5}
$$
使用 $h(2r^2z)$ 合法，因为 $L$ 与 $\eta$ 强交换。零长度的波指数小。$f_i$ 可在固定紧片上变动，只需计入有限阶半范数。

给定希望读出的 $g_j(y)$，在 (5) 中允许用依赖 $d,r$ 的测试 $l\mapsto g_j((l-d)/r)$。说明此点。先乘一枚在波的共同支撑上为一的 $d,r$ 光滑紧截断，仍让 $r$ 离零。所得三变量函数光滑紧支，把 $d,r$ 放入更大周期矩形作 Fourier 级数。第 $n$ 份系数按 $l$ 的函数有 $\|\cdot\|_\infty+\|\cdot'\|_\infty$ 范数的任意阶快降，由 $d,r$ 分部即可。相应 Fourier 相位都乘在第二份波上，其有限阶半范数只付多项式。前节的多线性上盖使全部乘积项绝对可和。因此得到 (5) 去掉两份测量中 $d+r\,\cdot$ 后的版本，误差不变。

取 $\int |f|^2dd\,dr=1$。按[频率稿 (7) 的轮廓法](rate.md#在开半平面恢复内部标签)，在 (5) 选 $f_1=f/(z-z_0/(2r^2))$，$f_2=f/(w-w_0/(2r^2))$，沿两条严格包住全部相应点的内紧轮廓积分即可得到 (1)。混合导数由内点 Cauchy 估计。整个论证未假定原始位置概率是纯原子或天球测量具有给定的其他支撑性质。

**停止条件。** 对一般有界连续 $g$，或次数随 $N$ 增加的乘积，这个证明没有给同一速度。它也没有证明 $K_*$ 必为零。若需要进一步排除正损失，应使用上述有限形状误差与独立不等式的相互制约。

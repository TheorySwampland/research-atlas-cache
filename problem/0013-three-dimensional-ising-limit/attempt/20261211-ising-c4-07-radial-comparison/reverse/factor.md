# 复频率下的整份形状比较

Lacia，ising-c4-07。采用[解析收缩 (1)–(2)](bridge.md)、[实长度振荡极限 (1)](../metric/front.md)、[正核的两列](../nulljump/pick.md#结论)、[内点换元 (6)–(7)](../nulljump/rate.md#在开半平面恢复内部标签)及各自候选前提。只用单位单迹列。下文保留正长度和零长度两部分，不要求 $K_*$ 有限。在额外的实轴二阶式下再给速度。

## 结论

$J$ 是归一单迹质量嵌入，标签为 $v$，$\|v\|=1$，$h(z)=z^{iL}Ev$。记 $V=J\mathcal H$，$\mathcal H$ 是三半阶变换，$m$ 是 $V$ 在正长度上的对数 Fourier 乘子。$\nu$ 为真长度处单位形状，$\tau$ 为标准部分的天球形状，二者都取值于实轴上质心零、方差一的概率空间 $\mathcal S$，用 $W_2$ 距离。取开上半平面内的紧集 $D$，$N\ge2$。置
$$
      \epsilon_N(D)=\sup_{z\in D}
                   \left(\|m(Nz)\|^2-\|h(z)\|^2\right)_+.
$$
由[长度极限 (1)](../metric/front.md#记号及结论)和局部一致 Cauchy 上盖，$\epsilon_N(D)\to0$。

对任意有界 Lipschitz 函数 $G$ 于 $\mathcal S$，所有 $z,w\in D$，有
$$
 \boxed{\begin{aligned}
   &|\langle m(Nz),G(\nu)m(Nw)\rangle
               -\langle h(z),G(\tau)h(w)\rangle|\\
   &\qquad\le C_D\left(\epsilon_N(D)\|G\|_\infty+
                \frac{\|G\|_\infty+\operatorname{Lip}(G)}{\sqrt N}\right).
 \end{aligned}}                                                     \tag{1}
$$
这是整个 $W_2$ Lipschitz 球的一致比较，允许测试依赖 $N$。在[三迹分支的二阶式 (1)](../nulljump/rate.md#结论)下，$\epsilon_N(D)=O_D(\log N/N)$，因而 (1) 右端只需后一项。对固定光滑有限乘积，[原来 (1)](../nulljump/shape.md#结论) 的误差阶更小。

取 $I\Subset(0,1)$，$p_w^*$ 为[单位两位置概率](weight.md)。存在同为开上半平面内的紧集 $D'\supset D$，使对每个 $w\in I,\ d\ge0,\ z\in D$ 有
$$
 \boxed{\qquad
   \|\mathbf1_{\{W_2(\nu,p_w^*)\le d\}}m(Nz)\|^2
                    \le C_{D,I}\left(d^2+N^{-1}+\epsilon_N(D')\right).
       \qquad}                                                      \tag{2}
$$
在二阶式下，右边为 $O_{D,I}(d^2+(\log N)/N)$，若二阶式的对数系数为零，可改为 $O_{D,I}(d^2+1/N)$。此式对小窗强于直接磨光使用 (1)。

## 解析分解

沿用[正核稿](../nulljump/pick.md)，取 $H_2=-\partial_r^2+2/r^2=\mathcal H M^2\mathcal H$，
$$
    A_N(z)=e^{-iNz\kappa}V e^{iNz r^2},\qquad
    T_N(z)f=h(z)\otimes e^{-iH_2/(4Nz)}f .
$$
第一份先取参考长度紧支，按 $V$ 的长度支撑给全纯收缩。$F$ 是[整空间解析收缩](bridge.md#结论)。有精确分解
$$
 \boxed{\qquad
         F(2Nz) A_N(z)
            = -e^{i\pi/4}\,(2N)^{iL}\,T_N(z) .
       \qquad}                                                      \tag{3}
$$
只须在正实轴核验并用全纯边界唯一性。置 $b=2Nz>0$，[正轴边界 (1)](bridge.md#结论) 与 $A_N$ 的两份 $\kappa$ 相位抵消，左边为
$$
    b^{iL}Ev\ \otimes\
         \left(e^{ibM^2/2} b^{iP}\mathcal H e^{ibr^2/2}\right),
       \qquad P=-i(M\partial_M+1/2).
$$
括号内核为
$$
      \sqrt{2b/\pi}\ e^{ib(M^2+r^2)/2}
                 \left(\frac{\sin(bMr)}{bMr}-\cos(bMr)\right).
$$
它恰为 $-e^{i\pi/4}e^{-iH_2/(2b)}$，用[正核稿 (3) 后](../nulljump/pick.md#物理模群中的精确换元)中三维一次球谐波自由群核的复共轭即可。证 (3)。特别[截锥正核 (1)](../nulljump/pick.md#结论)在这里也由 $F$ 的收缩再生核直接给出。该步使用的是位置支撑和内外模标架，没有预设频率的对数修正。

## 对任意 Lipschitz 乘子的交织

取实有界 Lipschitz 函数 $g$ 于 $\mathcal P_2$。记 $g_0=g(\sigma),\ g_1=g(M\tau)$，$\sigma$ 为未归一源位置。由[分离谱窗 (2)](bridge.md#结论)有
$$
      \|F(2Nz)g_0-g_1 F(2Nz)\|
                        \le C_D \operatorname{Lip}(g)N^{-1/2}.
                                                                    \tag{4}
$$
若 Lipschitz 常数非零，可先除去该常数。把两个实值测量均按步长 $N^{-1/2}$ 分成连续区间，每片中用其左端值替换，总误差至多 $2N^{-1/2}$。相差 $j$ 格的单块有上盖
$|j|N^{-1/2} \exp[-(\min_D\Im z)(|j|-1)_+^2]$。固定 $j$ 时各块的输入和输出分别正交，范数上盖不变，对 $j$ 求和即得。

若 $G$ 给在 $\mathcal S$，选一份正紧长度窗 $[a,b]$。对 $\lambda=\sqrt{\sigma(x^2)}$，定义
$$
         g(\sigma)=\chi(\lambda)G(\sigma/\lambda)
$$
在 $\lambda=0$ 取零，$\chi$ 支在正紧段，在 $[a,b]$ 为一，$0\le\chi\le1$。因 $|\lambda-\lambda'|\le W_2(\sigma,\sigma')$，在两长度均有固定正下界时，归一形状距离至多原来距离的常数倍。故
$\operatorname{Lip}(g)\le C(\|G\|_\infty+\operatorname{Lip}(G))$，$\|g\|_\infty\le\|G\|_\infty$。

## 带形状的下界

对实 $G$，任意固定个数的 $z_i\in D$，记
$$
    R_N^G(z,w)=
      \frac{\langle m(Nz),G(\nu)m(Nw)\rangle
              -\langle h(z),G(\tau)h(w)\rangle}{-i(w-\bar z)} .
$$
则
$$
 \boxed{\quad
     [R_N^{G^2}(z_i,z_j)]_{ij}
       \ \ge -\frac C{\sqrt N}
              \|G\|_\infty(\|G\|_\infty+\operatorname{Lip}(G))\,I .
       \quad}                                                       \tag{5}
$$
$C$ 依赖于点数及 $D$。先取紧支光滑 $f$，位于 $[a,b]$ 内且 $\int2r^2|f|^2dr=1$。将 (4) 所取的 $g$ 用于
$$
       B_z=g_0 A_N(z),\qquad
                 \widetilde B_z=F(2Nz)B_z .
$$
全纯收缩的正核给
$$
            \frac{B_z^*B_w-\widetilde B_z^*\widetilde B_w}{-i(w-\bar z)}
                       \succeq0 .
$$
此处用 $I-F(2Nz)^*F(2Nw)$ 的次序，可把[解析收缩最后的再生核](bridge.md#边界恒等与两点比较)用于 $z\mapsto F(-\bar z)^*$ 再换实部符号。由 (3)–(4)，
$$
       \widetilde B_z
          =-e^{i\pi/4}(2N)^{iL} g_1 T_N(z)
                        +O_D(\operatorname{Lip}(g)N^{-1/2}),
$$
因为 $g_1$ 与 $L$ 强交换。

对 $f_1,f_2$ 为 $[a,b]$ 内光滑有界族，[内点换元 (6)](../nulljump/rate.md#在开半平面恢复内部标签)和 $\|(e^{-iH_2/(4Nz)}-1)f_i\|=O_D(N^{-1})$ 将正核的配对换为
$$
   \int 2r^2\overline{f_1(r)}f_2(r)\,
                  R_N^{G^2}(2r^2 z,2r^2 w)\,dr
     + O_D\left(\frac{\|G\|_\infty(\|G\|_\infty+
                                       \operatorname{Lip}(G))}{\sqrt N}\right).
$$
用到了 $h(2r^2 z)=(2r^2)^{iL}h(z)$，以及 $\chi=1$ 在两窗支撑上。上述误差对轮廓中的两波一致。具体取开上半平面中固定正向闭轮廓 $\Gamma$，内部严格包含 $z_j/(2r^2)$ 在 $a\le r\le b,\ z_j\in D$ 的全部可能值。在轮廓上取
$$
                   f_{j,z}(r)=\frac{f(r)}{z-z_j/(2r^2)} .
$$
正核两槽以这些波按 $\overline{dz/(2\pi i)},dw/(2\pi i)$ 积分，矩阵仍正，由有限和逼近即可。误差估计用于固定的轮廓紧集。主项按 Cauchy 及 $f$ 的归一就是 (5) 左边。这是[内点换元稿 (7)](../nulljump/rate.md#在开半平面恢复内部标签)中的同一轮廓技巧。若 $G=1$，可不取长度截断，直接以 $g=1$ 作同一证明，省去 (4) 的误差，(5) 右端换为 $-C I/N$。

对 $\|G\|_\infty\le1$ 的实 $G$，(5) 分别取 $\sqrt{2+G}$ 和 $\sqrt{2-G}$。在 $z,w$ 两个点上，可给 $R_N^{2\pm G}$ 各加 $C(1+\operatorname{Lip}(G))I/\sqrt N$ 使为正。两矩阵的和在每个对角上至多 $C_D\epsilon_N(D)+C(1+\operatorname{Lip}(G))/\sqrt N$。用正矩阵的 Cauchy 估计后相减，得 (1)。任意实 $G$ 用齐次性，复 $G$ 分实虚两部。

## 固定权重的二次小窗

取 $F_z=F(2Nz)$。对固定正紧段内单位二次范数的光滑紧支 $f$，以 $\zeta$ 遍历某个稍大的固定开上半平面紧集。从 (3) 和收缩性得
$$
   \begin{aligned}
     \|A_N(\zeta) f-F_\zeta^* F_\zeta A_N(\zeta) f\|^2
       &\le\|A_N(\zeta)f\|^2-\|T_N(\zeta)f\|^2\\
       &\le\epsilon_N(D')+C_f/N .
   \end{aligned}                                                     \tag{6}
$$
第一步用 $0\le I-F_\zeta^*F_\zeta\le I$，第二步用内点换元 (6)，取 $D'$ 包含所有 $2 r^2\zeta$，$r\in\operatorname{supp} f$。

源块取 $a\le\Lambda\le b,\ W_2(\nu,p_w^*)\le d$，其中 $[a,b]$ 覆盖 $f$ 支撑。设 $r=\Lambda,\ m_0=M$，有
$$
      W_2(r\nu,m_0\tau)^2
          =(r-m_0)^2+r m_0 W_2(\nu,\tau)^2
                    \ge \tfrac12 r^2 W_2(\nu,\tau)^2 .
$$
末步关于 $m_0\ge0$ 取最小，并用 $W_2(\nu,\tau)^2\le2$，后者因同序分位协方差非负。按 $j=0,1,\ldots$ 把天球分为
$j\le\sqrt N(W_2(\tau,p_w^*)-d)_+<j+1$
的层。由[实尺度支撑 (2)](bridge.md#结论)，$F_\zeta^*$ 从第 $j$ 层投到该源块的范数至多 $e^{-c j^2}$，共同 $c>0$。另一方面 $F_\zeta A_N(\zeta) f$ 在各层的范数至多
$$
                     C_I(d+(j+1)/\sqrt N).
$$
的确由 (3)，整枚输出静止自旋为零，故可用[转角窗 (1)](weight.md#结论)。求和及 (6) 给源块上 $A_N(\zeta) f$ 的范数上盖 $C(d+N^{-1/2}+\sqrt{\epsilon_N(D')})$。

最后用内点换元将该块还原为
$\mathbf1_{\{W_2(\nu,p_w^*)\le d\}}m(2Nr^2\zeta) f(r)$
在 $d r$ 上的二次范数，误差 $O_f(1/N)$。取前节轮廓使其内部严格含 $z/(2r^2),\ z\in D,\ r\in[a,b]$。上述估计对 $\zeta$ 在轮廓上一致。对每个 $r$ 以 Cauchy 公式取 $\zeta=z/(2r^2)$，分母与零有共同正距。用向量二次范数的三角不等式和 $\|f\|=1$ 得 (2)。

在 $\beta=0$ 的二阶式下，$\epsilon_N(D')=O(1/N)$ 也可直接由[正核对角 (5)](../nulljump/rate.md#实边界的小差)及其后轮廓证明读出，或用[形状误差 (1)](../nulljump/shape.md#结论)的空乘积。这里的 $m(Nz)$ 均在开上半平面固定内角，常数不能在 $z$ 趋实轴时照用。

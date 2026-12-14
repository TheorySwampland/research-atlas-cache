# 在原场上逐段控制截锥导数的几何平均

## 1　结论

采用[全纯缺陷 (1)–(5)](rgplus.md)、[中点压力 (1)–(2)](pressureloss.md)及其候选条件。本页只用通常的伸缩流，不要求支撑上有[磁加权概率](rgplusmean.md)。记
$$
       J_W(R)=8R^2(k_W^+)'(R)-1\ge0,\qquad
       m_W(T)=\sqrt{2T}\,K_W(\sqrt{2T}).
$$
这里 $K_W$ 是单位距值为一的磁二点，$B_W(T)=k_W^+(2T)-k_W^+(T)$，$h(W)=-K_W'(1)$。均为纸面候选。

**定理。** 令 $w(s)=\frac\pi2\sin(\pi(s-1))$ 于 $[1,2]$，令 $\mathcal A$ 是与固定点集不交的任一紧伸缩不变集。存在 $c>0$，对每个 $W\in\mathcal A$ 和每个充分大实数 $T$ 有
$$
 \boxed{\quad
     \exp\int_1^2 w(s)\log J_W(Ts)\,ds\ \ge\ c\,T m_W(T),
         \qquad B_W(T)\ge c' m_W(T).
 \quad}                                                           \tag{1}
$$
可将 $[1,2]$ 换成任意固定正长度的正紧段，积分用 $w(s)ds$ 的仿射像，$B$ 也取该段两端的截锥差。若 $W$ 在非平凡周期圈上，$m_W(T)\asymp T^{-(d-1/2)}$，$d$ 是一个周期内 $h/2$ 的时间平均。此时 (1) 在**每个相位、每个充分大尺度、每段**给同一幂次，而非仅在相位积分后成立。

更一般地，令 $\pi$ 是通常伸缩的遍历不变概率，几乎处处非固定，允许支撑还含固定点。令 $\bar\delta=\int(h-1)d\pi/2$。对任意 $\eta>0$ 有

$$
 \begin{split}
  \pi\big\{W:\exp\int_1^2 w(s)\log J_W(Ts)\,ds
                  \ge T^{1-\bar\delta-\eta}\big\}&\longrightarrow1,\\
  \pi\big\{W:B_W(T)\ge T^{-\bar\delta-\eta}\big\}&\longrightarrow1 .
 \end{split}                                                       \tag{2}
$$

两条下界对几乎每个 $W$ 还同时成立于对数密度一的实尺度集，亦成立于自然密度一的二幂指标集。这里采用截锥磁读数的可测版本。因 $\bar\delta<1/4$，截锥涨落的这一限制远强于仅由单调性得出的正号。$B_W(T)$ 仍可随 $T$ 衰减，本页没有排除这样的运动。

## 2　把整段小量改为几何平均

先固定底场 $X$。令 $u,A,D$ 依[全纯缺陷第 2–3 节](rgplus.md)定义。现在将缺陷略作平移，
$$
      F_\epsilon(z)=\big((z-\epsilon)A-iD\big)u(z).
$$
这样在 $z=\epsilon-is$ 上恰有
$$
    \|F_\epsilon(\epsilon-is)\|^2
       =\epsilon n_X(\epsilon)\,J_{\sigma_{\frac12\log\epsilon}X}
                                            (s/(2\epsilon)),         \tag{3}
$$
连全纯化的误差也不必加在对数里。

假设 $|P_0(X)|\ge c_0$，$P_0$ 是中点压力。由缺陷稿证明中的两范数平方差及它们的统一上界，有 $\|F_\epsilon(1)\|\ge c_1>0$ 于一切充分小 $\epsilon$。取单位对偶使标量全纯函数 $f_\epsilon$ 在该点达此下界。对任意固定非退化正紧段 $I$，令 $w_I$ 为 $w(s)ds$ 在 $I$ 上的仿射像密度。有
$$
          \int_I w_I(s)\log\|F_\epsilon(\epsilon-is)\|\,ds
                    \ge -C(I,c_0).                                 \tag{4}
$$
对端点有共同上盖且长度有共同正下盖的这类段，常数可统一。

证明中要处理 $\log^+$ 和 $\log^-$ 的抵消，因而使用给定的正弦权。记 $x=\Re z-\epsilon$，$s=-\Im z$，令 $u(x,s)=\log|f_\epsilon(\epsilon+x-is)|$。这是次调和函数，在任一所需有界窗口 $0<x<1$ 上有
$$
                 u(x,s)\le C+M\log(1/x)
$$
的统一上盖，见缺陷稿第 4 节。另在任意固定右半平面内紧区域上它有一致局部 $L^1$ 上盖。后一结论可由正规族直接看出。若不成立，抽出局部一致收敛的子列，因 $|f_\epsilon(1)|\ge c_1$，极限非零函数。每个小闭盘稍加大至极限函数在圆周不为零，盘内所有零点数一致有界而且与圆周有一致距离。除去这些零点因子后由最大最小值原理取对数一致有界，每个 $\log|z-z_j|$ 的局部一次积分一致有界，矛盾。

取 $\lambda=\pi/|I|$ 和非负光滑截断 $\chi(x)$，在 $[0,1/4]$ 为一，$x\ge1/2$ 为零。在条形 $x>0,s\in I$ 取
$$
           \Psi(x,s)=\chi(x)\frac{\sinh(\lambda x)}{\lambda}w_I(s).
$$
$\Psi\ge0$，在 $0<x<1/4$ 内调和。边界 $x=0$ 处外法导数为 $-w_I(s)$，两侧 $s\in\partial I$ 处外法导数非正且模至多 $Cx$。由 Green 公式，
$$
 \int_I w_I(s)u(0,s)\,ds
 = \int\Psi\Delta u-\int u\Delta\Psi
   -\int_{s\in\partial I} (-\partial_n\Psi)\,u\,dx .
$$
第一项非负，第二项由内紧区域的 $L^1$ 界控制，第三项只需正部的多项式对数上盖。可先把 $u$ 换成 $\tfrac12\log(|f_\epsilon|^2+\tau^2)$，再送 $\tau\downarrow0$ 以处理边界零点。于是对标量成立 (4)，向量范数更大。此法无须对整个边界作 Hardy 可积假设。

## 3　选取一段中点压力

设 $Z=\sigma_{\frac12\log(2T)}W$。若存在 $|t|\le D$ 使 $X=\sigma_t Z$ 满足 $|P_0(X)|\ge c_0$，则取
$$
     \epsilon=e^{-2t}/(2T),\qquad I=[e^{-2t},2e^{-2t}].
$$
此时 $\sigma_{\frac12\log\epsilon}X=W$，且
$$
        n_X(\epsilon)^{-1}
          =\epsilon^{-1/2}K_W(\epsilon^{-1/2})\asymp_D m_W(T).
$$
把 (3) 代入 (4)，即得 (1) 第一式，常数只额外依赖 $c_0,D$。第二式由 Jensen 及
$$
          B_W(T)=\frac1{8T}\int_1^2 [1+J_W(Ts)]\,\frac{ds}{s^2}
$$
得到。

按[中点压力 (1)](pressureloss.md)，
$$
               4P_0=\tfrac12 \dot V+\mathcal E ,
$$
其中 $V$ 有界，$\mathcal E\ge0$ 且在远离固定集的紧集上一致严格正。若 $W\in\mathcal A$，则沿 $Z$ 的轨道在 $[0,D]$ 上取平均，选 $D$ 为一致大常数，势只留下小的端点项。故总有 $t$ 使 $P_0(X)\ge c_0>0$。这给 (1)，也适用于在某个时间方向最终一直停留在同一远离固定集的紧集的情形，只须达到所用时段。周期结论按磁二点的伸缩乘法式或对 $h$ 作周期积分即得。

## 4　一般遍历分支

设 $\pi$ 如第 1 节。因 $\mathcal E$ 有界且在非固定点严格正，$\int\mathcal E\,d\pi>0$。记 $A_D$ 为满足
$$
      \frac1D\int_0^D P_0(\sigma_t Z)\,dt\ge c_0
$$
的 $Z$ 的集合。取 $0<c_0<\int\mathcal E\,d\pi/4$，由遍历定理 $\pi(A_D)\to1$。对 $Z\in A_D$ 应用第 3 节，仍用固定 $D$。又
$$
        \log m_W(T)=\int_0^{\frac12\log(2T)}
                            [1-h(\sigma_t W)]\,dt .
$$
除以 $\log T$，几乎处处趋于 $-\bar\delta$。因 $Z$ 的分布也是 $\pi$，先令 $T\to\infty$ 再令 $D\to\infty$，得 (2)。

最后，对每个固定正整数 $D$，沿 $T$ 的对数时间对 $\mathbf1_{A_D}(Z)$ 取平均几乎处处趋于 $\pi(A_D)$。先固定 $D$ 吸收常数，再使 $D\to\infty$，得到对数密度一。二幂列的时间步为 $\frac12\log2$，可能不遍历。取 $D_j$ 使 $\sum_j\pi(A_{D_j}^c)<\infty$。各相应坏指标上密度按离散遍历定理几乎处处有极限，且积分为 $\pi(A_{D_j}^c)$。故几乎处处这些坏频率随 $j\to\infty$ 趋零，结论成立。

## 5　不能由稀疏尖峰承担

由[全纯缺陷稿 (3)](rgplus.md)在 $\epsilon=1$ 的等式，$T(y)\lesssim1+y^2$（这里的 $T(y)$ 表示该稿中的长度平方期望），故 $J_W(R)\le C R^2$ 于 $R\ge1$ 一致成立。在 (1) 的情况下，对任意 $a>0$ 设
$$
   p_T(W)=\int_1^2 w(s)\mathbf1_{\{J_W(Ts)\ge T^{1-a}m_W(T)\}}\,ds .
$$
用好集上的全局上界和坏集上的门槛分别控制对数的积分，得
$$
     \liminf_{T\to\infty}\inf_{W\in\mathcal A} p_T(W)
                 \ge \frac{a}{1+\delta_++a}.
$$
确实 $m_W(T)\gtrsim T^{-\delta_+}$，故 $a\log T-O(1)\le p_T((1+\delta_++a)\log T+O(1))$。权 $w$ 有界，故相应的普通长度也有正下界。

**局限。** 即使在整条周期圈上，$m_W(T)$ 也是衰减幂。模单调性和有限全锥值尚可与 (1) 共存。几何平均排除了全部大值只来自极少数尖峰的说明，依然缺少真实格点上从反面控制临界幂的机制。

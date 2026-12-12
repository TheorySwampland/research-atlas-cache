# 三个高度上循环交换两种颜色

Lacia，`ising-trace`。题定原格。采用[单位立方换色 (1)–(5)](exchange.md)、[方向比 (4)–(5)](log.md)、[球外荷 (3)](flux.md)、`t16y` [二阶磁秩 (1)][spin]与[严正磁荷 (2)][charge]、[零阶磁秩 (2)][signed]、02 [端点平衡 (7)][balance]及 07 [选定固定点][select]等候选。与[换色累计](cost.md)的区别是把独立样本全去掉，比较时每一个高度恰有一枚 $00$ 和一枚 $11$。不需输入任何尺度幂或剪切单位。

## 纯原格判据

沿用[换色 (1)](exchange.md)，置
$$
     K(i,j)=E[H_0\,\sigma_{c_i} Z_{11}(p_j)]\ge0 .
$$
对整数 $L>1$ 取 $m=Ln$，定义
$$
 \Gamma_n(L)=n\log
       \frac{K(n,n+1)K(n+1,m)K(m,n)}
            {K(n+1,n)K(m,n+1)K(n,m)} .                            \tag{1}
$$
任何分别依赖行和列的正乘子均相消。只用 $L$ 充分大、固定 $L$ 下 $n$ 充分大的范围，六项都严格正。则
$$
 \boxed{\qquad
      \text{完整 C}\quad\Longleftrightarrow\quad
        \limsup_{L\to\infty}\ \liminf_{n\to\infty}\Gamma_n(L)\ge0.
       \qquad}                                                       \tag{2}
$$
若 C 失败，有一条共同的实际列 $X_{n_i}\Rightarrow X$ 和 $\eta>0$，使每个充分大的固定整数 $L$ 都有
$\lim_i\Gamma_{n_i}(L)<-\eta$。若 C 成立，$\lim_{L\to\infty}\limsup_n|\Gamma_n(L)|=0$。尚未证明循环交换的这一侧上界或下界。没有交换两次极限。

## 两条远边

在实际切线上用 $M=-\partial_1\partial_2 X$，$T=T_{12}(0)$，写
$$
        k(s,t)=\langle T X(se_3) M(te_3)\rangle,\qquad
        \kappa(t)=\langle X(0)X(te_3)\rangle .
$$
设 $s$ 限在 $[1/2,2]$，$t$ 足够大。用外响应
$$
     a(s)=-L_{2,12}\big(T X(se_3)\big),\qquad
     b(s)= L_0\big(T M(se_3)\big).
$$
两者均有共同正上下界。第一项直接用[严正磁荷 (2)][charge]的末行，轴上保留 $00$ 色。第二项由[球外荷 (3)](flux.md)及旋转得到。具体对 $y$ 离零，$L_0(TX(y))=-\tfrac32 a_*(X_{[|y|]}) y_1y_2 |y|^{-5}$，$a_*$ 为该稿的 $a$，$L_0$ 由远根定义所以平移不变。在轴上作 $-\partial_1\partial_2$ 即给
$b(s)=3a_*(X_{[s]})/(2s^5)>0$。

有某个正的余幂，连同 $s$ 的一阶导数都满足
$$
 \begin{aligned}
     k(s,t)&= \frac{\kappa''(t)-\kappa'(t)/t}{t^2}
                              [a(s)+O(t^{-\epsilon})],\\
     k(t,s)&=\kappa(t)[b(s)+O(t^{-\epsilon})] .
 \end{aligned}                                                       \tag{3}
$$
第一行内侧 $T X(se_3)$ 绕第三轴是正弦二次角频率，按[单角首项][spin]主项为 $-a(s)\partial_1\partial_2 X(0)$。外端 $M(te_3)$ 以半径小固定倍 $t$ 的壳代表，代价 $C t^{-2}\sqrt{\kappa(t)}$。余项付 $O(t^{-2-\epsilon}\sqrt{\kappa(t)})$。主系数是径向核的 $\partial_1^2\partial_2^2$，由[磁角阶 (2) 后][spin]正谱下盖可比于 $t^{-4}\kappa(t)$。第二行用[零阶磁秩][signed]的切线式，外端只付 $C\sqrt{\kappa(t)}$。

这里可以先在 $s$ 处把各固定阶磁点导数换成同一个固定小壳内的有界代表，见[磁点插入][point]，应力另占原点处不交的小壳。对内端取沿第三轴的任意固定阶导数不改第一行的角频率。于是两行除显式主因子后有统一二阶导数界。极限一致与内插给 (3) 的一阶余幂以及各荷的一阶连续性。计算 $b$ 时在邻域使用零阶磁秩同理，横向取导再用高两阶上盖。所有固定几何下的极限关于切线连续，由分离核连续和远端的统一逼近。

## 近边与远边合并

由换单位，
$$
     \frac{a(s)}{b(s)}=s^4\,\alpha(X_{[s]}),\qquad
          \alpha(X)=a(1)/b(1).
$$
这是[磁荷稿 (2) 后][charge]中二阶读数的 $s^{-1}$ 与零阶导数读数的 $s^{-5}$。保持 $L$ 固定且足够大，沿任意 $X_n\Rightarrow X$，
$$
      \lim\Gamma_n(L)
           =-2(1+P/V)
               +\partial_s\log\frac{k(s,L)}{k(L,s)}
                                  \bigg|_{s=1} .                   \tag{4}
$$
$P=-Q_1(X),V=Q_2(X)$。第一项用[换色 (3)](exchange.md)。其余四项必须保留格点一阶差分。在任意分离紧段，
$$
       \frac{n^5}{q_n} K([ns],[nt])
                         \longrightarrow h_* k(s,t),
$$
其中 $q_n=E[\sigma_0\sigma_{c_n}]$，$H_0$ 的定标 $h_*$ 见[换色 (5)](exchange.md)。$Z_{11}$ 是负的两个横向单位中心差分之积。由[磁点差分 (5)](pin.md)和各端分离壳，缩放后的任意固定阶磁位置差分均有共同上盖。差分分部和等度连续故给上述导数极限，亦可先传未差分的三点。由 (3) 和四颜色正性可再核 $h_*>0$。这证明固定 $L$ 的分母下盖与 (4)。

因此固定切线时右边在 $L\to\infty$ 后变为
$$
              W(X)=2(1-P/V)+\dot{\log\alpha}(X) ,                  \tag{5}
$$
误差对全部切线一致，点为对数伸缩导数。若全部切线固定，则 $P=V$ 且 $\alpha$ 沿轨道恒定，足得 (2) 所述强逆向。

反之若 $W\ge0$ 在全部实际切线上成立，写 $D=Q_0-G$，$G$ 为[轴向 (4)](axis.md)的单位值。由[方向比 (5)](log.md)有
$$
    \partial_{\log r}\log\frac{\alpha}{P D^{1/3}}
       \ \ge\ W+\left(\frac3P+\frac1D\right)G .
$$
这里 $x-1\ge\log x$ 用于 $x=P/V$，另外两份非线性余量均非负。左边是有界连续函数的有界轨道导数，在非固定处必严格为正。这违反[回归平衡 (7)][balance]。故 C 失败时必有 $W(X)<0$ 的一条实际切线，由 (3)–(4) 及该切线的任一实际列得 (2) 和所称共同负差。这个论证不需非固定轨道有不变概率。

## 任意小区间和确定的唯一权

对单条 $X$ 令
$$
 \begin{aligned}
    \mathcal D(s)&=\frac{\kappa''(s)-\kappa'(s)/s}{s^2\kappa(s)},\\
    \mathcal C(s,t,u)&= k(s,t)k(t,u)k(u,s)-k(t,s)k(u,t)k(s,u) .
 \end{aligned}
$$
若这条切线在任意一个非空开区间内对全部 $0<s<t<u$ 有 $\mathcal C(s,t,u)=0$，则在整条正轴上有
$$
 \boxed{\qquad
     \mathcal D(s) k(s,t)=\mathcal D(t) k(t,s),\qquad
     \frac{a(s)}{b(s)}=\frac1{\mathcal D(s)} .
          \qquad}                                                   \tag{6}
$$
只须在有序三元组域的任一非空开集取零，开集可依赖单条切线。确实由[分离解析 (1)](../20261211-conformal-locality/stress/kernel.md)，解析恒等将零扩至整个连通有序域。固定 $s<t$ 先在 $\mathcal C(s,t,u)=0$ 令 $u\to\infty$，由 (3) 得
$$
              k(s,t) a(t) b(s)=k(t,s)b(t)a(s) .
$$
反过来在 $\mathcal C(v,s,t)=0$ 送 $v\downarrow0$。以 $v$ 作共同长度单位，$s/v,t/v$ 同时趋向无穷，用 (3) 统一余幂。此时
$k(v,s)/k(s,v)=(a(v)/b(v))\,\mathcal D(s)(1+o(1))$，同式对 $t$。因此得到 (6) 第一式。大倍率分离时 $k$ 严格正，合并两式知 $(a(s)/b(s))\mathcal D(s)$ 是与 $s$ 无关的正常数。对任意两点可取一个同时足够远的比较点。再用 $k(s,u)/k(u,s)\sim (a(s)/b(s))\mathcal D(u)$ 与第一式比较，常数必须是一。这说明可使核对称的正行权若存在，只能是 $\mathcal D$ 的常数倍。

所以在本文全部候选前提下，完整 C 还等价于每一条实际切线分别在某个非空开集满足循环乘积相等。充分性可以在 $s=1,t=1+h$ 用 (6)，再由[倾角 (1)](tilt.md)的共线极限送 $h\downarrow0$。具体 $k(s,t)=K_X(t-s)a_1$，$k(t,s)=K_X(t-s)a_2$，因 $a_1$ 在此标长腿，横向混合导数只留下该对角系数。于是 $\partial_h\log[k(1,1+h)/k(1+h,1)]|_{0+}=-2(1+P/V)$，而 (6) 两式给同一导数为 $-4-\dot{\log\alpha}$。从而 (5) 为零，前节适用。必要性由 C、[共形三点 (4)](mobius.md)给出 $k(s,t)=c\kappa(|s-t|)|s-t|/(s t^5)$，常数 $c$ 与位置无关，故循环乘积相等。这个无向等式的测试可在任意小的固定开集，但没有从局部解析性取得有向不等式的延拓。

[spin]: ../20261211-scale-rigidity/mirror/spin.md
[charge]: ../20261211-scale-rigidity/mirror/charge.md
[signed]: ../20261211-tangent-uniqueness/higher/signed.md
[point]: ../20261211-conformal-locality/local/point.md
[balance]: ../20261211-ising-c4-02-entropy/balance/return.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md

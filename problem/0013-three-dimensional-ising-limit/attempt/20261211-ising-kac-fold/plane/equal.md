# 同律时整对报告的过界互信息

采用[反向熵稿](reverse.md)、[单直径](../transport/disk.md)及[数值极限](../transport/limit.md)的候选输入。固定共同的充分弱信号 $s>0$。两条格距列的场切线**相同**。记该切线面报告在两半之间的互信息为 $I_s$。下文给出的格距极限次序有意义，不把两份有限格表假定为相同。

**结论。** 设 $D_{\rm f}=I((U_A,V_A);(U_B,V_B))$，则
$$
 \boxed{\qquad
 \lim_{\lambda\to\infty}\limsup_{n\to\infty}
                        |D_{\rm f}-I_s|=0 .
 \qquad}                                                            \tag{1}
$$
连同[不同律下盖](information.md)，只要能在足够弱的固定信号上使该互信息除以 $\log\lambda$ 在规定极限次序中有与信号无关的上界，就排除了不同切线。上盖的具体量词见末节。未证明原格满足所需上界。

## 同一边际正核的有限维估计

设中心化有限维光滑密度 $p$ 两侧曲率有界且严格为正，协方差 $H$ 的谱在固定正紧区间。对两份同律用 $e^{\lambda z\cdot z'}$ 缩放，$r=1/\lambda$。记条件期望算子 $K$，$m(z)=E[Z'\mid Z=z]$。由唯一性，联合律对称，且 $K$ 在 $L^2(p)$ 上为自伴、正半定收缩。后一个性质可以从有限紧支测试验算。对称性使两侧缩放测度相差常数，调因子使之相同。在紧集展开接触核，每一项为张量矩的平方乘正系数，最后用收缩延拓。

记 $A>0$ 为 $AHA+rA=H$ 的解，$e(z)=-\nabla\log p(z)-H^{-1}z$。由两变量交换后同一条件均值，在给定 $Z=z$ 下对 $Z'$ 的条件对数密度梯度求均值，得
$$
       z=\big(K[m+r(H^{-1}\operatorname{id}+e)]\big)(z).
$$
$A$ 与 $H$ 可交换，$A+rH^{-1}=A^{-1}$ 且 $0<A<I$。置 $v=m-A\operatorname{id}$，于是
$$
   \boxed{\quad
     (A^{-1}+K)v=-rK e,\qquad
                  E\|v\|^2\le r^2 E\|e\|^2 .
   \quad}                                                           \tag{2}
$$
这里 $K$ 逐坐标作用，左侧算子下盖为单位阵。分部积分由条件曲率、密度的高斯尾和分数至多线性增长保证，所需两侧条件曲率见[桥的曲率 (4)](../transport/score.md)。对有限表的仿射高斯混合、其有限维正交边际与有界可逆换元均适用。式 (2) 的右侧只付超过同协方差高斯的 Fisher 迹，不付维数。

## 两边际只在极限相同

$P_n,Q_n$ 是原报告的协方差，令 $L_{\lambda,n}=T_r(P_n,Q_n)$ 为[高斯桥 (1)](../transport/fisher.md)的确定性导数，$m_{\lambda,n}=E[V\mid U]$。对每个固定 $\lambda\ge1$ 证明
$$
   \limsup_{n\to\infty}
      E\|m_{\lambda,n}(U)-L_{\lambda,n} U\|^2\le C r^2 s^8 .          \tag{3}
$$
右侧常数独立于 $\lambda$。此处可先固定 $\lambda$ 再挑有限维截断。

用[单直径稿的极分解](../transport/disk.md#谱方向的确定性换元)
$$
 P_n^{1/2}Q_n^{1/2}=H_n O_n,\quad
       x=P_n^{-1/2}U,\quad y=O_nQ_n^{-1/2}V .
$$
费用接触项为 $\lambda x\cdot H_n y$，两边际协方差均为 $I$。因为同律，$P_n,Q_n$ 依算子范数有共同极限 $P$，故 $H_n\to P,\ O_n\to I$。两份白化密度对同一标准白噪声都在 $L^1$ 趋于同一正密度。取 $\tau>0$ 避开 $P-I$ 的谱，$E_n=\mathbf1_{(\tau,\infty)}(H_n-I)H$，此处 $H=L^2(D)$，以下只用这个 $H$ 作测试空间。令 $\hat\pi$ 为低维真桥乘余部高斯桥。由[单直径 (2)–(3)](../transport/disk.md)及同一条件曲率估计，
$$
 D(\pi\Vert\hat\pi)\le C\lambda\,\delta_n(\tau),\qquad
 E_\pi\|E_\pi[y\mid x]-E_{\hat\pi}[y\mid x]\|^2
                  \le C\,\delta_n(\tau),\qquad
 \lim_{\tau\downarrow0}\limsup_n\delta_n(\tau)=0.                     \tag{4}
$$
第二式对条件熵先用链式法则，再用 $\hat\pi(y\mid x)$ 的负对数 Hessian 下盖 $c\lambda I$。该下盖在任意线性倾斜后给线性函数中心矩母函数上盖，优化熵不等式可同时控制整个均值向量。所有公式先在含信号与投影的有限表做即可。

在 $\hat\pi$ 下与同协方差高斯解的差只在 $E_n$ 上，且实际 $\pi$ 的 $x_{E_n}$ 边际与 $\hat\pi$ 完全相同。在 $E_n$ 上再换元 $z=H_n^{1/2}x_{E_n},z'=H_n^{1/2}y_{E_n}$，两协方差都是 $H_n|_{E_n}$，接触项是普通内积。每侧的分数减去高斯分数的平方均值至多为 $C s^8$。确实在原边际上由[Fisher 稿 (6)](../transport/fisher.md)成立，白化与末次换元只乘有界逆矩阵的转置，投影到 $E_n$ 时分数差缩成条件期望，因投影前已白化。

固定 $\tau$，维数最终固定，按趋于恒等的正交变换认同 $E_n$ 和极限投影。上述 $z,z'$ 的两边际弱收敛到同一律，固定阶矩一致有界。此时可将第二边际改成第一边际的复制，造成的条件均值二次误差趋零。下面给出理由。

* 在固定维数及固定 $\lambda$，正核桥极大化 $\lambda E z\cdot z'-I(z;z')$。任意联合弱极限仍极大化相应极限问题。上界用互信息的下半连续及矩的一致可积性。下界取极限边际的任意耦合，对每边分别用二次均值误差趋零的独立条件核推到当前边际。此核可由球内有限细分、匹配同格质量及尾部二次矩构造。互信息按数据处理不增，配对费用收敛。极限问题由熵严格凸性有唯一最优者，因独立耦合给有限值。故真桥与复制边际桥有同一联合弱极限。
* 两桥的条件均值都在固定维数中一致 Lipschitz 且原点为零，见[条件曲率](../transport/score.md)及翻号。对任意子列再取紧集上一致收敛的子列。条件均值与任一有界连续输入测试配对的极限已由联合弱极限确定，故两个函数极限在共同输入极限律下相同。由紧集一致收敛和统一高矩，在第一边际的二次均值下差趋零。

于是对复制边际的桥用 (2) 即可，上盖为 $C r^2 s^8$，常数不依赖截断的维数。恢复各线性换元时高斯解也按同一方式换回，因为高斯边际和规定接触核的桥唯一。用 (4) 及三角不等式，先令 $n\to\infty$，最后令 $\tau\downarrow0$ 得 (3)。

## 已知一半后，另一半再给的互信息

由高斯解的跨区块收敛，固定 $\lambda$ 时 $(L_{\lambda,n})_{AB}$ 在 Hilbert–Schmidt 范数下趋于
$$
            \left[(I+r^2 P^{-2}/4)^{1/2}-r P^{-1}/2\right]_{AB}.
$$
该块的 Hilbert–Schmidt 范数至多为 $C r s^2$，因 $[\mathbf1_A,P]$ 的 Hilbert–Schmidt 范数为 $O(s^2)$，对逆和平方根用交换子公式。因此按[反向熵稿](reverse.md)的记号
$$
       \Sigma_A=E\operatorname{Cov}(m_{\lambda,n;A}\mid U_A),
       \qquad \limsup_n\operatorname{tr}\Sigma_A\le C r^2 s^4 .
$$
用线性预测 $(L_{\lambda,n})_{AA}U_A$ 与 (3) 就够。反向同理。

沿任一 $\lambda\to\infty$，在每个固定 $\lambda$ 后取足够大的 $n$，使 $\lambda\operatorname{tr}\Sigma_A,\lambda\operatorname{tr}\Sigma_B$ 均趋零，且同时逼近 (1) 内上极限。此选择可行，因为上面的迹上盖在所有充分大的 $n$ 上成立，容许任意给定的小误差。[反向熵稿首节](reverse.md#正向熵只给次线性项)的高斯熵估计给出
$$
   2 I(V_A;U_B\mid U_A)
    \le C\lambda\operatorname{tr}\Sigma_A
              +C E\|J_{n,\lambda}-L_{\lambda,n}\|_{\rm HS}^2+o(1).
$$
第二项趋零。事实上同律时极限映射恒等，导数也是恒等，$L_{\lambda,n}\to I$ 依算子范数成立。差的固定方向强收敛及一致的 Hilbert–Schmidt 尾见[数值极限稿 (11)–(12)](../transport/limit.md)。另一个方向相同，而 $I(V_A;V_B\mid U)\to0$ 按[单直径 (1)](../transport/disk.md)。单层的过界互信息趋于 $I_s$，由链式法则得 (1)。

## 单直径的对数判据

在任意两条已各自收敛的列上
$$
 \boxed{\quad
 \lim_{s\downarrow0}\liminf_{\lambda\to\infty}\liminf_{n\to\infty}
            \frac{D_{\rm f}(s,n,\lambda)}{\log\lambda}
      =
      \begin{cases}
            0,&\text{同律},\\
            +\infty,&\text{异律}.
      \end{cases}
 \quad}                                                             \tag{5}
$$
这两个内下极限任意换作上极限也一样，但不交换取极限次序。[不同律下盖 (2)](information.md)对联合趋大有效。同律时先取格距极限，尚未对任意联合趋大声称 (1)。因此要排除不同切线，可只证 (5) 左边沿某个 $s\downarrow0$ 的子列有限，允许子列和上界都依赖所选格距列。该上界仍未证得。

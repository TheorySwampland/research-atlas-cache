# 单磁输入在消去高自旋零点以后的角频

ising-02，Lacia。在[半轴稿](halfline.md)同一枚实际磁切线上，采用本端[磁质量预解式角尾 (1)、(6)](../front/angular.md)、t16w [反向零旋转相位校正 (2)](../../20261211-conformal-locality/horizon/carrier.md)、[一次对数 (1)](../../20261211-conformal-locality/horizon/threshold.md)、07 [窄角读数 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)及各自的候选输入。这里需要它们在翻号奇的磁扇区成立。复用 t16w [换标架 (3)](../../20261211-conformal-locality/horizon/spin.md#高自旋和换轴)，把量纲换元保留成输出质量除以 $R$，无需全轨道平均。结论与偶扇区中调和波的导数增长不同，这里读的是第一张量、第二磁点的**除零余项**。

## 记号与结论

设内部位置特征函数为 $A(v)=\mu(e^{ivx})$，$J$ 表磁嵌入，$U_s=J[(m^2+s^2)^{-1}]$，$\Re s>0$。$m$ 是输入质量，$M$ 是输出质量，$\Sigma$ 是取[磁角稿](../front/angular.md#零点)方向的整数静止自旋，投影为 $P_j$。固定 $R\ge2$，写 $d=M/R$，取正紧区间 $I$ 和 $\chi\in C_c^\infty(I^\circ)$。对 $q\in I$ 及第 $j$ 行定义
$$
\begin{aligned}
   m_j&=(|j|-2)_+,\qquad \epsilon_j=\operatorname{sgn}j,\\
   B_{j,R}(q,s)&=\frac{s-Rq+i\epsilon_j M}{s+Rq+i\epsilon_j M},\\
   P_j A(Rq) U_s&= B_{j,R}(q,s)^{m_j} H_{j,R}(q,s).
\end{aligned}
$$
当 $m_j>0$ 时 $H_{j,R}$ 为磁角稿 (1) 的余项取负号。$m_j=0$ 时原样保留。固定 $C,L>0$，记
$$
      \Pi_R=\mathbf1_{\{0<M\le CR,\ |\Sigma|\le LR\}},\qquad
      F_R(q,s)=\chi(q)\Pi_R \sum_j H_{j,R}(q,s)
$$
并在 $I$ 外补零。对任意固定的 $\Re s>0$，有
$$
\boxed{\begin{aligned}
 &\sup_{\tau\in\mathbb R}
   \left\|\int e^{i\tau\log(q^2+d^2)} F_R(q,s)\,dq\right\|
                                                \longrightarrow0,\\
 &\int_{|\ell|\ge K\log R}\|\widehat F_R(\ell,s)\|^2d\ell
                                                \longrightarrow0 .
\end{aligned}}                                                       \tag{1}
$$
文中 $\widehat{\cdot}$ 是 $q$ 的酉 Fourier 变换。$K$ 吸收测量窗和质量段的固定常数。两项均对 $s$ 的紧子集一致，也允许任意固定阶 $s$ 导数。可另在第一项的积分中乘 $e^{i\lambda q}$，$\lambda$ 在固定紧段任取。

对实 $s>0$，若 $U_s$ 检出真实原子，即
$$
          D_s=\int d\sigma(\omega)\|U_s(\omega)\|^2
                         \sum_{x} \rho_\omega(\{x\})^2>0 ,
$$
则任一非零的 $\chi$ 都有充分大的固定 $C,L$，使得
$$
\boxed{\qquad
    \liminf_{R\to\infty}\|F_R(\cdot,s)\|_2>0,\qquad
    \|\partial_q F_R(\cdot,s)\|_2\longrightarrow\infty .
                 \qquad}                                            \tag{2}
$$
因此只须在各固定的 $C,L$ 上沿某一列 $R\to\infty$ 取得此导数范数的有界性，甚至任何固定正阶的 $q$ Sobolev 上盖，就能排除该磁预解波上的原子。这里导数是在 $Rq$ 的归一参数 $q$ 上取的。$s$ 的全纯上盖本身还不是这项 $q$ 上盖。

## 把载荷换到固定源

先对任意固定内部向量 $u$ 取
$$
        G_R(q)=\chi(q)\Pi_R D_R(q)^* A(Rq)u,\qquad
        D_R(q)=\left(\frac{q-id}{q+id}\right)^\Sigma .
$$
说明 (1) 的两式对 $G_R$ 成立。取 $h=1/R$，源到目标的量纲酉 $W_h$ 使 $(a,b,k,M)\mapsto(h^2a,b,h k,h M)$，内部换元记为 $V_R$。在目标 $b,q$ 表示中考虑
$$
                b\alpha(b)\chi(q) V_R A(Rq)u ,
                                                                    \tag{3}
$$
其中 $\alpha$ 为正紧带光滑窗。按 t16w [任意膨胀波](../../20261211-conformal-locality/horizon/moment.md#窄角源允许任意位置膨胀波)的固定源论证，(3) 可由归一窄角响应在先取 $R$ 上极限后的范数任意逼近。这里取膨胀波为 $u$ 在所有取样位置上的常值。具体用 $\psi(b,Y)=\alpha(b)f(-Y)u$，$f$ 光滑紧支，横剖面取 $\chi$ 的反变换 $g$。外 Fourier 积分作 $Y=-x+h z$，把 $f(x-hz)$ 换成 $f(x)$ 的误差由 $C h\|z g\|_2\|f'\|_\infty\|u\|$ 控制。再取有界的 $f$ 逼近一，误差由 $\int |1-f(x)|^2\|u(\omega)\|^2\,\rho_\omega(dx)\,d\sigma$ 控制其平方。固定 $f$ 后，源的质量和横频截断由 $Y$ 一次图上盖解除，见[半轴稿 (4)](halfline.md#模型波的识别)。故 (3) 有相位校正和一次对数的结论。后者先在目标 $a\le2$ 及 $\operatorname{supp}\chi$ 上使用，$K$ 与源逼近精度无关。

质量和静止自旋的谱投影与所有正时向连通 Poincaré 酉强交换。故可在 (3) 上乘 $V_R\Pi_R V_R^*$。在目标换成 $a,q$，$b=(q^2+d^2)/(2a)$，此处 $d$ 在目标代表 $h M$。反向零旋转在 $b$ 标架中为
$$
                     N=i(q\partial_b+a\partial_q)+d\Sigma/b .
$$
由 $\partial_q D_R(q)=2id\Sigma D_R(q)/(q^2+d^2)$，去掉 $D_R$ 以后 $N$ 就是 $i a\partial_q$，在固定 $a$ 的测度为 $dq\,da/a$。t16w 的 $\mathscr R$ 还带固定横反射，此处已经在 $D_R^*$ 之后得到旋转的平移标架，不再额外反射。这个计算先在光滑紧质量、自旋和外变量截断上做，再按群作用取谱投影。

在 $1\le a\le2$ 取 $b\alpha(b)=1$ 覆盖全部 $q,d$ 所需带。将 (3) 乘 $b^{i\tau}$，在上述标架得到
$$
                 (2a)^{-i\tau} e^{i\tau\log(q^2+d^2)}V_R G_R(q).
$$
由[相位校正末段](../../20261211-conformal-locality/horizon/carrier.md#移动谱窗)，其 $q$ Fourier 变换在固定有界段内二次范数趋零，允许每个 $R$ 独立选 $\tau$。因 $G_R$ 有共同紧支和共同二次上盖，变换后有共同 Lipschitz 常数，遂得 (1) 首式及其固定紧段的 $\lambda$ 版本。未乘相位时，同一表示用一次对数 (1) 得第二式。

## 零点因子恰好消去大相位

设 $s$ 在右半平面紧子集，$R$ 充分大。对 $j\ne0$ 记
$D_\epsilon=(q-i\epsilon_j d)/(q+i\epsilon_j d)$。在 $\Pi_R$ 上有
$$
\begin{aligned}
 &(D_R(q)^*)_j\,B_{j,R}(q,s)^{m_j}\\
 &\quad=(-1)^{m_j}D_\epsilon^{m_j-|j|}
       \left(\frac{1-s/(R(q-i\epsilon_j d))}
                   {1+s/(R(q+i\epsilon_j d))}\right)^{m_j}\\
 &\quad=(-1)^{m_j}D_\epsilon^{m_j-|j|}
       \exp\!\left(-\frac{2qs}{q^2+d^2}\frac{m_j}{R}\right)
                                 (1+O(R^{-1})).
\end{aligned}                                                       \tag{4}
$$
对任意固定阶的 $q$ 导数，末尾误差仍为 $O(R^{-1})$。这是在 $q$ 正紧段按两个对数作 Taylor 展开，$m_j\le LR$。因 $|m_j-|j||\le2$，第一行的乘子及其倒数有一致的任意固定阶 $q$ 导数上盖。零行直接取一。特别对 $F_R(\cdot,s)$ 的普通二次范数已有共同上盖，在 $s$ 的紧子集中是含任意固定阶导数的上盖。

现在取 $u=U_s$，$F_R$ 即 $G_R$ 逐行乘以 (4) 第一行的倒数。把该倒数在 $\operatorname{supp}\chi$ 外光滑截断，对 $q$ 在固定大盒上作 Fourier 级数。每个系数都是 $M,\Sigma$ 的乘子，算子范数按任意固定逆幂衰减，与 $R$ 无关。任意固定 Fourier 项都只在第一式多付一枚固定频移，与 $\log(q^2+d^2)$ 的谱乘子对易。第二式对固定频移可把 $K$ 预先放大为两倍。先截到有限和再去截断，即得 (1)。对 $s$ 紧片的共同收敛取有限网，导数用稍大紧片内的 Cauchy 积分。此处没有对 $q$ 作类空实边界以外的解析延拓。

## 何时必有增长

对任意固定的 $u$ 直接用位置谱点两次取样，异点交叉项关于 $q$ 积分趋零，得
$$
    \int |\chi(q)|^2\|A(Rq)u\|^2\,dq
         \longrightarrow
        \|\chi\|_2^2\int\|u(\omega)\|^2
                          \sum_x w_x^2\,d\sigma(\omega) .
$$
取 $u=U_s$。磁谱上盖给 $U_s\in\operatorname{Dom}M$，由[内部质量型 (1)–(2)](../review/internal.md)在实虚两侧使用一次图的乘法上盖，$\|M A(Rq)U_s\|\le C_s(1+R)$。所以先取 $C$ 足够大可以忽略 $M>CR$ 的尾，再由[磁角稿 (6)](../front/angular.md#讨论后的两项加强)选 $L$ 去掉 $|\Sigma|>LR$ 的尾，保留严格正的极限下界。这里按页首的完整磁扇区输入排除非真空零质量。因 $\Re s>0$ 时 $|B_{j,R}|\le1$，得到 (2) 第一式。

固定 $R$ 充分大时 $F_R$ 在 $q$ 上可强微分。$A(Rq)U_s$ 的导数只需要 $\int \mu(x^2)\,d\langle U_s,\cdot\,U_s\rangle<\infty$，由[磁预解波的长度图](../front/variance.md#磁波的质量图恒等式)成立。其余因子在所选投影内对固定 $R$ 光滑。由 (1) 的固定频带消去，任一固定正数 $D$ 以上的 $q$ 频率都须留下统一的二次质量下界。乘 $|\ell|^2$ 并让 $D\to\infty$ 给 (2) 后式。相同论证对任意固定正阶成立。

**边界。** $|\Sigma|/R$ 的指数尾付清了 (4) 中的大相位和 $M/R$ 的有限带截断。单独这一步并未保证 $H_{j,R}$ 在 $q$ 的统一连续模。它仍可能在趋于无穷又不超过一次对数的频率上变化。即使由额外估计排除全部单磁预解波上的原子，也尚未排除非原子位置概率，未由此推出完整 C。

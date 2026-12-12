# 双快动量的普通范数只读精确同点

本端 ising-c4-07，Lacia。采用[比值稿 (1)–(3)](slope.md)、[原子标记 (1)–(3)](mark.md)及 [02 长度式 (3)](../../20261211-ising-c4-02-entropy/contact.md) 的候选条件。取伸缩不变概率。记号与 [06 的双快动量稿](../../20261211-c4-06-exterior-response/packet/band.md)相同，下面的普通范数计算不需要该稿的谱带结论。

## 两次取样

取 $g,h\in C_c^\infty(E)$，$E=\mathbb R^\times$，正负频率均可。设 $R\to\infty$，$cR\le|r|,|s|\le CR$，记
$$
     W_{p,r}(g)=r^2G(e^{ipx}g)Z_r,\qquad
        m^{[2]}_{r,s}(dx)=\langle Z_r,\mu^{[2]}(dx) Z_s\rangle .
$$
固定任意 $\gamma>0$，设 $P=\max(|p|,|q|)\ge R^\gamma$。则一致有
$$
 \boxed{\quad
  \langle W_{p,r}(g),W_{q,s}(h)\rangle
      =r^2s^2\int e^{i(q-p)x}\bar g(x)h(x)m^{[2]}_{r,s}(dx)+o(1).
       \quad}                                                       \tag{1}
$$
若再有 $|q-p|\ge R^\gamma$，右端整体为 $o(1)$。若 $r=s$ 且 $q-p\to t\in\mathbb R$，由比值稿的精确同点反演，
$$
 \boxed{\quad
  \langle W_{p,r}(g),W_{q,r}(h)\rangle
       \longrightarrow \theta(\{1\})
            \int e^{itx}\bar g(x)h(x)\frac{dx}{x^6}.
       \quad}                                                       \tag{2}
$$
特别所有 $|p|\ge R^\gamma$ 的普通范数平方极限相同，包含 $p=\pm r$，未作频率平均。$r<0$ 时用实结构共轭，位置正测度不变。

## 同时放缩的分部积分

先说明一个任意固定次数 $n$ 的估计。$f$ 为 $E^n$ 上光滑紧支窗，系数向量 $a\in[-1,1]^n$，$a\cdot x$ 在其支撑上离零至少 $\delta>0$。则对每个固定 $N$，
$$
 \left|\,\int f(x)e^{iP a\cdot x}
     \langle Z_r,\mu(dx_1)\cdots\mu(dx_n)Z_s\rangle\,\right|
                       \le C_{N,\delta,f} R^{-1}\,P^{-N}.                 \tag{3}
$$
事实上将共同位置谱按真长度 $\lambda$ 写成 $\lambda y$，其中各 $y_i$ 在条件下独立，有均值零、方差一，见 [08 径向表示](../../20261211-ising-c4-08-even-spectrum/radial.md)。对 $\lambda$ 作 Euler 分部，使用
$$
 \lambda\partial_\lambda e^{iP a\cdot(\lambda y)}
              =iP(a\cdot(\lambda y))e^{iP a\cdot(\lambda y)} .
$$
每一次只须将 $\lambda\partial_\lambda$ 落在 $d\lambda$、窗、有界倒数及两个长度波上。对长度波的任意固定阶导数有
$$
       \|\lambda(\lambda\partial_\lambda)^j Z_r\|
                       \le C_j |r|^{-1/2}.
$$
确实 $Z_r(\lambda)=|r|Z_{\operatorname{sgn}r}(|r|\lambda)$，Euler 微分可改由参数导数及零阶项给出。参数导数的长度权按 02 长度式逐二幂片求和即得，也见[比值稿 (4) 后](slope.md#固定传递差)。窗支离开位置零点，按第一枚样本的方差，条件概率至多 $C_f\lambda^2$。故每次积分中两波的乘积按 Cauchy 实际只付 $O_f(R^{-1})$。可先乘两端光滑径向截断，所有固定阶 Euler 导数一致有界，去掉时由该带权可积性消去边界。分部仅沿长度，不要求角向概率本身有密度。$\delta$ 固定时，窗允许在固定紧集内带统一光滑半范数变化。

## 排除非对角

先对 $r=s$ 的正测度记
$$
        \beta_{2,r}(dx,dy)=r^4\langle Z_r,\mu(dx)\mu(dy)Z_r\rangle.
$$
由[比值稿 (2)](slope.md)和两读数完整收敛，从中扣除精确对角后仍收敛，极限是 $\beta_2$ 的非对角部分。按[比值稿 (1)](slope.md)，该部分在 $E^2$ 绝对连续。对任意 $r,s$，乘 $r^2s^2$ 的交叉测度在任一 Borel 子集上的变分受两份正测度质量的几何平均控制，因乘子由同一个正测度膨胀。

取任一序列，提取子列使 $(-p,q)/P\to a$，其中 $\|a\|_\infty=1$。在固定紧支窗上先切走 $|a\cdot x|<2\delta$，其余部分由 (3) 付任意逆幂。切走部分中严格异点的变分上极限随 $\delta\downarrow0$ 趋零，由前段收敛及极限不充载任何直线。对角部分在 (1) 已写出，这就给 (1) 的一致性。若 $|q-p|\ge R^\gamma$，对角本身可直接以 $|q-p|$ 为频率，用 (3) 的分部证明，单样本测度改为 $\mu^{[2]}$ 不影响所用长度上盖，故该部分亦为 $o(1)$。若 $q-p$ 有有限极限，正对角的极限按[比值稿 (2)](slope.md)给 (2)。

## 更多样本

取[标记稿](mark.md)中的共同子列，$r=s=R$，$a$ 为固定实向量。沿该列，
$$
 \begin{aligned}
    &\int f(x)e^{iP a\cdot x}\,\beta_{n,R}(dx)\\
    &\quad\longrightarrow
       \sum_{\mathcal D:\;\sum_{i\in D}a_i=0\ \text{对所有 }D\in\mathcal D}
         \int_{\text{等式分组恰为 }\mathcal D} f\,d\beta_n             \tag{4}
 \end{aligned}
$$
只要每个未出现在和式中的等式层上，$\beta_n$ 对 $a\cdot x=0$ 的限制为零。这里 $P\ge R^\gamma$，$\mathcal D$ 为 $\{1,\ldots,n\}$ 的集合分割。证明按精确等式分组，各组都有单独的弱极限，见[标记稿 (3) 后](mark.md#同点与近点)。未列入右侧的部分仍用 (3)，分部保持等式分组，因为同时放缩不改变相等关系。所加条件在 $n=2$ 时自动成立。对一般 $n$ 及给定的被保留分组族，系数在相应线性空间中满足各组和为零时，也可用 Fubini 将所有不被这些线性条件强制的额外共振排除到系数零测集。令该线性空间为 $L$，精确地说，这一论证还需在 $\beta_n$ 几乎每个不保留的样本上有 $x\notin L^\perp$。例如只指定一个分割 $\mathcal D_0$ 的各组和为零，保留其全部合并，此时条件成立。

**限制。** (1)–(2) 不判断 $\theta(\{1\})$ 是否为零，亦未计算两槽都带质量权的能量。有限尺度上的[联合绝对连续](density.md)不自动传给 $\beta_n$，因此未对任意 $n$ 的所有固定系数声称 (4)。

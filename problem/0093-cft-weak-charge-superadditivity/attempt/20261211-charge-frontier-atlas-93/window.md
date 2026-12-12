# 中性密度的频带比较

**结论。** 只用[形状因果矩](causal.md)和[应力矩](stress.md)这一类约束，可在[流检验](probe.md)中同时处理形状方差和复合场正谱权。下界容许任意线谱、连续谱和相位动量第一矩的部分损失，不要求逐个识别两个玻色频率。先给独立的测度定理，再列出将它用于完整亲本尚需的两项匹配。

## 数据

取 $0<t<1/2$。每个 $\ell\ge1$ 写 $j=\ell+1/2,\ \lambda=\ell(\ell+1),\ L=\sqrt\lambda$。每个实球谐有纵向和横向两对数据，相应参数为 $\tau=0$ 和 $\tau=t$。任取一对，用
$$
U(\omega)=\begin{pmatrix}u(\omega)\\b(\omega)\end{pmatrix},\qquad \omega\ge0
$$
表示向量谱，分量可在同一个 Hilbert 纤维中，底测度为 $d\alpha(\omega)$。只用二乘二的实对称 Gram 测度，所以也可用其正平方根选取纤维向量。为简洁起见，以下 $|U|^2=|u|^2+|b|^2$，二次型 $U^\dagger M U$ 表示对纤维取内积。

要求
$$
2\int\omega\begin{pmatrix}
|u|^2&\operatorname{Re}\langle u,b\rangle\\
\operatorname{Re}\langle b,u\rangle&|b|^2
\end{pmatrix}d\alpha=
\begin{pmatrix}1&0\\0&\kappa\end{pmatrix},
\qquad 0\le\kappa\le1,\qquad
2\int\omega^3|u|^2d\alpha\le\lambda+C_* .
\tag{1}
$$
$C_*$ 与角层和模式无关。允许各对数据的 $\kappa$ 不同。暂取向量平方可积，文末处理近零频的问题。

### 与密度的对应

亲本中两对 $(u,Lb)$ 依次对应

* [纵向](stress.md)的径向场与第 3 轴荷密度 $(\rho,p)$。
* [横向](causal.md)的形状场与 $F$ 密度 $(x,p_F)$，后者按 $p_F=\int Y j_0^F/(r_*\sqrt{Bq})$ 归一，$B=a_{\rm cone}^2/4$，$a_{\rm cone}=1/\delta$。

第一矩取有限频率部分。纵向 $\kappa=1$，由[应力矩](stress.md)给出，三次矩用[切片上界](slice.md)。横向第一分量及其三次矩由[因果矩](causal.md)给出。对 $p_F$ 采用与 $p$ 相同的平坦流极点输入，最高空间次数的系数同样为一，零角模为守恒总荷。故全第一矩为 $\lambda$，软第一矩只可能更小。混合第一矩为零，因为[空间次数](stress.md)至多为零，零角模已消失，且第一分量没有高频损失。以上给出能量加权版本的 (1)。后面不需要假定存在全局相位算子。

## 比较正测度

置 $r_\sigma=j+\sigma/2$，$\sigma=\pm1$，定义
$$
\begin{aligned}
z_\sigma&=\frac{u-\sigma\omega b/L}{\sqrt2},&
h_\sigma&=\frac{(\omega+\sigma)u-\sigma L b}{\sqrt2},\\
k_\sigma&=\frac{\ell|h_\sigma-(\ell+1)z_\sigma|^2+
(\ell+1)|h_\sigma-\ell z_\sigma|^2}{4j},&
w_\sigma&=2j+\omega-r_\sigma .
\end{aligned}
\tag{2}
$$
每层的 $N_\ell^*$ 为 $k_\sigma\,d\alpha$ 在映射 $\omega\mapsto w_\sigma$ 下的前推之和，对两符号、纵横两对及全部 $2j$ 个实球谐求和。取
$$
V_\ell=\sum_{m=-\ell}^\ell\int |u_{\ell m,\mathrm{横}}|^2d\alpha .
$$

这个正测度的动机来自[切向振子式 (4)](spectrum.md)。若 $v$ 为相位坐标，二次系统中 $Lb=\dot v+u$，且守恒给 $\partial_t(Lb)=\Delta v$。作用于基态并取能差 $\omega$ 的矩阵元，得到 $v=-i\omega b/L$ 和 $\dot v=Lb-u$。于是 $z_\sigma=(u-i\sigma v)/\sqrt2$，$h_\sigma=-i(\dot u-i\sigma\dot v)/\sqrt2$。代入圆偏振式得 (2)。在一般数据中只定义 (2)，并不要求 $h_\sigma=\omega z_\sigma$。特别地，$v$ 仅代表由守恒律给出的空间流梯度部分。本文不从守恒单独断言原理论复合场的谱包含 (2)。

## 定理

令 $F_a(w)=(1+a^2 w^2)^{-1}$，$a>0$。若对于每个充分小的 $a$ 有 $\sum_{\ell\ge1}\int F_a\,dN_\ell^*<\infty$，则相应的 $\sum_{\ell\ge1}F_a(2j)V_\ell$ 也有限，且
$$
\boxed{\quad
\liminf_{a\downarrow0}\sum_{\ell\ge1}
\left\{\int F_a\,dN_\ell^*
-F_a(2j)\left[1+\frac t2(V_\ell-1)\right]\right\}
\ \ge\sum_{\ell\ge1} R_\ell(t).
\quad}
\tag{3}
$$
$R_\ell(t)$ 是[频率和的有限项](fluctuation.md)。右侧从 $\ell=1$ 开始，零层可由[后裔下界](descent.md)单独处理。选择缓降的可积窗是为了容许带很少权重的极高频率。

### 平方恒等式

引入正矩阵
$$
M_\tau=\begin{pmatrix}\lambda+1-\tau&-L\\-L&\lambda\end{pmatrix},
\qquad
D_\tau=\omega I-\sqrt{M_\tau},\qquad
B_\tau=\sqrt{M_\tau}
-\frac{\lambda}{j}I+\frac{L}{2j}
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
因为 $\det M_\tau=\lambda(\lambda-\tau)>0$，这些式子对所有非零层适用。逐点有
$$
k_++k_- -\frac{\tau}{2}|u|^2
=\frac12|D_\tau U|^2+\omega U^\dagger B_\tau U .
\tag{4}
$$
确实 $\sum|h_\sigma|^2=\omega^2|u|^2+|u-Lb|^2$，$\lambda\sum|z_\sigma|^2=\lambda|u|^2+\omega^2|b|^2$，且 $\sum\operatorname{Re}\langle h_\sigma,z_\sigma\rangle=\omega(|u|^2+|b|^2-\operatorname{Re}\langle u,b\rangle/L)$。展开 (2) 即得。

$\sqrt{M_0}=(M_0+\lambda I)/(2j)$，所以
$$
B_\tau\le B_0=\begin{pmatrix}1/(2j)&0\\0&0\end{pmatrix}.
\tag{5}
$$
这里用正矩阵平方根的算子单调性，也可从 $\sqrt M=\pi^{-1}\int_0^\infty s^{-1/2}M(M+sI)^{-1}ds$ 直接看出。尤其第二个对角元**非正**。故在 (1) 下
$$
\int\omega U^\dagger B_\tau U\,d\alpha
=\tfrac12[(B_\tau)_{11}+\kappa(B_\tau)_{22}]
\ge\tfrac12\operatorname{tr} B_\tau
=\tfrac12\operatorname{tr}\sqrt{M_\tau}-\lambda/j.
\tag{6}
$$
这说明为什么相位动量的部分第一矩损失不妨碍下界。

$\operatorname{tr}\sqrt{M_\tau}=\sqrt{2\lambda+1-\tau+2\sqrt{\lambda(\lambda-\tau)}}=s_\ell(\tau)$，且 $s_\ell(0)=2j$。将 (4)–(6) 在整层 $4j$ 对上求和得
$$
N_\ell^*([0,\infty))-1-\tfrac t2(V_\ell-1)
\ge j s_\ell(t)-2j^2+t/2=R_\ell(t).
\tag{7}
$$
这一步对无限制的 $N_\ell^*$ 总质量允许 $+\infty$，还不能交换滤波和无穷求和。

### 一致可和的尾界

以下常数与 $a,\ell$ 和数据无关，可依赖 $C_*$。只需处理足够大的 $j$。写
$$
d_\sigma=\omega-r_\sigma,\qquad
L_\sigma=\frac{F_a(2j+d_\sigma)}{F_a(2j)}
=\frac{1+4a^2j^2}{1+a^2(2j+d_\sigma)^2}.
$$
我们估计
$$
\mathcal E=\sum_\sigma L_\sigma k_\sigma
-\frac{\tau}{2}|u|^2-\omega U^\dagger B_\tau U .
$$

**中心带 $|\omega-j|\le K$。** 先取足够大的固定 $K$。有 $|L_\sigma-1|\le C_K|d_\sigma|/j$。且
$$
|d_\sigma|\sqrt{k_\sigma}\le C_K |D_0 U|,\qquad
\sqrt{k_\sigma}\le C_K |U|.
\tag{8}
$$
为证第二式，(2) 中每个 $h_\sigma-r_\pm z_\sigma$ 在该带的系数都一致有界。证明第一式时将 $U$ 正交分到 $\sqrt{M_0}$ 的两个本征值 $r_\sigma,r_{-\sigma}$。在前一分量直接用第二式。后一分量在 $\omega=r_{-\sigma}$ 时 $z_\sigma=h_\sigma=0$，因为 $b=\sigma L u/r_{-\sigma}$。在该带两行对 $\omega$ 的导数一致有界，故给出 $C_K|\omega-r_{-\sigma}|$ 的因子。由正交分解即得 (8)。

再由 $\|\sqrt{M_0}-\sqrt{M_\tau}\|\le C/j$，(4)、(8) 和 Young 不等式给
$$
\mathcal E\ge\tfrac12|D_\tau U|^2
-\frac{C_K}{j}\left(|D_\tau U|+j^{-1}|U|\right)|U|
\ge-C'_K j^{-2}|U|^2.
$$
平方根差界可通过 Sylvester 方程求得。令 $A=\sqrt{M_0}, B=\sqrt{M_\tau}$，则 $A-B=\int_0^\infty e^{-sA}(M_0-M_\tau)e^{-sB}ds$，两矩阵的最小本征值都至少 $c j$。由 (1)，中心带 $|U|^2$ 积分为 $O(1/j)$。故每对损失至多 $O(j^{-3})$。

**其余 $\omega\le2j$。** $L_\sigma$ 有绝对正下界，(4) 在 $\tau=0$ 给 $k_++k_-\ge|D_0 U|^2/2$。这里 $|D_0 U|\ge(K-1/2)|U|$，而由 (5) 要减去的正项至多为 $(\tau/2+\omega/(2j))|u|^2$。取足够大的 $K$ 就有 $\mathcal E\ge0$。

**$\omega>2j$。** 此时 $L_\sigma\ge c j^2/\omega^2$，$|D_0 U|\ge c'\omega|U|$。故
$$
\mathcal E\ge c''j^2|U|^2-C(\omega/j)|u|^2 .
$$
只有 $\omega\ge c_0j^3$ 才可能为负。由 (1) 的第三矩，负部积分至多
$$
\frac Cj\int_{\omega\ge c_0j^3}\omega|u|^2d\alpha
\le\frac{C'}{j^7}\int\omega^3 |u|^2d\alpha=O(j^{-5}).
$$
无需 $b$ 的第三矩。

合计 $4j$ 对，乘回 $F_a(2j)\le1$，由 (6) 得 (3) 中单层差的下界
$$
F_a(2j)R_\ell(t)-O(j^{-2}).
\tag{9}
$$
它被一个与 $a$ 无关的可和负尾从下控制，因 $R_\ell=O(j^{-2})$。这先保证定理中的收敛断言，因为 $1+t(V_\ell-1)/2$ 正且至少 $1-t/2$。对每一固定层用单调收敛和 (7)，再对无穷和用 (9) 与 Fatou，即证 (3)。

## 与完整亲本相接

将[正谱测度](spectrum.md)中的 $e^{-a|K|}$ 换成 $F_a(|K|)$，记相应的检验量为 $W_q^F(a)$。矩阵元的乘子为 $F_a^{1/2}$，零频保持一。逐能窗的正平方仍给出
$$
E-\mu q+W_q^F(a)=\int F_a\,dN_q .
$$
在[斜率条件](threshold.md)下考察任何假想 $E\le\mu q$ 的临界基态列。给定本文前述局域极限与极点输入，以下两项若对某个子列成立，便足以排除它。

* **非零层的正谱匹配。** 在[后裔投影](descent.md)已经分出的内部升一及同一内部自旋的径向下界之外，$N_q$ 还在每个紧频带的下极限支配 $\sum_{\ell\ge1}N_\ell^*$，其中密度响应为上述数据。这里允许 $\frac16\delta_3$ 属于非零层，不能重复相加。每个充分小的 $a>0$ 要求 $\limsup_q W_q^F(a)<\infty$。
* **短时间上界。** 记 $V_0=1/(2\mu)$，假设
    $$
    \limsup_{a\downarrow0}
    \left\{\limsup_{q\to\infty} W_q^F(a)
    -\sum_{\ell\ge0}F_a(2j)
     \left[1+\frac t2(V_\ell-1)\right]\right\}< C(t).
    \tag{10}
    $$
    零角模若有额外形状方差，或紫外匹配有有限误差，均须计入 (10) 的损失。

由谱正性、假设的有界性和 $E\le\mu q$，定理所需的正谱和收敛。零层三个已分出的质量合计为
$$
\frac{1+\mu^2}{4\mu}+\frac12
=1+\frac t2(V_0-1)+R_0(t).
$$
以 $a\downarrow0$ 取极限，再结合 (3)，(10) 的左侧至少为 $C(t)$，矛盾。不需假设 $V_\ell$ 是高斯真空方差。

### 近零频和未证部分

若只从能量加权极限 $d\nu=2\omega\,\operatorname{Re}(UU^\dagger)d\alpha$ 出发，则第一项匹配须包括近零频。具体地，可把 (2) 的正二次型在 $d\nu$ 上除以 $2\omega$ 积分，系数先在小频处用 $1/[2\max(\omega,\epsilon)]$，再取 $\epsilon\downarrow0$。因为 $\ell\ge1$ 时 $k_++k_-$ 在 $\omega=0$ 正定，有限的频带上界就会排除 $d\nu$ 在零点的质量并给出近零处的平方可积性。仅在与零频相隔的**输入**频带上验证匹配还需另排除该质量。精确零能差的未加权形状矩若有额外值，(10) 仍应覆盖它。

目前未由亲本证明这两项。要得到第一项，需要控制旋量模在含一个玻色密度涨落的态上的矩阵元，尤其是未除以 $\sqrt q$ 的残差与该模的反对易子。第二项需把涂抹后的完整反对易子与局域形状方差匹配。这里已经可以用有限矩处理非标准色散及一部分中间频率损失，不能把比较测度的存在直接当作已证明的真实谱包含关系。

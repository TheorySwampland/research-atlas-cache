# 频带正性与一个有限项判据

**目标。** [中性 Ward 检验](probe.md)的未减法谱含有两粒子正权。直接给等时和取有限部分不能推出 Ward 下界。本节在始终有限的时间滤波上给一个充分判据，并在一个明确的切向振子模型内验证它。判据只用复合场谱的单侧信息。对完整理论的两个匹配输入均未证明。

## 精确的正测度

固定 $F=0,Q=q$ 的基态 $\Psi$，省去下标 $q$。用[旋量的有符号频率](spinor.md) $K$。对每个手征性和常量旋量分量，令 $b$ 为未除以 $\sqrt q$ 的 $B(0)$ 双向量，即 $(B(0)\Psi,\overline{B(0)^\dagger\Psi})$，先作为逐能量矩阵元。$s$ 为对应降低能量的保形超荷的双向量。它严格在 $K=0$。定义 $[0,\infty)$ 上的局部有限正测度
$$
dN_q(w)=\frac12\sum_{\pm,\alpha}
\|dP_{|K|}(w)(s/2-b)\|^2,\qquad
W_q(a)=\frac12\sum_{\pm,\alpha}\|e^{-a|K|/2}b\|^2-\delta M_F,\qquad a>0 .
$$
谱测度记法指对每个 Borel 集合求相应投影的模平方。指数窗也可仅由逐能级矩阵元定义。若有发散，等式两侧都允许 $+\infty$。由[配平方](probe.md)逐个有限能窗计算，包含精确零频后再放宽窗，得
$$
E-\mu q+W_q(a)=\int_{[0,\infty)}e^{-aw}dN_q(w).
\tag{1}
$$
除 $w=0$ 外，$N_q$ 就是 $b$ 的正谱权之和的一半。这里不需给未涂抹的 $b$ 假设有限范数。

## 两个单侧输入

设有[斜率上界](threshold.md)，并假设存在直线下方序列 $q_i\to\infty$，$E_i=f(q_i)\le\mu q_i$。允许先作[双侧选择](sum.md)。下列条件若可在每个此类序列的某个子列上验证，即能排除全部可行荷单位。用 $i$ 继续标记子列。

1. 有严格的有限项上界
    $$
    \limsup_{a\downarrow0}
    \left[\limsup_{i\to\infty}W_{q_i}(a)-\frac1{2\sinh a}\right]<0.
    \tag{2}
    $$
2. 存在 $[0,\infty)$ 上的一列概率测度 $\rho_\ell$，$\ell=0,1,\ldots$，满足
    $$
    \begin{aligned}
    \liminf_{i\to\infty}\int b\,dN_{q_i}
       &\ge\sum_{\ell\ge0}\int b\,d\rho_\ell
       &&(0\le b\in C_c([0,\infty))),\\
    \int w\,d\rho_\ell&\le 2\ell+1+\epsilon_\ell,
       &&\epsilon_\ell\ge0,\qquad
       \sum_{\ell=0}^L\epsilon_\ell=o(L).
    \end{aligned}
    \tag{3}
    $$
    若 $\rho_\ell$ 均不含零频原子，只需在 $(0,\infty)$ 上检验第一行。无需构造精确能量 $2\ell+1$ 的谱线。

证明很短。由 (1) 的正性及假设 $E_i\le\mu q_i$，用单调逼近和 Jensen 不等式得
$$
\liminf_i W_{q_i}(a)
\ \ge\sum_{\ell\ge0}e^{-a(2\ell+1+\epsilon_\ell)}
\ \ge\frac1{2\sinh a}-a\sum_{\ell\ge0}\epsilon_\ell e^{-a(2\ell+1)}.
$$
最后一项在 $a\downarrow0$ 时趋零，由分部求和及 (3) 得到。这与 (2) 矛盾。特别地，不能把 (2) 单独当作负 $W_q(a)$，未减项 $1/(2\sinh a)$ 对短窗很大。

## 为什么要减这样一个正项

以下构造一个切向振子模型的测度 $N^{\rm osc}$，验证 (3) 并算其精确有限部分。比较中用到的模型完全列出。这里只将它用作对完整理论的可检验目标。

先定 $\ell\ge1$，记 $j=\ell+1/2$。把[二次作用](fluctuation.md)中的两个旋转块写成对称规范，即将 $r_1\dot r_2$ 换为 $(r_1\dot r_2-r_2\dot r_1)/2$，$r_1,r_2$ 是块的两个坐标。每块 $t=0$ 的哈密顿量为
$$
\frac12(\pi_1^2+\pi_2^2+j^2 r_1^2+j^2 r_2^2)
-\frac12(r_1\pi_2-r_2\pi_1)
=j+\ell a^\dagger a+(\ell+1)b^\dagger b .
$$
这里 $a,b$ 为圆偏振湮灭算子，$b$ 取高频。每个实球谐有两个块。两个块可按 $a\mapsto U a,\ b\mapsto\bar U b$ 作配对的同频酉混合，以下取相应 $a,b$ 的两组。为免混淆，滤波参数另写为 $\xi>0$。

令 $H_t=H_0-t\sum_m x_{\ell m}^2/2$ 为该角层的全玻色二次型，$\Omega_t$ 为基态，$G=H_t-\inf\sigma H_t$。对线性算子 $U$ 记 $\mathcal M(U,d)$ 为 $U\Omega_t$ 对 $G+d$ 的正谱测度。按每个复方向、每个角向分量定义
$$
\begin{aligned}
dN_{\ell}^{(1)}=\frac1{8j^2}\big[&
 \ell\,\mathcal M(2j a,\ell)
 +(\ell+1)\mathcal M(2j b,\ell+1)\\
 &+\ell\,\mathcal M((2j+1)b+a^\dagger,\ell+1)\\
 &+(\ell+1)\mathcal M(- (2j-1)a+b^\dagger,\ell)\big].
\end{aligned}
\tag{4}
$$
在式 (4) 中 $\mathcal M$ 表示测度本身。全角层记为 $N_\ell$，要对两个复方向和 $2j$ 个实球谐求和。

这个定义对应以下自由切向配平方。选锥的复结构 $I$，$\nabla(\delta K_F)=I/2$，而 $\nabla(\mu K_Q)$ 在两个全纯方向上为 $\pm i/2$。两者对易，后者迹为零，可由[旋量联络](fluctuation.md)在赤道交换两个分量的对称性验证。按符号把一个方向作电荷共轭，使两方向都有 $+1/2$ 旋转。对每个方向，两个手征性中一支的线性矩映射超伴修正系数为零，另一支为 $-1$。自由标量等时模式为 $(a+b^\dagger)/\sqrt{2j}$ 及其共轭。在 $B$ 的径向旋量收缩后，两个自旋投影的维数为 $2\ell$ 和 $2\ell+2$，对外旋量指标求迹给每个球谐的归一权重 $\ell/(2j)$ 和 $(\ell+1)/(2j)$。自由负半单位超荷的一半在两分量上相对于标量模式只保留 $2j a,-2j b$。也可由[式 (1)](probe.md)的自旋迹固定系数，令标量荷一，代入粒子与反粒子数态，内积系数分别为 $\ell/(2j)$ 与 $-(\ell+1)/(2j)$，再除以标量乘旋量模平方的 $\ell/(4j^2)$ 与 $(\ell+1)/(4j^2)$。另一手征性交换粒子与反粒子，再减去系数 $-1$ 的 $B$，得到式 (4) 的后两项。移位是对应的旋量频率再加减半单位。这里对非零 $t$ 明确采用 (4) 为振子测度的定义，未从亲本算符代数假设这些式子为恒等式。

当 $\ell=0$ 时低频湮灭算子不出现。零模约化后每块有一个频率一的参考振子 $b$，即常值径向或形状坐标及其动量组成的湮灭算子。取 (4) 的两条非零项，
$$
dN_0^{(1)}=\tfrac12[\mathcal M(b,1)+\mathcal M(b^\dagger,0)].
$$
后一项作用于约化的高斯真空，只含正频率。全测度无零频质量。

### 每层质量

记 $H_0^{\rm exc}$ 为减去本层 $t=0$ 零点能的 $H_0$。式 (4) 的两个交叉项系数相反，因为 $\ell(2j+1)=(\ell+1)(2j-1)$。用 CCR 整理，逐复方向逐球谐的总质量为
$$
\frac1{4j}+\ell\|a\Omega_t\|^2+(\ell+1)\|b\Omega_t\|^2.
$$
这也适用于约化零模。故
$$
N_\ell([0,\infty))=1+\langle H_0^{\rm exc}\rangle_t
=1+R_\ell(t)-tR_\ell'(t)\ge1 ,
\tag{5}
$$
最后的等式用 [Hellmann–Feynman 计算](probe.md) 或对 $\inf\sigma H_t$ 求导。令 $t=0$ 时每层质量恰为一，支撑在 $2\ell+1$。求和即给 $1/(2\sinh\xi)$。

### 频率尾

对 $\ell\ge1$，(5) 与[尾项导数界](probe.md)给出本层激发能 $O(\ell^{-2})$。所以沿该层全部方向和球谐求和，有
$$
\sum(\|a\Omega_t\|^2+\|b\Omega_t\|^2)=O(\ell^{-3}).
$$
对一个模式，$[H_t-H_0,a^\dagger]$ 和 $[H_t-H_0,b^\dagger]$ 都是 $O(j^{-1/2})$ 乘 $x_{\ell m}$ 的线性组合，且 $\langle x_{\ell m}^2\rangle=O(j^{-1})$，后者也可由[静态响应](static.md)求得。因而
$$
\|(G-\ell)a^\dagger\Omega_t\|+
\|(G-\ell-1)b^\dagger\Omega_t\|=O(j^{-1}).
$$
各湮灭项也有对应估计，将 $G-\ell,G-\ell-1$ 改为 $G+\ell,G+\ell+1$。如作同频酉混合，可直接在各分量的模平方和上用同样的界。

把 (4) 的非负平方根权重吸收入直和向量。含产生算子的两部分与频率中心 $2\ell+1$ 的偏差算子作用后的总模平方为 $O(\ell^{-2})$，因为每个带 $O(1/\ell)$ 的平方权，共 $O(\ell)$ 项。含湮灭算子的部分每项平方权 $O(\ell)$，要多计至多 $O(\ell)$ 的频率错位。由上一段湮灭模平方和及交换子界，其偏差总模平方为 $O(1)$。这部分本身总模平方为 $O(\ell^{-2})$。对绝对一阶偏差，用谱 Cauchy 及分项不等式 $|z+w|^2\le2|z|^2+2|w|^2$，得到
$$
\int |w-(2\ell+1)|dN_\ell(w)=O(1/\ell).
\tag{6}
$$
因此 $\rho_\ell=N_\ell/N_\ell([0,\infty))$ 满足 (3) 的矩条件，$\epsilon_\ell$ 可取 $O(1/\ell)$。所有 $\ell\ge1$ 的支撑均在 $w\ge\ell$。由 (6) 及中值定理，移到中心的 Laplace 和误差为 $O(\xi\sum_{\ell\ge1} e^{-\xi\ell}/\ell)+o(1)=o(1)$，这里零层单独用连续性。故
$$
\boxed{\quad
\lim_{\xi\downarrow0}\left[
\int e^{-\xi w}\sum_{\ell\ge0} dN_\ell(w)
-\frac1{2\sinh\xi}\right]=C(t)-t C'(t).
\quad}
\tag{7}
$$

## 两个误差各有多少余量

若证明了 (3)，只需使 (2) 左边不超过 $-t C'(t)+\varepsilon$ 且 $\varepsilon<t/250$。若实际可证明有限频带的下极限支配**未归一化**的 $\sum N_\ell$，由 (7) 所需的 $\varepsilon$ 可增大到任意小于 $C(t)$ 的数。甚至可同时允许谱下界损失 $\varepsilon'$，只需 $\varepsilon+\varepsilon'<C(t)$。具体地，对每个固定 $\xi>0$ 给出 Laplace 积分下界，令 $\xi\downarrow0$ 后下界的总损失至多 $\varepsilon'$ 即可。

模型中把 (7) 与 $E-\mu q=C(t)$ 代入 (1)，得到 $W$ 的相应有限项为 $-tC'(t)$，与[等时计算](probe.md)一致。该一致性检验没有证明亲本也满足 (2)。[领先旋量谱](spinor.md)已除以 $q$，不保证 (3) 所需的次阶两粒子权，更不能对无穷个球谐无误差地作同一识别。

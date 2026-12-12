# 多频函数的质量能量与无原子部分

Lacia，ising-06。采用[联合质量读数 (1)–(5)](joint.md)、[一次密度 (3)](density.md)、[实能量 (2)](gradient.md#记号)和[单切线样本](fiber.md#一枚切线的放大样本)的候选输入。在每条共同子列上，把有限质量和无穷质量两部分同时算出。共轭放在样本函数上，$Z_n$ 不变。对于实样本函数只需一份向量。

## 频率与圆周相位

沿用 $r_n\to+\infty$，$Z_n=Z_{r_n}$，$\eta_n=r_n^2\rho|_E$，$d\omega=d\Pi(\eta)\eta(dx)+\delta_0(d\eta)d(dx)$，其中 $d=T_X-\int\eta\,d\Pi$。记 $z_x=\eta(\{x\})$，$I_\eta$ 是正质量原子集。取 $P_n\to+\infty$，有限个 $q_{i,n}/P_n\to a_i\in\mathbb R$，$h_i\in C_c^\infty(E;\mathbb C)$。进一步取子列，使所有整数线性组合的频率各自有有限极限或绝对值趋无穷。可写为
$$
         q_{i,n}=k_i\cdot\lambda_n+b_i+o(1),\qquad
            \lambda_n/P_n\to v,\qquad
            |k\cdot\lambda_n|\to\infty\quad(0\ne k\in\mathbb Z^m),
$$
$k_i\in\mathbb Z^m$，$b_i\in\mathbb R$，$a_i=k_i\cdot v$。事实上把 $\mathbb Z^l$ 除以产生有界频率的整数向量子群，商无挠且有限生成，取基的提升定义 $\lambda_n$ 即可。允许 $m=0$，也允许 $k_i\ne0$ 而 $a_i=0$。

令 $H_i(x)=e^{ib_i x}h_i(x)$。对每份 $\eta$，每个 $x\in I_\eta$ 取相互独立的 Haar 均匀相位 $\theta_x\in\mathbb T^m$，周期 $2\pi$。取
$$
 \begin{aligned}
       C_{i,n}&=\int e^{iq_{i,n}x}h_i(x)\eta_n(dx),\\
       C_i&=\begin{cases}
             \eta(H_i), & k_i=0,\\
             \displaystyle\sum_{x\in I_\eta} z_x H_i(x)e^{ik_i\cdot\theta_x},
                       & k_i\ne0 .
            \end{cases}
 \end{aligned}
$$
所有和在每份样本上绝对收敛。以 $\mathbb E$ 表相位平均，正质量原子可按质量分段和位置先后可测枚举，所有读数只依赖固定紧集内的原子。$F:\mathbb C^l\to\mathbb C$ 是实变量意义下光滑的函数，$F(0)=0$，各阶导数至多多项式增长。令
$$
  f_n=F(C_n),\qquad f=F(C),\qquad
  G_x(\theta)=dF_C\big[(i a_i H_i(x)e^{ik_i\cdot\theta})_{i=1}^l\big].
$$
$dF_C$ 是实线性微分，不要求 $F$ 全纯。在 $z_x>0$ 时使用已有的 $\theta_x$ 代入 $G_x$。在 $z_x=0$ 时使用与各 $\theta_y$ 独立的新相位 $\theta$，相应平均记为 $\mathbb E_{\theta_\bullet,\theta}$。在零样本处 $C=0$。

## 谱测度公式

按上述乘积圆周上的 Fourier 级数，写 $f=\sum_\ell f_\ell e^{i\sum_x\ell_x\cdot\theta_x}$，指标是 $I_\eta$ 上有限支撑的 $\mathbb Z^m$ 值函数。令
$$
       s_\ell^2=\sum_{x\in I_\eta}\frac{(\ell_x\cdot v)^2}{z_x},
      \qquad S_n=\frac{M}{r_n P_n},\qquad
      \mathcal E_\infty(F)=
        \int_{z_x=0} \mathbb E_{\theta_\bullet,\theta}
                               |G_x(\theta)|^2\,d\omega(\eta,x).
$$
对任意 $\varphi\in C([0,\infty])$ 有
$$
 \boxed{\begin{aligned}
  &\lim_n\frac12\sum_{u\in(f_n,\overline{f_n})}
          \langle u Z_n,(1+S_n^2)\varphi(S_n)u Z_n\rangle\\
  &\quad =\int \sum_\ell (1+s_\ell^2)\varphi(s_\ell)|f_\ell|^2\,d\Pi
                              +\varphi(\infty)\mathcal E_\infty(F).
 \end{aligned}}                                                     \tag{1}
$$
左端用型配对，两份即使相等也保留重数。有限质量部分分别对 $f_n,\overline{f_n}$ 两份成立，即 $\varphi(\infty)=0$ 时可只取一份并去掉 $1/2$。有限质量的二次矩另有表达
$$
      \boxed{\quad
          \int\sum_\ell s_\ell^2 |f_\ell|^2d\Pi
                     =\int_{z_x>0}\mathbb E|G_x(\theta_x)|^2 d\omega .
                 \quad}                                             \tag{2}
$$
因此总质量二次矩正好按 $z_x>0$ 与 $z_x=0$ 分开。在后者，$d$ 只与 $dF_0$ 有关。若 $dF_0=0$，仍可能在非零样本的无原子部分看到无穷质量读数。

## 普通范数部分

先证明任意 $\psi\in C([0,\infty])$ 的普通读数
$$
       \lim_n\langle f_n Z_n,\psi(S_n) f_n Z_n\rangle
                     =\int\sum_\ell \psi(s_\ell)|f_\ell|^2d\Pi .   \tag{3}
$$
先对 $C_i,\bar C_i$ 的多项式展开，去掉常数项。任意一对单项式的乘积至少有两个槽。左槽共轭后的每个相位都有其整数向量，按[联合公式 (2)](joint.md#两组向量的质量配对)，只保留在每个相等位置组上整数向量和为零的项。原因是非零整数向量与 $\lambda_n$ 的内积绝对值趋无穷。常量偏移和 $o(1)$ 项分别由 $H_i$ 与共同紧支上的一致收敛处理。每个快槽必须在同一点还有另一个快槽，故只在正质量原子上读取。其余慢槽可在整份 $\eta$ 上取样。这恰好是按每个 $\theta_x$ 分别作相位平均。右侧单项式在各位置贡献的整数向量之和为 $\ell_x$，质量读数正是 $s_\ell$，所以配对先按 $\ell$ 作正交分解再乘 $\psi(s_\ell)$。有限个槽展开中的原子级数可逐样本绝对求和，并受局部矩控制。由此得 (3)，对 $\overline{f_n}$ 则用 $\ell\mapsto-\ell$。

为处理光滑函数，取 $H=\eta(h)$，$h\ge0$ 是在全部 $h_i$ 支撑上为一的离零光滑紧窗。先乘 $\chi(H/L)$，其中 $0\le\chi\le1$ 光滑紧支，近零为一。对这种固定慢截断，[联合质量 (2)](joint.md#展开相等位置分组)同一证明仍成立。截断是选定原子振幅的光滑柱因子，两侧均无快槽时图上盖也保持。大窗可取为 $h$ 的支撑的稍大邻域。小读数处原单项式仍至少一次小，故一样可用大窗平方加权的收敛。

在截断范围内对 $F$ 作一致的一阶多项式逼近，令逼近函数在零处严格取零。用实坐标的多项式即可。若微分误差至多 $\delta$，则值误差至多 $C\delta H$，其二次范数由二次读数矩控制。在相位平均一侧用同一上盖和 Parseval。移去截断的代价由任意高阶局部矩一致控制，因 $|F(C)|\le C_F H(1+H)^D$ 对某个固定整数 $D$ 成立，有限 $n$ 亦然。由此得一般的 (3)。

## 按梯度计算全部二次矩

记
$$
        G_{n,x}=dF_{C_n}
                       \big[(i a_i e^{iq_{i,n}x}h_i(x))_i\big].
$$
由[实能量 (2)](gradient.md#记号)，
$$
 \begin{aligned}
       \frac12\sum_{u\in(f_n,\overline{f_n})}\|S_n u Z_n\|^2
           &= \int d\Pi_n\int |G_{n,x}|^2\eta_n(dx)+o(1).
 \end{aligned}                                                       \tag{4}
$$
确实左端等于实部与虚部对 $Z_n$ 分别取能量的和。$P_n^{-1}\partial f_n$ 中 $q_{i,n}/P_n$ 换成 $a_i$、并去掉 $h_i'/P_n$ 的误差，在 $L^2(d\Pi_n\,\eta_n)$ 趋零。因为所有微分只付大窗质量的多项式，位置积分还付一份局部质量。质心扣除项由同样的矩上盖乘 $r_n^{-2}$ 消失，$A_n$ 中的一则多乘 $P_n^{-2}$。

(4) 中的积分有极限
$$
         \int_{z_x>0}\mathbb E|G_x(\theta_x)|^2 d\omega
                  +\int_{z_x=0}\mathbb E_{\theta_\bullet,\theta}
                                             |G_x(\theta)|^2d\omega .
                                                                    \tag{5}
$$
先用多项式微分展开。这里有一个显式位置槽 $x$，可能同时带两枚整数相位。若另有读数，则总槽数至少二，按[联合相位 (1)](joint.md#相位极限)取极限。$x$ 在正原子上时与同位置快槽共用该原子的相位。在无原子部分，几乎处处没有其它槽与 $x$ 同点，只能保留在 $x$ 槽内部相位抵消的项，恰是另取一枚独立相位平均。若只有显式槽，用[一次密度 (3)](density.md#结论)消去发散频率，用 $T_X$ 读取有限频率。此时乘数只涉及 $dF_0$，故除 $\eta(dx)d\Pi$ 外还有 $\delta_0(d\eta)d(dx)$ 的贡献。

光滑微分仍可先截 $H$ 再作一致多项式逼近。为核对固定慢截断的合法性，可把多项式微分的常数项单独取出。乘大窗截断后，原常数项的一次挖去量在 $H$ 近零处为零。在发散频率时，[原子相位 (1)](carrier.md#结论)给含该慢权的一次读数可改为大原子和，因为权在 $H$ 远离零处的二次积分有界。再按[联合相位 (5)](joint.md#多枚选定原子)消去。有限频率时直接用大窗加权弱收敛。其余项本来有两个以上槽，慢截断按 (3) 的同一步骤保留即可。最后以局部高阶矩去掉截断，得到 (5)。

## 有限质量与无穷质量

固定一份样本及其原子 $x$，对 $\theta_x$ 沿 $v$ 求方向导数。由定义，
$$
                  v\cdot\nabla_{\theta_x} f=z_x G_x(\theta_x).
$$
对该导数作 Parseval，除以 $z_x$ 后对所有原子求和即得 (2)。这里可先对有限组相位使用 Fourier 正交，再取乘积空间的有限坐标条件期望极限。所有平方项非负，(5) 给有限上盖。

对 $\varphi$ 支在有限段时，在 (3) 取 $\psi(s)=(1+s^2)\varphi(s)$ 即得 (1) 的逐份结论。两份的总权重平均由 (3)–(5) 及 (2) 计算，超出有限段总权重的部分正是 $\mathcal E_\infty(F)$。由 (4) 还知每一份的总权重各自一致有界。故 $\varphi-\varphi(\infty)$ 可用紧支连续窗一致逼近，得 (1)。实 $F$ 时两份本来相同。

## 两个不交位置窗

取 $q_{1,n}=q_{2,n}=P_n$，$h_1=g,h_2=h$ 支撑不交，$F(c)=c_1 c_2$。记 $\eta^d$ 为样本的无原子部分。则
$$
 \begin{aligned}
       \mathcal E_\infty(F)
         =\int d\Pi(\eta)\bigg\{&
             \eta^d(|g|^2)\sum_{x\in I_\eta} z_x^2 |h(x)|^2\\
             &+\eta^d(|h|^2)\sum_{x\in I_\eta} z_x^2 |g(x)|^2
                                      \bigg\}.
 \end{aligned}                                                       \tag{6}
$$
这里 $dF_0=0$。无原子位置上的导数两项因支撑分离没有交叉，剩下的各一枚原子和按独立相位取二次矩。另一方面，有限段上的非零读数只来自两枚不同原子 $x,y$，质量比为 $\sqrt{1/z_x+1/z_y}$。

因此在这条共同子列上，全部此类不交双窗的无穷质量读数恰好检测同时带原子和无原子部分的样本。具体地，全部 (6) 为零当且仅当 $\Pi$ 几乎每份样本至多含其中一种。反向只须取可数对闭包不交的有理小区间及内部严格正的光滑窗。每份混合样本中，选一枚正质量原子，因无原子部分在该点质量为零，可找到一对这样的窗分别见到这枚原子和正的无原子质量。相应非负被积式严格为正。式 (6) 单独不会看到纯无原子样本，也不会看到一次余量 $d$。尚未证明这些读数为零。


# 只用连续极限的谱

记 $\mathcal D=\{e_i,(e_i\pm e_j)/\sqrt2:i<j\}$，其中坐标向量取遍三轴。本页用到的反射正性都在连续场中，不在原格。给出与 t13h [谱引理][spec]相接的版本，同时允许沿子列改变温度。

## 从平面迹取得截面

设非零、平移不变、立方对称的正定核 $k$ 是局部可积函数，满足
$$
 |k(x)|\le C
 \begin{cases}|x|^{-p},&0<|x|\le1,\\ |x|^{-a},& |x|\ge1,\end{cases}
 \qquad 0<p<2,\quad a>0 .                                          \tag{1}
$$
假设对 $\mathcal D$ 中每个法向的线性测试有反射正性。则其谱为 $s(\xi)\,d^3\xi$，$s$ 在穿孔空间有严格正的连续代表。对 $e\in\mathcal D$，$u\perp e$，$s(u+t e)$ 是 $t^2$ 的 Stieltjes 函数（$t\ne0$）。特别地
$$
 \left|\partial_e\log s(\xi)\right|\le2/|\xi\cdot e|,
 \qquad
 s(r e_1)\asymp s(\xi)\ (|\xi|=r),\qquad
 r^2s(r e_1)\ \text{非减}.                                          \tag{2}
$$

取 $e$ 为时间，[投影稿](projection.md)的迹构造仅用 (1) 即给横频边缘 $\nu$ 及条件法频概率 $\rho_u$。其特征函数 $c_u(t)$ 实偶。用时间 $t_i>0$ 上的迹测试反射正性，稠密化横向测试，得对 $\nu$ 几乎处处的 $u$，$[c_u(t_i+t_j)]_{ij}$ 半正定。可先用有理正时间及系数，再以连续性补到 $t_i\ge0$。因此
$$
            c_u(t)=\int_{[0,\infty)} e^{-\lambda |t|}\,d\pi_u(\lambda).
$$
这是有界连续 Hankel 引理，参见[旋转复核 §2][rot]。直接证明是以 $c_u(t_i+t_j)$ 建 Hilbert 空间，右移 $h$ 在有限组合上对称，由半步的平方为正。迭代 Cauchy 与有界性给压缩，连续性给强连续，应用谱定理。零速原子因 (1) 的远移衰减和 Cesàro 平均而消失。故条件法频律为 $\lambda/[\pi(v^2+\lambda^2)]$ 的概率混合，等价于一维 Lebesgue 测度。三个坐标方向使谱与 Lebesgue 等价，证明同[投影稿 (8)](projection.md)。横向边缘亦有密度，乘回此密度得到几乎每条平行截线上的 Stieltjes 表示。

沿这些线，$s$ 随 $|t|$ 非增，$t^2s$ 非减，且 $|\partial_e s|\le 2s/|t|$。取任意 $\xi_0\ne0$，选绝对值最大的坐标 $i$，用 $e_i$ 和两个 $(e_i\pm e_j)/\sqrt2$ 各选使内积绝对值较大的符号得到一组基。在 $B(\xi_0,c|\xi_0|)$ 内这三内积都有统一的正倍 $|\xi_0|$ 下界。沿三种线在一枚小平行六面体逐坐标比较，Fubini 得本质上确界与本质下确界比有界。分布导数界再给局部 Lipschitz 代表及 $|\nabla\log s|\le C/|\xi|$。沿球面比较得 (2)。任意截线用好截线逼近，按在自变量 $1$ 的值紧化 Stieltjes 测度，端点允许常数及 $1/t^2$ 项，得到所述全部截面。

## 库仑端点

若 $0<p\le1$，必须 $p=1$。而当 $p=1$ 时
$$
 \lim_{L\to\infty} L^2s(L\xi)=\frac{A}{|\xi|^2}
                 \quad\text{在穿孔空间局部一致},\qquad 0<A<\infty.  \tag{3}
$$
事实上以一枚傅里叶变换在单位球内有正下界的光滑紧支测试 $f$，取 $f_L(x)=L^3 f(Lx)$。由 (1) 得 $Q(f_L)\le C L^p$ 于 $L\ge1$，而由 (2) 得 $Q(f_L)\ge c L^3s(Le_1)\gtrsim L$。故 $p<1$ 不可能。$p=1$ 时 $r^2 s(r e_1)$ 趋于有限正值 $A$，面对角轴同样有极限 $B$。且全局 $s(\xi)\le C|\xi|^{-2}$，原点附近用 (2) 的单调性。由局部紧性，每个放大极限 $S$ 满足 $S(\xi)\asymp|\xi|^{-2}$，保留全部截面表示，沿轴和面对角的斜率极限对应 $A,B$。

余下用[两种斜率][spec]，这里写出短证。沿法向 $e$ 的任一有非零横移的截面，$S(u+te)$ 的 Stieltjes 测度总量为 $A_e$，其中 $A_e$ 是 $A$ 或 $B$，这是因为 $|\nabla\log S|\le C/|\xi|$ 使固定横移在 $|t|\to\infty$ 可忽略。常数项为零。Cauchy 给 $1/S(u+te)-t^2/A_e$ 随 $t^2$ 非减。于平面从 $(0,z,0)$ 增加第一坐标到 $(z,z,0)$ 得 $B\le A$，交换为一对正交对角轴得 $A\le B$。故 $1/S-|\xi|^2/A$ 沿每个所用方向随其投影绝对值非减，轴上为零。逐坐标得它非负，保持两坐标之和固定、增加差至一坐标为零，至多两次即可到轴，故它也非正。得到 (3)。正逆变换下的库仑系数只取决于 Fourier 规范。

## 四点不相容

当极限场协方差为 $C/|x|$，并具上述各向的多项式反射正性、平移不变性、Wick 支配及负四累积量对每个配对的两倍乘积上盖时，四阶累积量恒为零。这里采用 t13h [库仑四点引理][coul]。为使该引理独立于原格转移算子，说明其时间解析步骤的连续版本。

取时间 $e_i$。单个平行层的光滑横窗是均方迹；Wick 支配使法向磨光的高阶矩一致有界，故所有有限阶乘积也收敛。对时间非负的迹多项式以反射形式作 Hilbert 商，正向平移是自伴正压缩，理由与上面的有界 Hankel 引理相同，矩连续性给强连续。四个分别有光滑横窗的插入按时间排序，固定另外两个时间差，把任一时间差 $d>0$ 写成两组迹多项式间的平移半群 $e^{-dH}$，$H\ge0$。两组的反射范数用普通二矩及 Wick 一致上盖，与其余时间差无关。因此每个变量分别在右半平面有一致有界全纯延拓。局部实长方体上张量 Chebyshev 系数按最大多重指标指数衰减，给联合实解析性。这也适用于横窗的 Laplace 导数。其余按[该引理的跨面调和性、次序室和可去性][coul]。简言之，反射范数使单点被分开时其 Laplace 导数为零，面对角方向可分开内序时间的端点，解析性把等式传到整个时间次序室。遗漏的有限条直线用对数截断移除；负四累积量的每一配对上盖使其固定其余三点后局部有界且无穷处趋零，故由 Liouville 消失。

[spec]: ../20261211-tangent-uniqueness/rigidity/spectrum.md
[coul]: ../20261211-tangent-uniqueness/rigidity/coulomb.md
[rot]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md

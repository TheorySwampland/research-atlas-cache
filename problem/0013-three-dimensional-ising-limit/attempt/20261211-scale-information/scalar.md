# 一个普通立方内的随机磁化率

**结论。** 固定有界开立方 $D$、任意 $t>0$ 和 $b\ge0$。对两份场使用同一个白噪声 $z=\sqrt t\,W$。取 $f=\mathbf1_D$，更一般可取 $D$ 上几乎处处严格正的任意有界函数。设 $i$ 为 [极限稿](limit.md) 的任一先验，记
$$
 u_i(z)=-b\,m_i(t,z+u_i(z)),\qquad
 U_i(z)=C_i(t,z+u_i(z)),\qquad
 r_i(z)=\langle f,U_i(z)(I+b U_i(z))^{-1} f\rangle .                 \tag{1}
$$
$b=0$ 时就是实高斯外场中的立方总磁化的热方差。$b>0$ 时 $z+u_i$ 是以 $z$ 为目标末次条件均值的输入，使用 [协方差公式 (1)](identity.md) 的同一个反解。$r_i$ 是这一坐标下的磁化率。

若两份场在 $D$ 内的律不同，则 $r_P(z)-r_Q(z)$ 的分布对 Lebesgue 测度绝对连续。特别是**在任意正概率事件上相等就迫使 $D$ 内同律**。这里比较同一份白噪声上的两个函数，单独比较数值的边际分布还不能用本结论。

除 [极限稿前提](limit.md) 外，使用零场任意有界磁窗的次二次压强
$$
             \log E_i e^{s S_i(f)}=o(s^2)\quad(s\to+\infty).          \tag{2}
$$
在 t13s 的 [全尺度泡](../20261211-tangent-uniqueness/higher/bootstrap.md) 和 [正场 (1)](../20261211-tangent-uniqueness/field/positive-field.md) 下，(2) 由 [局部判据 (2)](../20261211-tangent-uniqueness/entropy/selector.md) 的 $O_f(s^{4/3})$ 上盖对所有切线成立。只需先在格胞常数窗上用包围立方的常数正源作上盖。所引上游均作候选输入。

## 解析性与无原子

在纯噪声的一个满测集上，按 [极限稿 (1)](limit.md) 将 $L_i(t,z+v)$ 视为 $v\in H=L^2(D)$ 上的实解析函数。令
$$
 F_i(v)=\inf_{u\in H}\{L_i(t,z+v+u)+\|u\|^2/(2b)\}
$$
并对 $b=0$ 直接取 $F_i(v)=L_i(t,z+v)$。唯一极小点为 $u_i(z+v)$。由隐函数定理及 $I+b U_i\succeq I$，$F_i$ 实解析且
$$
 \nabla F_i(v)=m_i(t,z+v+u_i(z+v)),\qquad
 R_i(v):=\nabla^2 F_i(v)=U_i(z+v)(I+b U_i(z+v))^{-1}.               \tag{3}
$$
特别 $0\preceq R_i(v)\preceq U_i(z+v)$，且 $\|R_i(v)\|_{\rm op}\le\|K_i\|_{\rm HS}$。公式对几乎处处基点 $z$ 上的全部 $v$ 同时成立。

这里用一个白噪声上的基本事实。若实可测函数 $A(z)$ 在几乎每个基点沿 $H$ 平移有连续且逐条直线实解析的版本，则 $A$ 为常数或其分布绝对连续。平移版本要求对每个固定平移与原函数几乎处处一致。为证，设 $N$ 是 Lebesgue 零测 Borel 集。沿一枚正交基的任一坐标，固定其余坐标后，几乎每条线上有实解析代表。该点可对随机基点和独立的实平移用 Fubini，再用一维高斯密度处处正。沿线若非常数，其导数的零点离散，其余点均有局部光滑逆，故 $N$ 的逆像零测。若为常数，逆像不是全线就是空集。于是 $\{A\in N\}$ 的指示沿每个坐标几乎处处不变。对任意前 $k$ 个坐标逐个积分，该指示为尾部可测，独立性给概率零或一。若概率一，则几乎所有这样的线都必须是常数线，对 $\arctan A$ 作同样的尾部论证即得 $A$ 常数。

因此只需证明 $r_P-r_Q$ 几乎处处为常数 $c$ 时两律相同。对可数稠密平移集用 Cameron–Martin 等价性，再用连续性，几乎每个基点同时有
$$
          D_f^2(F_P-F_Q)(v)=c,\qquad v\in H .                        \tag{4}
$$

## 强实场消去其它方向

对固定任一满足 (2) 的先验，几乎处处有
$$
                  F_i(sf)=o(s^2),\qquad s\to+\infty .               \tag{5}
$$
确实，对正整数 $n$，$E_z\exp L_i(t,z+nf)=E_i\exp n S_i(f)$，由 [平移公式 (2)](limit.md) 或格上取极限。用 (2)、Markov 不等式和 Borel–Cantelli 得 $L_i(t,z+nf)\le o(n^2)$。由凸性补全实数。取 $u=0$ 给 $F_i$ 的上界，支撑超平面给线性下界。任意固定 $v\in H$ 亦有 $F_i(v+sf)=o(s^2)$，因为 $\nabla F_i$ 一致 Lipschitz。该论证在同一基点对全部 $v$ 生效。

梯度也满足 $\|\nabla F_i(v+sf)\|=o(s)$。事实上设 $G$ 为 $F_i$ 减去其原点的仿射支撑，$B>0$ 为梯度 Lipschitz 常数。由 $G\ge0$ 与在 $x-B^{-1}\nabla G(x)$ 的二次上盖有 $\|\nabla G(x)\|^2\le 2B G(x)$。由此及 (3)，
$$
 \frac1S\int_0^S\langle f,R_i(v+sf) f\rangle\,ds\longrightarrow0 .
$$
又有 $R_i\succeq U_i/(1+b\|K_i\|_{\rm HS})$。因而 $U_i$ 的同一平均也趋零。对任意 $g\in H$，令 $g_n$ 是将 $g$ 截到 $[-n f,n f]$ 的函数。它在 $H$ 中趋于 $g$。由 $U_i$ 的核逐项非负，
$$
 \langle g_n,R_i g_n\rangle\le\langle g_n,U_i g_n\rangle
                            \le n^2\langle f,U_i f\rangle .
$$
取 $S\to\infty$ 再取 $n\to\infty$，得到
$$
             \frac1S\int_0^S R_i(v+sf)\,ds\longrightarrow0
                       \quad\text{按弱算子拓扑}.                    \tag{6}
$$
$R_i$ 本身不需要逐核非负。

把 (5) 用到 (4) 得 $c=0$。记 $F=F_P-F_Q$，则 $F(v+sf)=F(v)+sD_fF(v)$。在 $v$ 上求梯度，利用 $o(s)$ 得 $\nabla D_f F(v)=0$。故 $\nabla^2 F(v+sf)$ 与 $s$ 无关。再用 (6) 得 $\nabla^2 F(v)=0$。这一步是用一个方向检出全部方向的关键。

## 撤去坐标变换

$\nabla F_P(0)-\nabla F_Q(0)$ 作为 $z$ 的 $H$ 值函数沿所有固定平移几乎处处不变。对其可数基坐标用尾部论证，它必为确定向量。翻号对称使两份梯度均为奇函数，故此向量为零。因此几乎每个基点上两份梯度对所有 $v$ 重合。对该基点，映射
$$
          v\longmapsto v-b\nabla F_i(v)
$$
为 $w\mapsto w+b\,m_i(t,z+w)$ 的逆，因而满射。由 (3) 两份 $m_i(t,z+w)$ 对所有 $w$ 相等。于是 $L_P-L_Q$ 沿平移不变，尾部论证给常数，密度均归一使常数为零。纯噪声下报告密度相同，取特征函数约去同一独立高斯噪声即得 $D$ 内同律。

## 回到正实格距

写 $r_R$ 为半径 $R=1/a$ 上按同一方差探针和同一白噪声定义的 (1)。沿任一场律收敛列，按 [极限稿](limit.md) 的强单调性及协方差收敛，$r_R$ 在纯噪声下依概率收敛至相应 $r_i$。因此 Comparator C 等价于
$$
 \boxed{\quad
\lim_{\epsilon\downarrow0}\liminf_{R,S\to\infty}
          \sup_{c\in\mathbb R}\Pr\{|r_R-r_S-c|\le\epsilon\}>0 .
 \quad}                                                              \tag{7}
$$
外层先固定 $\epsilon$，内层是对所有充分大的正实 $R,S$ 取下极限。两极限的次序不可倒置。

确实，若 C 成立，所有方差一切线相同，任意两列可同时再取收敛列，故 (7) 的左边等于一。反之，若两列在 $D$ 内的场律极限不同，则差的极限分布绝对连续。对任意固定 $\epsilon$，内层下极限至多为极限变量在任意长度 $2\epsilon$ 闭区间内的最大概率。可沿这两列对近优区间中心取收敛子列，因 $r_R$ 一致有界。送 $\epsilon\downarrow0$ 得零。

若所有切线在 $D$ 内同律，取中心在零的小球，用平移不变性将其移入 $D$。对任意 $l>1$，两切线 $X,Y$ 与各自按 $X(f(\cdot/l))$ 伸缩并重新用参考窗归一后的场都在切线族。用同一个支在小球、方差非零的 $g$，在伸缩后两场上比较 $g(l\,\cdot)$，由原先 $g$ 的方差相同得两个重归一常数相同。再将任意有限个紧支测试函数一起缩进小球比较，得全空间同律。这里沿用 [局部判据的伸缩论证](../20261211-tangent-uniqueness/entropy/selector.md)，只用二阶选择伸缩常数。最后用 [紧性、矩传递与任意正单位的转换](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。因此 (7) 左边只有零和一两种可能。

仍须在原格证明 (7)。仅有对单个 $r_R$ 的方差界或两份 $r_R,r_S$ 的共同支撑无法推出这个关于差的集中度下界。

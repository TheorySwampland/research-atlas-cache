# 实现全部余弦矩等号但仍有投影熵的三分量质量型

这里的「全部」指每一档预解及每一张偶时间窗的**零阶和二阶矩**。不主张更高阶取等。

## 1　问题和结论

从[一阶矩 (1)–(4)](moment.md)看，零双迹给出的精确约束是 $m_2=2$，在齐次质量模型里它正好要求 $\mathcal R'(1)=0$。为判断能否靠质量正性和临界速度证明相反的严格不等式，下面给出解析反测。出发点是 02 的[两分量振子](../../20261211-ising-c4-02-entropy/glancing/two.md)，这里取应力的径向单位，在首方向后接一对耦合方向，以可变符号强迫次项**精确为零**。

存在同一份半轴模型，具下述性质。

* 非负质量平方 $H=M^2$，无零质量本征向量，真长度 $r$。对一切有界光滑长度窗有单位速度二重交换式，质量余弦传播速度至多一。
* 点源 $U$ 的谱是正常数乘 Lebesgue 测度，首项 $\zeta$ 的长度谱恰为 $dr$。全空间短端秩一估计的误差可取 $O(l m)$，$l$ 为长度上端，$m$ 为质量上端。
* 对 $C_p=p(H+p^2)^{-1}U$，每个 $p>0$ 都有
  $$
     \boxed{\quad
          \langle\zeta,C_p\rangle=1/p,\qquad
          \langle r^2\zeta,C_p\rangle=2/p^3 .
     \quad}                                                         \tag{1}
  $$
  特别是前稿迟到实波满足其带符号矩等式，连 $m_2$ 与无权势导数的消失也分别成立。
* $a=\langle U,C_p\rangle>1$ 不随 $p$ 改变，投影熵恰为 $\log a>0$，且
  $$
      \lim_{p\downarrow0}\log I(p,2-p)=\log a .
  $$
  因此单用上述输入得不到四分之一上界。$a$ 可任意接近一。

模型不含真实应力的三个偏振和换轴，更未构造 Ising 的切线。它检验由零双迹得到的余弦条件，没有令完整的双迹表为零。以下不使用数值近似作证明。

## 2　带一个自由边界值的型

空间取 $L^2(\mathbb R_+,dr;\mathbb C^3)$，实结构为复共轭。输入 $z=(z_0,z_1,z_2)$。选 $k\ge2,\ -1/2\le h\le1$，$\epsilon$ 为实数。定义
$$
 \begin{aligned}
       D_\epsilon z&=\left(z_0'+\epsilon(h z_1+k z_2)/r,\
                            z_1'+k z_2/r,\ z_2'\right),\\
       \mathcal V&=H^1\oplus H^1_0\oplus H^1_0,\qquad
       H=D_\epsilon^*D_\epsilon,\qquad
       \langle U,z\rangle=z_0(0),\qquad \zeta=(1,0,0).
 \end{aligned}                                                       \tag{2}
$$
$H^1_0$ 是零边界的半轴 Sobolev 空间，$D_\epsilon$ 的域为 $\mathcal V$。从最后一行向上依次用 $\|u/r\|\le2\|u'\|$，有
$$
       \|z'\|\le C_{k,\epsilon}\|D_\epsilon z\|,\qquad
       \|D_\epsilon z\|\le C_{k,\epsilon}\|z'\|.
$$
于是算子闭且稠定，$H$ 的核为零。$U$ 按图对偶读。$r$ 是乘法本身。$D_\epsilon(fz)=fD_\epsilon z+f'z$ 给 $[f,[H,f]]=2(f')^2$，按质量型读。

为核对传播，取非对角块为 $D_\epsilon,D_\epsilon^*$ 的自伴二行算子。用同一实有界 Lipschitz 函数 $f$ 作用两行，交换子范数至多 $\|f'\|_\infty$，伴随域的断言直接取伴随。故其时间酉用 $e^{b f}$ 共轭后的范数至多 $e^{|bt|\|f'\|_\infty}$，由有界扰动的变分公式即得。取一个闭集的截断距离并送 $b\to\infty$，从第一对角块得到质量余弦传播。$U$ 可在图对偶中以零点右侧平均逼近，故任一余弦时间紧支的偶 Schwartz 窗 $\chi$ 作用于它后也有同一上支撑。

质量带 $M\le m$ 上有
$$
    \|\mathbf1_{r\le l}(z-\zeta\langle U,z\rangle)\|
              \le l\|z'\|\le C_{k,\epsilon}lm\|z\|.
$$
对所有 $z\in\mathcal V$ 有 $|\langle U,z\rangle|^2\le C\|z\|\|Mz\|$。这也给出全偶首项的伴随估计。常波满足 $D_\epsilon\zeta=0$ 于有界段，允许触零。酉伸缩为 $z(r)\mapsto d^{-1/2}z(r/d)$。由 (2) 各项的齐次性，$a=\langle U,C_p\rangle>0$ 与 $p$ 无关，质量累计正比于 $m$。特别 $C_p(r)=C_1(pr)$。$E_p=e^{-pr}\zeta$ 的图能量 $\|(H+p^2)^{1/2} E_p\|^2=p$。由 $\langle U,E_p\rangle=1$ 得
$$
            w_p=E_p-C_p/a,\qquad \Delta_p=1-1/a.
$$

## 3　固定点抵消的次项只需解零边界问题

以 $p=1$ 工作。$w=w_1$ 满足 $w_0(0)=0$，这里下标零指第一分量。令 $Y_\epsilon$ 为 $\mathcal V_0=(H^1_0)^3$ 中唯一的变分解
$$
 \langle D_\epsilon Y_\epsilon,D_\epsilon z\rangle+
        \langle Y_\epsilon,z\rangle
      =\int_0^\infty e^{-r}(h z_1+k z_2)\,\frac{dr}r
                    \qquad(z\in\mathcal V_0).                       \tag{3}
$$
按实向量写，右端有界由 Hardy 式。$E_1$ 代入左侧，对第一分量分部得到零，其余是 $-\epsilon$ 倍右侧。$C_1$ 代入为零。故 $w=-\epsilon Y_\epsilon$。右侧非零，所以 $\epsilon\ne0$ 时 $a>1$。对每个固定 $k$，$\Delta_1=O_k(\epsilon^2)$ 一致于 $h$。

对 $0<\alpha<1$，用 (3) 配 $f^2Y_\epsilon$，其中 $f$ 为 $e^{\alpha r}$ 的平滑截平，$|f'|\le\alpha f,\ f\le e^{\alpha r}$。左侧控制 $fY_\epsilon$ 的图平方，右侧用 $e^{-r}f$ 的平方可积及 $fY_\epsilon$ 的 Hardy 界。由此 $e^{\alpha r}Y_\epsilon$ 在图中有共同上盖，允许常数依赖 $k$，$|\epsilon|\le1$。普通图中 $Y_\epsilon$ 对 $(h,\epsilon)$ 连续，由两份变分方程相减及图等价即可。故以下积分亦连续，
$$
        N_\epsilon(h,k)=\int_0^\infty
                              (h Y_{\epsilon,1}+k Y_{\epsilon,2})\,dr .
$$
长端用正指数，短端用普通二次范数。对 $\mathcal R(z)$ 在实 $z<1$，用 (3) 配 $e^{zr}w$，得
$$
       \mathcal R(z)=\epsilon^2\int_0^\infty e^{-(1-z)r}
                            (h Y_{\epsilon,1}+k Y_{\epsilon,2})\frac{dr}r .
$$
因而
$$
                 \boxed{\quad \mathcal R'(1)=\epsilon^2 N_\epsilon(h,k).\quad} \tag{4}
$$
$G_p\equiv1$。前稿[一阶矩 (1)](moment.md)的证明只用 (2) 此处已证的性质，故 $\mathcal R'(1)=(1-m_2/2)/a$。其中 $m_0=1$ 也可直接用 $C_1$ 的变分式配趋于常波的大平台，平台的质量范数趋零。下面要使 $N_\epsilon$ 过零。

## 4　两分量中的对数项

在 $\epsilon=0$ 写 $u=Y_{0,1},\ v=Y_{0,2},\ b=u'+k v/r$，零分量恒零。今证
$$
       \boxed{\qquad
           N_0(h,k)=h(h+1)\log k+O(1),\qquad k\to\infty .
       \qquad}                                                      \tag{5}
$$
常数对所取 $h$ 一致。这里不能把 (2) 的图等价常数当作与 $k$ 无关。

对 $f$ 取上一节 $\alpha=1/2$ 的截平，令 $W$ 是 $(fu,fv)$ 在零耦合两行型中的图范数。则
$$
   \|(fu)'\|\le (1+2k) W,\qquad
   \int_0^\infty e^{-r}f\,|fu|\,\frac{dr}r\le C\sqrt k\, W .
$$
第二式在 $r<1/k$ 用 $|fu|\le\sqrt r\|(fu)'\|$，余段对 $1/r$ 用二次范数。对 (3) 的另一个源用
$$
      k fv/r=f b-fu' .
$$
第一项的范数至多 $C W$。第二项在积分 $\int e^{-r}f^2 u'\,dr$ 中分部，边界为零，所得上界仍是 $C W$。因此用 (3) 配 $f^2 Y_0$ 并去截断，得到
$$
           \|e^{r/2} (u,v,v',b)\|\le C\sqrt k,\qquad
                                 \|u'\|\le C k^{3/2}.             \tag{6}
$$

取平滑 $F$，$r\le1/k$ 为零，$r\ge2/k$ 为一，一阶、二阶导数分别至多 $Ck,Ck^2$。在 (3) 的两行中放 $(F,-rF'/k)$，使第一行导数与耦合**完全相消**。可先在 $R$ 到 $2R$ 平滑截去长端，对截后的 $F$ 做同一构造，按 (6) 去截断。得
$$
    \int F u
       =h\int e^{-r}F\,\frac{dr}r-\int e^{-r} F'\,dr
          +\frac1k\int\left[v'(rF')'+v rF'\right]dr .
$$
右端第一项是 $h\log k+O(1)$，第二项有界，第三项由 (6) 和 $\|(r F')'\|\le C\sqrt k$ 亦有界。又 $\int_0^{2/k}|u|\le C k^{-3/2}\|u'\|\le C$，故
$$
                  \int u\,dr=h\log k+O(1).
$$
再用 $(0,r^2/k)$ 测试 (3)，同样可去长截断，得
$$
       \int r b\,dr=1-\frac1k\int(2r v'+r^2 v)\,dr=1+O(k^{-1/2}).
$$
由于 $k v=r b-r u'$，分部得到 $k\int v=\int u+\int r b$，证得 (5)。

## 5　精确取零

取充分大的固定 $k$。(5) 在 $h=-1/2$ 为负，在 $h=1$ 为正。再取任意充分小的 $\epsilon>0$，(4) 保持这两个严格符号。连续性给中间的一个 $h$ 使 $\mathcal R'(1)=0$。此时 $m_2=2$。由齐次性得到 (1)。按[对偶稿 (2)][dual]中用过的余弦时间紧支撑及 Laplace 唯一性，对任意偶 Schwartz 窗 $\chi$ 其余弦原像光滑紧支时，
$$
      \langle\zeta,\chi(M)U\rangle=\chi(0),\qquad
      \langle r^2\zeta,\chi(M)U\rangle=-\chi''(0).
$$
具体地，$S_R=\sin(RM)U/M$ 在 $r\le R$ 上，范数至多 $C\sqrt R$，所以两配对有多项式上盖。$C_p=\int_0^\infty p e^{-pR} S_R\,dR$。由 (1) 恢复两配对为 $R,R^3/3$，弱微分即得上述两式。

最后 $C_1$ 在零端的连续代表取值为 $a\zeta$。$C_p(r)=C_1(pr)$，故 $F(2-p,p)\to a/2$。例如用 $|C_1(x)-a\zeta|\le \sqrt{x}\,\|C_1'\|$ 支配即可。于是 $I(p,2-p)\to a$，正好给出全份投影熵。这个例子同时满足[换向响应](response.md)的两个核正性及[一阶矩](moment.md)的精确抵消。

## 6　为何还要真实的角向信息

可以沿用 [02 位置概率扩张](../../20261211-ising-c4-02-entropy/glancing/two.md#加入位置概率)，在各分量上张量该文的同一角空间，给质量型加上同一 $r^{-2}$ 角能量。角常数块约化质量，全部计算不变。角余项由其谱隙给 $\|z/r\|\lesssim\|Mz\|$，只需上述零端迹估计，故仍有 $O(lm)$ 的全空间首项。由径向导数的系数一，角概率的一阶、二阶矩和整组剖面的质量双交换子同该文。此项扩张按所引证明读取，不是 (1)–(5) 的必要输入。

因此仅增加质量的径向域正则性，甚至把首项误差提高到线性，也不能据此断言 (3) 中的能量积分严格为正。模型**没有**实现真实 Pauli–Lubanski 算子的二次交换式、两光线的完整换轴及三个应力列的联合分布。特别不把其单点齐次性解释成有非零应力迹的物理固定点。

[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md

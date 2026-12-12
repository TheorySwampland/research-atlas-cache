# 原格上逐层预测的有号重心

对[半轴型](mellin.md)给一个实际概率解释和全律判据。只用同一份原格。下述转移及反射正性用[同一转移算子](../filament/stack.md#同一转移算子)，面迹和[单面恢复](../../20261211-tangent-uniqueness/fk/single.md)、[格距换元](../../20261211-tangent-uniqueness/transport/mesh.md)以及末步 [07](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)沿用各自的候选前件。不需[两站稿](point.md)的源编码和热短对输入。

## 只测原格上的预测

固定 $0<\gamma<1$ 一次。以第三坐标为时间，记 $\mathcal F_i$ 为整张第 $i$ 层格面，$T$ 为一步层转移，$0\le T\le I$。取非零实平面窗 $\psi\in C_c^\infty(\mathbb R^2)$。令 $B_{s,i}$ 是格距 $1/s$ 在第 $i$ 层以同一真实体窗标准差归一的面窗的正弦，
$$
 B_{s,i}=\sin\left(u_s\sum_{x\in\mathbb Z^2}
        \sigma_{(x,i)}\int_{(x+[0,1)^2)/s}\psi(y)\,dy\right).
$$
这里 $s$ 为正整数，$u_s$ 是体场归一的自旋乘数。固定 $\tau>0$，$a_s=\lceil\tau s\rceil$。读
$$
 A_{s,i}=B_{s,i}-E[B_{s,i+a_s}\mid\mathcal F_i],
 \qquad V_s=\sum_{i>0}v_i A_{s,i},\qquad
 P_j(v)=\sum_{s\ge1}s^{-2-\gamma}\,\|E[V_s\mid\mathcal F_j]\|_2^2 .
$$
$v$ 为实有限表且 $\sum v_i=0$。每个 $P_j$ 是真实预测平方的正平均，除去同一个常数因子可以视为独立抽一次 $s$，抽到的 $s$ 告知预测者。设
$$
  \mathcal C(v)=\sum_{j\in\mathbb Z}2j\,P_j(v),\qquad
  \delta_N(\psi,\tau)=\inf_{\substack{\operatorname{supp}v\subset[N,\infty),\ \sum v_i=0\\
                                     \sum i^{2-\gamma}v_i^2=1}}\mathcal C(v).
$$
绝对一阶矩 $\sum |j|P_j(v)$ 有限。取任意一个在正轴内部有聚点的 $\tau$ 集合 $J$，也可只取满足 $\sum_{t\in J} t/(1+t^2)=\infty$ 的任一正数列的值域（求和不计重复，例如所有正整数），则
$$
 \boxed{\quad \mathrm C\quad\Longleftrightarrow\quad
       \lim_{N\to\infty}\delta_N(\psi,\tau)\ge0
                     \quad(\psi\text{ 如上},\ \tau\in J).
       \quad}                                                       \tag{1}
$$
若 C 失败，在某个固定 $\psi,\tau$ 上任何远处都有任意高维子空间，其整个单位球面上的有号重心小于一个共同严格负数。$\psi$ 可限于可数稠密集。只在末步从各条切线定常到 C 使用 07。未证明右侧的负方向排除。

## 层转移的准确计算

把单层函数统一移回第零层，以 $A_s,B_s$ 记之。则 $A_s=(I-T^{a_s})B_s$。对 $n\ge0$ 写
$$
 \begin{aligned}
 C_s(n)&=\langle B_s,T^n B_s\rangle,\qquad
 G_s(n)=\langle A_s,T^n A_s\rangle
         =C_s(n)-2C_s(n+a_s)+C_s(n+2a_s),\\
 H_s(n)&=(n+1)G_s(n)+2\sum_{l\ge1}G_s(n+2l),\\
 H(n)&=\sum_{s\ge1}s^{-2-\gamma}H_s(n).
 \end{aligned}
$$
$C_s$ 是质量至多一的测度在 $[0,1]$ 上的幂矩，$G_s$ 所用测度再乘 $(1-q^{a_s})^2$，$q$ 表谱变量。逐个 $q$ 估计立得
$$
 \begin{gathered}
  \sum_{n\ge0}G_s(n)\le a_s,\quad
  \sum_{n\ge0}nG_s(n)\le a_s^2,\quad
  0\le G_s(n)\le C_\tau\min(1,s^2/(1+n)^2),\\
  |G_s(n)-G_s(n+1)|\le
       C_\tau(1+n)^{-1}\min(1,s^2/(1+n)^2).                        \tag{2}
 \end{gathered}
$$
前两式用 $1-q^a\le\min(1,a(1-q))$ 后求几何级数。后两式再用 $\sup q^n(1-q)^b\le C_b(1+n)^{-b}$。

由 Markov 性与反射，移回的单项预测就是 $T^{|i-j|}A_s$。对固定 $i>0$，
$$
      \sum_j |j|\,\|(T^{|i-j|}-T^{|j|})A_s\|^2\le C_i
$$
一致于 $s$。实际上在 $|j|>2i$ 上，逐谱点用 $q^{|j|-i}(1-q^i)$ 控制差的绝对值，平方乘 $|j|$ 求和有界，余项有限。由 $\sum v_i=0$ 可逐项减去 $T^{|j|}A_s$，从而得绝对一阶矩。若固定 $s$，(2) 也允许每一对 $i,l$ 各自先求和。于是
$$
  \begin{aligned}
   \mathcal C(v)
   &=\sum_{i,l}v_iv_l\sum_s s^{-2-\gamma}
          \sum_{j\in\mathbb Z}2j\,G_s(|i-j|+|l-j|)\\
   &=\sum_{i,l}(i+l)H(|i-l|)v_iv_l.                               \tag{3}
  \end{aligned}
$$
第二步把 $j$ 与 $i+l-j$ 平均，内段有 $|i-l|+1$ 项。这里先按各个 $s$ 展开、再按 $s$ 合并，不能把逐对的绝对一阶矩随 $s$ 求和当作有界。

由 (2) 与单调性，
$$
 \begin{aligned}
  0\le H_s(n)&\le C_\tau\min(s,s^2/(1+n)),\\
  |H_s(n+1)-H_s(n)|&\le C_\tau\min(1,s^2/(1+n)^2).
 \end{aligned}
$$
第二式中的尾和差直接按所有剩余步长望远镜求和。故 $H(0)<\infty$，且
$$
            b_n=n^\gamma H(n),\qquad
      0\le b_n\le C,\qquad |b_{n+1}-b_n|\le C/n\qquad(n\ge1).         \tag{4}
$$
由此 (3) 具有[原格矩阵](matrix.md)的全部分析性质，含允许任意 $O(i)$ 的对角。余下需算出对数平移极限，并反演尺度平均。

## 对数平移极限

用 $Y_v$ 记从一枚实际切线 $X$ 按长度倍率 $e^v$ 重新归一所得切线。对任一切线 $Y$，记
$$
 C_Y(k)=E[\sin Y|_{z=0}(\psi)\sin Y|_{z=k}(\psi)]
       =\int_{(0,\infty)} e^{-mk}\,d\nu_Y(m),\quad k\ge0 .
$$
谱表示可以由格上 $q\mapsto-s\log q$ 后取弱极限。两层面迹的收敛由分离点矩、平面 Wick 可积上盖与矩确定性成立，也允许两层相对高度趋零，因水平距离已给出可积上盖。故 $C_Y$ 在零点连续，排除谱在正无穷的质量。聚类和翻号对称给 $C_Y(k)\to0$，排除零点质量。聚类也可先以有界窗的矩级数逼近，再对各偶矩用远组分离。总质量至多一，Laplace 唯一性给出 $\nu_Y$ 在紧质量区间上随 $Y$ 的模糊连续性。

若 $s\to\infty$ 沿实现 $Y$ 的列，$n/s\to k>0$，由 (2) 和 Riemann 求和，
$$
 \frac{H_s(n)}s\longrightarrow h_Y(k,\tau)
  =\int_{(0,\infty)}(k+m^{-1})e^{-mk}(1-e^{-\tau m})^2\,d\nu_Y(m).
$$
内段给 $k$，外段按间距 $2/s$ 积分给 $m^{-1}$。有 $0\le h_Y(k,\tau)\le C_\tau\min(1,1/k)$。

若 $R\to\infty$ 沿实现 $X$ 的列，则
$$
       b_{\lfloor Re^u\rfloor}\longrightarrow
       a_X(u,\tau)=\int_0^\infty k^{\gamma-1}
                             h_{Y_{u-\log k}}(k,\tau)\,dk.          \tag{5}
$$
确实 $n=\lfloor Re^u\rfloor$，$s/n\to r\in(0,\infty)$ 给 $Y_{u+\log r}$，将 (4) 中的 $s$ 和先换成 $r$ 积分，再取 $k=1/r$。截到紧段两端的统一误差由 $H_s(n)/s\le C\min(1,s/n)$ 控制。由 (4) 可取局部一致收敛。反过来，所有对数平移聚点也如此。

因此[原格矩阵 (4)](matrix.md)与[半轴型 (1)](mellin.md)给出
$$
      \lim_N\delta_N(\psi,\tau)\ge0
       \quad\Longleftrightarrow\quad
      a_X(\cdot,\tau)\text{ 为常数，对每条 }X .                       \tag{6}
$$
这里只重用矩阵稿在 (2) 后的分析证明，以 (4)–(5) 代入，未把两站外源稿的前件带入。若 (6) 失败，该稿末段的任意多维负子空间证明也适用。

## 用层距反演一次

固定一枚 $X$ 和窗 $\psi$。令
$$
 M_u(dm)=\int_0^\infty k^{\gamma-1}(k+m^{-1})e^{-mk}
                                    \nu_{Y_{u-\log k}}(dm)\,dk .
$$
这是 $(0,\infty)$ 上的正测度。在每个 $[r,2r]$ 上其质量至多 $C_\gamma r^{-1-\gamma}$，只需将被积核按区间取上盖，$\nu$ 总质量至多一。由 (5)，
$$
                a_X(u,\tau)=\int(1-e^{-\tau m})^2 M_u(dm).
$$
此式在 $\Re\tau>0$ 解析，两端的可积性用 $0<\gamma<1$。若 (6) 对 $\tau\in J$ 成立，任取 $u$ 和 $u'$，上式之差恒零。内部聚点用唯一性定理。若用发散条件，按 $|1-e^{-\tau m}|\le\min(2,|\tau|m)$ 在二幂区间求和，差的绝对值至多 $C|\tau|^{1+\gamma}$。除以 $(1+\tau)^2$ 再用 $(\tau-1)/(\tau+1)$ 换元，所得有界圆盘全纯函数若不恒零，零点 $z$ 满足 $\sum_z(1-|z|)<\infty$。确实先除掉圆心有限阶零点，再用 Jensen 公式令半径上升到一即可。这与发散条件矛盾。

记
$$
                 L(t)=\int m^2 e^{-tm}(M_u-M_{u'})(dm).
$$
对差求两次导数得 $L(t)=2L(2t)$。区间上盖给 $|L(t)|\le C t^{\gamma-1}$，因此
$$
               |L(t)|=2^{-n}|L(2^{-n}t)|\le C 2^{-n\gamma} t^{\gamma-1}.
$$
于是 $L=0$。先乘 $m^2e^{-m}$ 用有限测度的 Laplace 唯一性，得 $M_u=M_{u'}$。

## 用对数卷积反演第二次

设 $\eta$ 是测度 $dv\,\nu_{Y_v}(dm)$ 在 $(v,m)\mapsto(v-\log m,m)$ 下的像。令 $h(w)=e^{\gamma w}(1+e^w)e^{-e^w}$。有
$$
        du\,m^{1+\gamma}M_u(dm)
                     =(h*_{1}\eta)(du,dm),\qquad
        \widehat h(\xi)=(1+\gamma-i\xi)\Gamma(\gamma-i\xi).
                                                                    \tag{7}
$$
第一式只沿首坐标卷积。先换 $v=u-\log k$，再换 $w=\log(mk)$，则 $u=v-\log m+w$，正好得到该式。第二式由 $e^w$ 换元。$h$ 是 Schwartz 函数，乘子在所有实频率无零点。

对 $m$ 用任意紧支光滑测试，所得 $\eta$ 是平移有界测度，因为一单位区间的原像落在固定长度的 $v$ 区间。由 $M_u$ 不依赖 $u$，(7) 右侧的分布导数为零，Fourier 变换后按紧频段除去无零点乘子，得 $\partial_1\eta=0$。这对每个 $m$ 测试成立，故 $\eta$ 沿首坐标平移不变。逆变换保留该不变性，$\nu_{Y_v}$ 由模糊连续性处处相同。取总质量即得
$$
       E\cos(2 Y_v|_{z=0}(\psi))
                       =1-2\nu_{Y_v}((0,\infty))
$$
不随 $v$ 改变。由零场对称，这些数给出完整平面特征泛函。用所有窗及单面恢复知整条轨道同律，按 07 全定常选择稿及其前件得到 C。反向若 C 成立，(5) 显然与 $u$ 无关，故得 (1)。

**边界**　$\mathcal C$ 是带符号的重心分子。虽然 $P_j$ 逐层非负，$v_i$ 所在层号也全正，$P_j$ 在负层仍有贡献。单由条件期望收缩无法决定 (1) 的符号。

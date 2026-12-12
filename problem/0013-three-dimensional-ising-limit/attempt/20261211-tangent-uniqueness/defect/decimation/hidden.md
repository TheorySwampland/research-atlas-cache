# 对全部上集的远端比较和远根随机序

取[入口](README.md)的两份独立原格，$k\ge1$ 为整数。观测 $Z_i=\sigma_i+\tau_{ki}$，$i\in S$，$N=|S|\ge1$。记
$$
     B=\max_{i\in S}\sum_{j\in S\setminus\{i\}}G(i,j),\qquad
     M=\max_{\varnothing\ne A\subset S}\frac{|A|}{C(A)} ,
$$
其中 $C(A)$ 是[硬翻稿](flip.md)的全正磁荷，$1\le M\le N$。$b<3/4$ 和 $a>1/2$ 为[滑动磁幂](../../rigidity/upper.md)上、下指数。采用[硬翻 (1)–(3)](flip.md)、[三阶估计](entropy.md)、[完整环带 (3)](../../higher/corridor.md)等候选输入。

## 结论

有模型常数 $\epsilon,c>0$，使
$$
 \boxed{\quad B\{M+\log(2+N)\}\le\epsilon
  \quad\Longrightarrow\quad
       \alpha(F)\ \ge\ c k^{-b}\beta(F)
       \qquad(F\ \text{任意递增}).
 \quad}                                                             \tag{1}
$$
这里 $\alpha,\beta$ 分别为 $F(Z_S)$ 在第一、二层的远端磁荷。无梯度熵或二阶范数限制，也没有假设某一枚荷不太小。对任意 $S\subset Q_R(o)$ 及 $|y-o|_\infty\ge D R$，$D$ 充分大固定，还可把两荷换成
$$
       \frac{E[\sigma_y F]}{G(o,y)},\qquad
       \frac{E[\tau_{ky} F]}{G(ko,ky)} .                            \tag{2}
$$
故有 $k_0<\infty$ 使每个 $k\ge k_0$ 及满足 (1) 前件的 $S$ 上，[单根稿 (1)](../root.md)的**同号双根条件下随机序**成立，根取 (2) 的 $y,ky$，把 $\tau$ 改号恢复差读数即可。这一步用 $G(ko,ky)/G(o,y)\le C k^{-2a}$ 及 $2a>b$。对 $k=2,3$ 这里只得到磁荷的固定比例，未证明两个系数相等的单根序。

若 $S$ 在 $Q_R$ 内互距至少 $c_0 R/N^{1/3}$，则
$$
               N\le c_1 g_R^{-3/2}                                 \tag{3}
$$
已足以使用 (1)，$c_1>0$ 只依 $c_0$ 和模型。此范围允许 $N g_R$ 趋于无穷。早先逐图样的[有效键条件 (5)](../root.md)在规则阵列上只用到 $N g_R$ 为小常数的情形。这里仅在最后一步比较所有上集，不要求给出逐站乘积表后仍有 FKG。

## 全部单站响应同时良好

写 $s=\sigma_S,t=(\tau_{ki})_{i\in S}$。取 $L_X(s),L_Y(t)$ 为[硬翻稿](flip.md)的条件磁荷，在有限根版本则取
$$
           L_X(s)=E[\sigma_y\mid \sigma_S=s]/G(o,y),
$$
$L_Y$ 类似。两者的期望均为零。下文的固定常数对两种选择一致，先说明所需的有限根改动。

* 任意两张图样只在 $A$ 不同时，$|L_X(s')-L_X(s)|\le C C(A)$，$|L_Y(t')-L_Y(t)|\le C k^b C(A)$。确实，有限根全正钉响应由[完整环带 (3)](../../higher/corridor.md)上盖于相应磁荷乘 $C G(o,y)$，再用[三次容量 (7)](../capacity.md)作整数膨胀。夹逼时用任意共同实场差比较。特别两份条件读数均有统一单站振幅上盖，单站时在细层也只花常数，因 $C(\{ki\})=1$。故 $|L_X|+|L_Y|\le C N$。
* 若 $i$ 处硬翻的增量至少为固定 $\zeta>0$，则[硬翻 (3)](flip.md)对有限根的 $L_X$ 同样成立。所引证明只需在其 (5) 中将 $\sum_j v_j G(y,j)/G(o,y)$ 上盖于 $C|v|$，由定倍比较即得，不需送远。
* 给定 $A\subset S\setminus\{i\}$，以 $r_i(A)$ 表 $\sigma_i,\sigma_y$ 的条件协方差除以 $G(i,y)$，无限远时用[梯度熵稿](entropy.md)的极限。它从一开始，给出一枚 $j$ 的条件均值损失介于零及 $C G(i,j)$ 之间，一次增量扣去该条件均值后绝对值至多 $C\sqrt{G(i,j)}$。前者按条件协方差公式和 $G(j,y)\asymp G(i,y)$，后者按[梯度熵 (2)](entropy.md)的推导。有限根用 09 端[实场三阶 (2)](../../../20261211-ising-c4-09/third.md)即可，固定钉值先按删图上的邻站场处理，各二点再由完整原格上盖。

对固定 $i$ 依次给出其余全部自旋。总漂移损失至多 $C B$，中心化鞅差的上盖平方和至多 $C B$。因此 $B$ 充分小时，由 Azuma 不等式和并界，除了概率至多 $C N e^{-c/B}$ 的例外，每个 $i$ 同时有 $r_i(S\setminus\{i\})\ge1/2$。$B=0$ 时例外为空。由二值协方差公式，存在统一 $\zeta>0$，使事件
$$
       E=\{s:\ L_X(s^{i,+})-L_X(s^{i,-})\ge\zeta
                                      \text{ 对每个 }i\in S\}
$$
满足同一概率上盖 $\Pr(E^c)\le C N e^{-c/B}$。这里只在基准图样上要求单翻良好。

## 给定和表后耦合隐藏符号

在 $z\in\{-2,0,2\}^S$ 上令
$$
       J(z)=E[L_X(s)-\lambda L_Y(t)\mid Z=z],
                \qquad \lambda=c_* k^{-b},
$$
$c_*>0$ 待选。每一张和表都有正概率。非零站两份符号已定，零站上 $s_i=-t_i$，称该符号为隐藏符号。给出其余所有符号时，每个隐藏符号的正负率均有固定正下盖 $p_0$。这是因为它的两种概率比为两层相应条件赔率的商，单层有限能量给出上下界。

对 $z\le z'$，$A=\{i:z_i<z_i'\}$，$U$ 为两表共同的零站。可以耦合给定 $z$ 和 $z'$ 后的两对符号，使
$$
           E\,\#\{j\in U:s_j\ne s_j'\}\ \le\ C B|A| .             \tag{4}
$$
先任意耦合 $A$ 上的两份条件边际。给出 $A$ 及共同已定的站后，在 $U$ 上每份表仅剩一套隐藏符号。改变一枚 $i\ne j$ 的符号使 $j$ 的条件正率至多改变
$$
                        c_{ji}=C [G(i,j)+G(ki,kj)] .
$$
即使 $i\in A$，两层改变不同也用此上盖。单层条件均值的改变由实场差比较与 GKS 上盖，条件对数赔率在这些均值的固定内区间上 Lipschitz，再将两层对数赔率相减即得。$c_{jj}=0$，各行和列和至多 $C' B$，由滑动幂及轴向比较。用同一均匀数随机选 $U$ 内一站对两表同时热浴更新，在有限状态空间取平稳耦合。两边缘都是指定的条件律，因单层更新均有严格正率。各站分歧率满足
$$
         p_j\le\sum_{i\in A}c_{ji}+\sum_{i\in U}c_{ji}p_i .
$$
求和吸收即得 (4)，$U$ 为空时无需更新。此处只用小行和，未断言隐藏符号有正关联。

## 从一枚良好基点比较全部更大的表

称 $z$ 良好，若 $\Pr(E^c\mid Z=z)\le p_0/2$。设 $z$ 良好，$z'\ge z$ 任意。按上面的耦合，在 $A$ 上两层符号各自只增不减。每个 $i\in A$ 在第一层实际翻正的概率至少为 $p_0$，因为若起点或终点之一是零标签，则用该表上的隐藏符号边际；两端都非零时必翻。

先只做 $A$ 上的第一层实际翻正，记它们的集合为 $A'\subset A$。在 $E$ 上取[硬翻 (2)](flip.md)中为整个 $A$ 预选的权 $w$，再用其 (3) 的 $w'=w\mathbf1_{A'}$。此处只需对 $A'$ 内的站有负号和单翻增量下盖，证明中从未翻动 $A\setminus A'$。在 $E^c$ 上由单调性至少不亏。因此期望增量下盖为
$$
         c\sum_{i\in A}w_i\Pr(i\in A',\,E)
                                  \ge c' C(A).
$$
再做 $U$ 上的改动，绝对代价至多 $C B |A|$，由 (4) 及单站振幅。第二层全改动的期望绝对值至多 $C k^b C(A)+C B |A|$。由 $B M\le\epsilon$，先选 $\epsilon$ 充分小，再选 $c_*$ 充分小，得
$$
             J(z')-J(z)\ge c'' C(A)\ge c'' |A|/M.                 \tag{5}
$$
特别地，终点 $z'$ 可以极其罕见，未要求它良好。

## 对所有上集的精确非负性

令 $\mathcal G$ 为良好表集，$p=\Pr(Z\notin\mathcal G)\le C N e^{-c/B}$。置 $T(z)=\sum_i z_i$，$\delta=c''/(4M)$。按 (5)，
$$
  J_*(z)=\delta T(z)+
         \max\left(-C_0 N,\ \max_{w\le z,\,w\in\mathcal G}
                                   [J(w)-\delta T(w)]\right)
$$
满足 $J_*-\delta T$ 递增，$J_*=J$ 于 $\mathcal G$，$J_*\le J$ 于 $\uparrow\mathcal G$。空最大值忽略，$C_0$ 取足够大的固定常数。两者绝对值至多 $C_1 N$，故 $E J_*(Z)\ge-C_2Np$。$Z$ 是两层正关联自旋的递增像，所以正关联。

对任一上集 $\mathcal U$，$0<u=\Pr(Z\in\mathcal U)\le1/2$，有 $T-2\mathbf1_{\mathcal U}$ 递增，因为和表严格上升的最小总增量为二。于是
$$
 E[J_*\mid\mathcal U]-E J_*
       \ge \delta(E[T\mid\mathcal U]-E T)
       \ge 2\delta(1-u)\ge\delta .
$$
而 $(\uparrow\mathcal G)^c$ 递减，在 $\mathcal U$ 下的概率至多 $p$。故
$$
                     E[J\mid\mathcal U]\ge\delta-C_3 N p .
$$
因 $M\le N$ 且 $B\log(2+N)\le\epsilon$，在 $\epsilon$ 足够小时右端至少为 $\delta/2$。对概率超过一半的上集取补集再翻号，使用 $J(-z)=-J(z)$。这样对每个上集都有
$$
            E[J\,\mathbf1_{\mathcal U}]
                        \ge\frac{c}{M}\min(u,1-u).                  \tag{6}
$$
层集分解即得 (1) 及 (2)。在 (6) 中保留小集概率是为避免把极小上集支付成固定绝对误差。此节的单调延拓借鉴 10 端[有限表的高斯平滑序](../../../20261211-ising-c4-10-replica-coupling/tilt/gaussian.md)，这里的有效比较直接在原自旋和表上完成。

## 规则阵列的范围

按[前缀稿末节](prefix.md)，有 $B\le C N g_R^2$ 和 $\max_i V_i\le C N^2 g_R^2$。在任何 $A\subset S$ 上每站取 $c/(1+N g_R)$ 的权，就满足[三次容量](../capacity.md)的能量条件，故 $M\le C(1+N g_R)$。于是 (3) 充分，常数 $c_1$ 可统一取得，因为 $N^2 g_R^3\le c_1^2$ 且 $N g_R^2\log(2+N)\lesssim c_1$。同样论证允许在一张平面内，改用 $c_0 R/\sqrt N$ 的分隔，因 $2b<2$。

(3) 仍低于 $N g_R^2$ 为固定正数的读出规模。[热浴稿 (4)](heat.md)到达后一规模，代价是只比较一枚荷与 $\sqrt N\|F\|_2$ 同阶的测试。两种结果都未证明[稀疏极值](../sparse.md)所需的全部范围。

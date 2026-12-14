# 把全部二阶补偿吸收到一个固定的线性格扰动中

## 1　纯方差公式

沿用[二次变形 (1)–(3)](squaremotionpressure.md)的全部候选前提，特别只在简单周期分支内。以下为纸面候选。用 $R=e^u$，$H=\log Z$，$Z=\langle W\rangle$，$h_x=R^{d-3}f(x/R)$，$W=\exp(\sum_x h_x\sigma_x)$。记该稿的 $F,K,S_L,K_L,\chi$ 不变。

**结论。** 可取固定整数 $D$ 和一枚固定的有界有限支撑、翻号偶读数 $N$。置
$$
        \mathcal S_L=S_L+\sum_{a\in D\mathbb Z^3}\chi(a/L)N(a).
$$
只用题定模型原有的自旋，不加任何独立辅助随机变量。则对每个固定光滑紧支实磁源有
$$
 \boxed{\quad
 \begin{aligned}
   \lim_{L\to\infty}(\mu_h-\mu_0)\mathcal S_L
                    &=\partial_u H+O(R^{-\rho}),\\
   \lim_{L\to\infty}
       \{\operatorname{Var}_h\mathcal S_L-\operatorname{Var}_0\mathcal S_L\}
                    &=\partial_u^2 H+O(R^{-\rho}).
 \end{aligned}\quad}                                               \tag{1}
$$
因此同一条纯线性倾斜 $\exp(t\mathcal S_L)$ 在原点的前两次压力响应都模拟伸缩。与前稿不同，第二行不减去任何依赖场的局部反项。截断前的作用是有限程和周期的，未要求扰动后的作用是铁磁对相互作用，也未声称保持每站平移和立方对称。

## 2　有限格中制备条件方差

先证有限代数引理。设 $\sigma_i$ 是 $n$ 个独立符号，$m_i=E\sigma_i$ 满足 $|m_i|\le m_*<1$。固定 $k\ge1$，对所有充分大的偶数 $n$ 可取实函数 $B(\sigma;m)$，对 $(\sigma,m)$ 同时翻号不变，$|B|\le 2$，使每个次数至多 $k$ 的多项式 $p$ 都满足
$$
               E[Bp]=0,\qquad E[(B^2-1)p]=0.                      \tag{2}
$$

令 $P=\prod_i\sigma_i$，对 $|I|\le k$ 取正交归一系
$\psi_I=\prod_{i\in I}(\sigma_i-m_i)/\sqrt{1-m_i^2}$，包括常数。记 $\Pi$ 为投到其张成空间的正交投影。求
$B=P+A+PC$，其中 $A,C$ 在此空间内。(2) 化为
$$
        A=-\Pi P-\Pi(PC),\qquad
        C=-\Pi(PA)-\tfrac12\Pi[(A+PC)^2].
$$
每个 $\psi_I$ 的上确界至多固定常数，空间维数为 $O_k(n^k)$。$E[P\psi_I\psi_J]$ 除至多 $2k$ 个因子外都是独立均值的乘积，故 $\|\Pi P\|_2$ 和 $A\mapsto\Pi(PA)$ 的算子范数均为 $O(e^{-\gamma n})$，某个 $\gamma>0$。在 $\|A\|_2+\|C\|_2\le e^{-\gamma n/2}$ 的球上，二次项的 Lipschitz 常数至多 $C_k n^{k/2}e^{-\gamma n/2}$，因低阶空间的上确界至多 $C_k n^{k/2}$ 倍二次范数。因此右端将球严格压缩到自身，解唯一且 $|B|\le2$。同时翻号保持方程和球，$n$ 偶数使 $P$ 不变，故解具有所需对称。

在临界最近邻 Ising 中，任取互不相邻的 $n$ 个格站，给定其余全部自旋后，它们在零场下独立且 $|m_i|\le\tanh(6\beta_c)<1$。上述 $B$ 只用这些站及其一层邻站。若在这些站加磁表、模至多 $\varepsilon\le1$，对次数 $\le k-1$ 的有界多项式 $p$，
$$
   |E_h[Bp\mid{\rm 外}]|+
   |E_h[(B^2-1)p\mid{\rm 外}]|\le C_n\|p\|_\infty\varepsilon^2.     \tag{3}
$$
这是把有限条件权展开至一次，$B$ 仍按零场公式定义。若内站全无场则两项精确为零。

## 3　构造与方向安排

取 $k$ 大于 $F$ 支撑内的站数。固定上节的 $n$。把原格分为边长 $D$ 的胞 $C_a=a+[0,D)^3$，$a\in D\mathbb Z^3$。每胞在中心深处放同样的 $n$ 个非相邻站 $I_a$，取相应 $B_a$。选 $D$ 足够大，使这些站及一层邻站到胞壁的距离大于 $F,K$ 的支撑半径之和再加十。置 $v=3D e_1$，取固定 $C>D^3\|K\|_\infty+1$，
$$
           G_a=C-\sum_{y\in C_{a-v}}K(y),\qquad
           N(a)=B_a\sqrt{G_a}.                                     \tag{4}
$$
这是原格有限模板的平移。$G_a$ 避开 $I_a$，故在原零场中 $N(a)$ 给定 $I_a$ 外条件均值为零，条件二次矩为 $G_a$。位移 $v$ 有两个用处。每个 $K(y)$ 只分配一次，且 $a\ne b$ 时 $N(a),N(b)$ 至少有一方的内站完全不被另一方使用。确实跨胞依赖另一方内站只可能沿 $-v$ 方向，不能成二环。无需 $G_a$ 开方后仍是低次多项式。

## 4　计入所有交叉项

记 $\varepsilon=O(R^{d-3})$ 为场上盖，$\mathcal I$ 为内站碰到磁表支撑的胞，$|\mathcal I|\lesssim R^3$，$\mathcal N_L=\mathcal S_L-S_L$。所有估计对充分大 $R$ 使用固定的 $D,n,C$。由 (3)，
$$
         \mu_0\mathcal N_L=0,\qquad
         |\mu_h\mathcal N_L|\lesssim R^3\varepsilon^2 .
$$
两枚不同的 $N$ 在零场乘积均值为零。在加场下，彼此都不用对方内站的情形，可以同时条件化两组独立内站，费用至多 $C\varepsilon^4$，且两胞都须属于 $\mathcal I$。若有单向依赖，每胞至多固定个邻项，先条件化未被另一方使用的那组内站，付 $C\varepsilon^2$，这组须属 $\mathcal I$。所以全部非对角乘积费用至多
$C(R^6\varepsilon^4+R^3\varepsilon^2)$，去均值也在此界内。对角由 (3) 给
$$
  \operatorname{Var}_h\mathcal N_L-\operatorname{Var}_0\mathcal N_L
    =-\sum_a\chi(a/L)^2\sum_{y\in C_{a-v}}\mu_h K(y)
                 +O(R^6\varepsilon^4+R^3\varepsilon^2).             \tag{5}
$$
固定 $R$ 送 $L\to\infty$，主项与 $-\mu_h K_L$ 之差趋于零。确实权差只在 $|y|\asymp L$，为 $O_D(L^{-1})$，而 $\mu_h K(y)=O_R(L^{-2b})$，来自两端居中的全偶上盖，$b=d_->1$。

最后处理与 $S_L$ 的交叉项。零场每一项都为零，因为 $F(x)$ 在 $I_a$ 中次数小于 $k$。实磁表下只有 $a\in\mathcal I$ 能贡献。若 $x$ 距 $a$ 至多固定大常数，用 (3) 得 $O(\varepsilon^2)$。若更远，可先将 $N(a)$ 换成其条件均值，是 $O(\varepsilon^2)$ 的固定邻域读数。$|x-a|=l$ 不超过大倍 $R$ 时，用磁接触稿在 $x$ 处小比例 $l$ 盒预测 $F(x)$，得 $O(\varepsilon^2 l^{-3})$。若 $l\gg R$，将已换过的读数乘 $W$，在零场取翻号偶部并居中，二次范数至多 $C\varepsilon^2$，再传到小比例 $l$ 壁，额外得 $(R/l)^b$。所以
$$
       |\mu_h(S_L\mathcal N_L)|\lesssim R^3\varepsilon^2\log(2R).
$$
这些乘积和在固定 $R$ 均绝对可和，均值乘积也有同样上盖，因 $\sum_x|\mu_hF(x)|\lesssim1$。结合 (5) 与[二次变形 (2)–(3)](squaremotionpressure.md)得 (1)，因为 $R^3\varepsilon^2=O(R^{2d-3})$ 有严格余幂。这里先将 (5) 与 $S_L$ 方差之差合并后才取极限。

## 5　对单调性问题的含义

以 (1) 第二行的极限记 $A_R^{\rm lin}(f)$。由[二次变形 (8)–(9)](squaremotionpressure.md)，存在任意弱的非负固定窗，使
$$
   \int_{u_0}^v A_{e^u}^{\rm lin}(f)\,du=O(1),\qquad
   \int_{u_0}^v Z A_{e^u}^{\rm lin}(f)\,du=-c_f v+o(v),\qquad c_f>0 .
$$
故若能证明该特定模板的方差差最终单侧，即可排除简单周期。对任意偶扰动的方差序则有一个实质障碍。单独使用 (4)，去掉 $S_L$，并将 $K$ 换成 $\pm U$，$U$ 为[格压第 4 节](periodflowpressure.md)的格磁单位校正。由 (5)，相应的方差差极限为
$$
                         \mp D H[f]+O(R^{-\rho}),
$$
这里 $D H[f]$ 指在背景 $f$ 下沿 $f$ 的导数。对任一非负非零固定窗它一致正离零，而这两种噪声的一次响应都趋于零。可见即使局部扰动在一次没有宏观作用，真实的二次方差方向仍能取两种符号。还须利用所选 $F$ 的应力身份与指定的二次接触，无法直接推广[线性磁探针的矩阵场序](matrixghs.md)到所有偶读数。

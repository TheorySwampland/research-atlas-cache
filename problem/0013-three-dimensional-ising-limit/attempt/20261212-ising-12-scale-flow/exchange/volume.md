# 盘心平方根配对的正权复制

Lacia，ising-12。固定三维最近邻、单位键、精确临界、零场、无限体积自由态。沿用 02 [原格中心 (1)–(2)](../../20261211-ising-c4-02-entropy/front/center.md)，目标为 Comparator C。下文把正半定平方根与任意复制份数的混合，换成**确定整数份数**的外部记录。每个读数都在正测度下取普通平方和。读数的个数可取 $O(R^2\log^2(2+R))$，单项的复制份数仍按指数增长。未得足够的交叠下盖。

## 原格对象

盘内计数空间记 $H$，$S=\sigma_0$ 为中心自旋的对角乘法，$c$ 为盘外零层记录，边际为 $\nu$。令
$$
   v_c(a)=\sqrt{\pi(a\mid c)},\qquad
   \rho=\int |v_c\rangle\langle v_c|\,d\nu(c)=TT^*,\qquad
   q_R=\operatorname{tr}(\sqrt\rho S\sqrt\rho S),\qquad
   \Gamma_R= q_R/G(Re_0).
$$
每个 $v_c$ 是单位向量。$r=\operatorname{rank}\rho$。对整数 $1\le k\le r$，取 $k$ 份原格外记录 $C=(c_1,\ldots,c_k)$，按下式重新加权，
$$
    d\mathbb P_k(C)=
       \frac{\det G_C}{k!e_k}\prod_{i=1}^k d\nu(c_i),\qquad
    G_C=(\langle v_{c_i},v_{c_j}\rangle)_{ij},\qquad
    \det(I+s\rho)=\sum_{k=0}^r e_k s^k.
$$
令 $\Pi_C$ 为到这些向量张成空间的正交投影，$P_k=E_k\Pi_C$。$k=0$ 时取零投影。对 $B=S$ 或 $I$，两组独立取样，定义
$$
 \boxed{\quad
     L_{kl}(B)=E_{k,l}\|\Pi_C B\Pi_{C'}\|_{\rm HS}^2
                  =\operatorname{tr}(P_k B P_l B)\ge0 .
     \quad}                                                       \tag{1}
$$
这里 $G_C$ 的行列式非负，奇异组权为零。固定 $C,C'$ 时，对两组分别取正交归一基，求两组基间 $B$ 的所有矩阵元的模平方和即可。此处的正权指 Gram 行列式及平方和，未断言它们有铁磁正关联，亦未把它们的交替置换展开逐项当成正数。

## 固定份数的单调性

在 $\rho$ 的任意本征基写本征值为 $\lambda_i$，零谱保留。$e_j^{(i)}$ 表除去第 $i$ 项后的同阶基本对称多项式。则
$$
  (P_k)_{ij}=\delta_{ij}\frac{\lambda_i e_{k-1}^{(i)}}{e_k},
   \qquad 0=P_0\le P_1\le\cdots\le P_r\le I,\qquad
                      \operatorname{tr}P_k=k.                      \tag{2}
$$
为核实归一化，对任意 $M>0$ 将 $v_c$ 替换成 $M^{1/2}v_c$。$k$ 列合成矩阵记 $U$。展开 Gram 行列式为所有 $k$ 行子式的平方和，独立积分后每项是对应 $M^{1/2}\rho M^{1/2}$ 主子式的 $k!$ 倍，因为两个行列式按两份置换展开，只剩相对置换。于是
$$
 \sum_{k\ge0}\frac{s^k}{k!}
       \int\det(U^*MU)\,d\nu^{\otimes k}
                     =\det(I+s\rho M) .
$$
$M=I$ 给归一化。在 $M=I$ 沿任意实对称矩阵 $D$ 求导，左侧的导数用
$\det G_C\,\operatorname{tr}(\Pi_C D)$，秩不足时导数也为零。右侧除以 $\det(I+s\rho)$ 后为 $\operatorname{tr}[s\rho(I+s\rho)^{-1}D]$。比较各阶系数得 (2)。

非负数的基本对称多项式关于阶数对数凹。直接从序列 $(1)$ 开始，每次用 $b_j=a_j+\lambda a_{j-1}$，则
$$
 b_j^2-b_{j-1}b_{j+1}
 =(a_j^2-a_{j-1}a_{j+1})
 +\lambda(a_j a_{j-1}-a_{j-2}a_{j+1})
 +\lambda^2(a_{j-1}^2-a_{j-2}a_j)\ge0 ,
$$
无内零，端外取零。将 (2) 分母写成 $e_k^{(i)}+\lambda_i e_{k-1}^{(i)}$ 即得单调性。对固定 $k$，$p_i=(P_k)_{ii}$ 还按 $\lambda_i$ 递增，因 $e_k(p_i-p_j)=(\lambda_i-\lambda_j)e_{k-1}^{(i,j)}$。写 $p'_i=(P_l)_{ii}$，$S$ 的本征基矩阵元记 $S_{ij}$，有
$$
       L_{kl}(I)-L_{kl}(S)
       =\tfrac12\sum_{ij}|S_{ij}|^2 (p_i-p_j)(p'_i-p'_j)\ge0 .
$$
其中用 $S$ 是实对称正交矩阵。因此 $k,l>0$ 时 $0\le L_{kl}(S)/L_{kl}(I)\le1$。

## 直接取整

置 $K_t=\rho/(\rho+tI)$，$t>0$。取独立 Bernoulli 变量，成功概率分别为 $\lambda_i/(t+\lambda_i)$，和记为 $N_t$。令 $k(t)=\lfloor\operatorname{tr} K_t\rfloor$。由生成函数或上节导数，
$$
    \Pr(N_t=k)=\frac{e_k t^{-k}}{\det(I+\rho/t)},\qquad
                       K_t=E P_{N_t}.
$$
取整的**绝对**误差满足
$$
     \boxed{\qquad
       \sqrt t\,\|K_t-P_{k(t)}\|_{\rm HS}
                           \le 2t^{1/4}\quad(0<t\le1).
          \qquad}                                                 \tag{3}
$$
确实 (2) 给 $\|P_n-P_k\|_{\rm HS}^2\le |n-k|$。而 $\operatorname{Var}(N_t)\le E N_t=\operatorname{tr}K_t\le1/t$，故二次误差至多 $E|N_t-k(t)|\le t^{-1/2}+1$。这里没有对单个 $P_k$ 的谱隙作任何假设。

## 指数带内的稀疏求积

采用[盘缘 (1)](rim.md) 及[全阶周长 (1)](../area.md)的候选输入，取常数 $\kappa>0,C>0$，使
$$
     \|\rho\|\le e^{-\kappa R},\qquad
     \operatorname{tr}\sqrt\rho\le e^{CR}.
$$
固定 $D>2C+\kappa$。任取 $0<h\le1$，可随 $R$ 变化。取
$$
     t_j=e^{-jh},\qquad
     J=\{j\in\mathbb Z:e^{-DR}\le t_j\le e^{-\kappa R/2}\},
       \qquad k_j=k(t_j),\qquad w_j=\frac{h}{\pi}\sqrt{t_j}.
$$
只需 $O(R/h)$ 个阶数。由 $1/(t+\|\rho\|)\le\operatorname{tr}K_t\le1/t$，每个 $k_j$ 在 $\tfrac12 e^{\kappa R/2}-1$ 与 $e^{DR}$ 之间。它可由 $\det(I+s\rho)$ 的对数导数确定。写
$$
   Z_R(B)=\sum_{j,l\in J}w_jw_l L_{k_j k_l}(B),\qquad
   \epsilon_h=4\frac{e^{-2\pi^2/h}}{1-e^{-2\pi^2/h}} .
$$
有共同 $b>0$，使对 $B=S,I$ 和 $Q(B)=\operatorname{tr}(\sqrt\rho B\sqrt\rho B)$，
$$
   \boxed{\quad
        (1-\epsilon_h)^2 Q(B)-O(e^{-bR})
           \le Z_R(B)\le
        (1+\epsilon_h)^2 Q(B)+O(e^{-bR}) .
         \quad}                                                   \tag{4}
$$
此处网格误差是相对误差，截断与取整误差是绝对误差。

先在所有 $j\in\mathbb Z$ 上求 $H_h=\sum_j w_j K_{t_j}$。对本征值 $x>0$，所得标量除以 $\sqrt x$ 恰为
$$
     \frac{h}{2\pi}\sum_{j\in\mathbb Z}
                       \operatorname{sech}\frac{jh+\log x}{2}.
$$
这是 $u=\log x$ 的周期函数，第 $n$ 个 Fourier 系数为 $1/\cosh(2\pi^2 n/h)$。将各区间拼成整轴，使用
$\int_{\mathbb R}e^{-i\xi y}/\cosh y\,dy=\pi/\cosh(\pi\xi/2)$ 即得，后式由上移 $i\pi$ 只过极点 $i\pi/2$。绝对求和得 $1\pm\epsilon_h$ 的界。零点两侧同为零。故
$(1-\epsilon_h)\sqrt\rho\le H_h\le(1+\epsilon_h)\sqrt\rho$。对 $A,B_0\ge0$，$\operatorname{tr}(A B B_0 B)$ 对两个正算子分别非降，得到两次相对因子。

再看两端绝对误差。$t_j>e^{-\kappa R/2}$ 的部分用
$\|K_{t_j}\|_{\rm HS}\le\|\rho\|_{\rm HS}/t_j\le e^{-\kappa R/2}/t_j$，求和得 Hilbert–Schmidt 范数至多 $C' e^{-\kappa R/4}$。$t_j<e^{-DR}$ 的部分算子范数至多 $C'e^{-DR/2}$，迹至多 $(1+\epsilon_h)e^{CR}$，故 Hilbert–Schmidt 范数至多 $C'e^{-(D/4-C/2)R}$。在保留的带内用 (3)，带权误差之和至多 $C'e^{-\kappa R/8}$。三处几何级数对 $h\le1$ 一致，因 $h/(1-e^{-a h})$ 对每个固定 $a>0$ 一致有界。最后 $\sum_{j\in J} w_j P_{k_j}$ 与 $H_h$ 的 Hilbert–Schmidt 范数都一致有界，夹住 $B$ 的迹误差用 Cauchy 即得 (4)。

## 可检验的下盖

取 $h=1/\log(2+R)$。在本题[共同滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的输入下，$G(Re_0)^{-1}$ 至多按幂增长。由 (4) 和 $Q(I)=1$ 得
$$
     \boxed{\qquad
       \liminf_R\Gamma_R\ge1
         \quad\Longleftrightarrow\quad
          \liminf_R\frac{Z_R(S)}{G(Re_0) Z_R(I)}\ge1 .
           \qquad}                                               \tag{5}
$$
右侧分子与 $Z_R(I)$ 的比值是各个 $L_{k_j k_l}(S)/L_{k_j k_l}(I)$ 的正加权平均。若只用固定 $h$，(4) 允许先取 $R$ 的下极限后再令 $h\downarrow0$。式 (5) 对给定的网格只涉及确定份数的复制对，未要求每一对都满足同一下盖。所有阶数取严密指数带，共用题定原格与同一 $\rho$。

**核验范围。** (1)–(3) 是任意有限行实核的恒等式与不等式。(4)–(5) 还要用到上述谱端与二点原格输入。正的平方与行列式权没有给出 (5) 右端的符号。复制份数很大，亦未把它作为数值算法。

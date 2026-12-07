# 磁性割点的绕路与两条远磁臂的避让率

取[四奇键读数](four-odd-bond-balance.md)的原格、原系数与两枚正磁窗。对每个锚点 $X$，设
$$
 F_X(b)=(b_{X-q,X}-b_{X,X+q})\mathbf1_{\ell_X=3},
 \qquad \Delta_X=(\mathbb E^{yz}-\mathbb E^\varnothing)F_X.
$$
下文证明两个不同尺度的估计。已留的短轴向奇键串即使极短，只要两条磁臂在三维空间有足够多互不共边的绕路，对整个半空间读数的绝对贡献就可截到 $O_N(R^{-N})$。在缓冲区域，原响应的绝对值还受到两条独立磁臂在挖去一个格点后的真实避让率控制。对于缓慢增长的洞，两个远磁端在洞外仍以趋于一的概率相连。

## 给定无色并图后的实际插入

先在有限自由盒取独立电流 $n_1,n_2$，源分别为 $yz$ 和空集。以 $H$ 表示两流全部正重数边之并，奇偶记为 $b^{(1)},b^{(2)}$。定义
$$
 a_X(H)=\mathbb E^{yz,\varnothing}
             [F_X(b^{(1)})-F_X(b^{(2)})\mid H].
$$
这个条件期望确实只读边支撑。先固定总重数，合法第一色奇偶子图在其仿射圈空间上均匀，第二色边缘也在无源圈空间上均匀。当 $X\notin\{y,z\}$ 时有
$$
 |a_X(H)|\le2\mathbf1_{\{X\in M,\ y\not\leftrightarrow z\ {\rm in}\ H-X\}},
                                                               \tag{1}
$$
其中 $M$ 是磁性分量。如果 $H-X$ 仍有两根之间的路径，沿这条路径换色不会改动 $X$ 的星记录。如果 $X\notin M$，同一理由成立。故 $\Delta_X=\mathbb E^{yz,\varnothing}a_X(H)$。在磁端 $X=y,z$，有源偶奇约束使 $F_X$ 逐图为零，真空期望在无限自由态因反射为零。完整读数可先省去这些端点，再用 (1)。局部热力学耗尽及平面求和次序沿用[半空间四次式 (3)–(4)](quartic-odd-edge.md)。

## 奇偶图以外的独立补边

给定两流各自的奇偶，令 $H_0$ 为两色奇边之并。所有 $H_0$ 边都在 $H$ 中。其余每条边上，两份电流分别为条件偶数的独立 Poisson 变量，每份取零的概率是 $\operatorname{sech}\beta_c$。因此 $H$ 可由 $H_0$ 对其余边独立以 $p_s=\tanh^2\beta_c$ 的概率补入得到。此处描述的是原两流的条件律。

$H_0$ 本身已把 $y,z$ 连起。$X$ 若在 $H_0$ 中不是分源割点，在 $H$ 中也不能是。否则以 $C_y,C_z$ 表示 $H_0-X$ 中两个磁端的分量，先在奇偶图上选择若干避开 $X$ 的有限路径，每条由 $C_y$ 通往 $C_z$。只要求这些路径所需补入的边集互不相交。设第 $j$ 条需新开 $s_j$ 根边。给定奇偶，各路成功开通的事件独立，概率为 $p_s^{s_j}$。令 $\Xi_X$ 为所有这种有限路径族的 $\sum_j p_s^{s_j}$ 的上确界。则
$$
 \mathbb P^{yz,\varnothing}(X\text{ 在 }H\text{ 中分源}\mid b^{(1)},b^{(2)})
 \le \inf_{\text{路径族}}\prod_j(1-p_s^{s_j})\le e^{-\Xi_X}.        \tag{2}
$$
此式也可先只对一组给定的可测选路使用。特别地，$k$ 条边不交且至多长 $h$ 的绕路给 $\Xi_X\ge k p_s^h$。一格邻接算一根补边，已经在奇偶图里的长段不增加 $s_j$。

对 $\mathcal W_R^+$ 的条件插入 $a_X(H)$，截去 $\Xi_X\ge (N+5)\log(2+R+\|X\|_\infty)$ 的割点。原磁窗混合权为 $\mu_R=A_R^{-2}g(ay)f(az)G(y,z)$，其总质量 $O(1)$。由 (1)–(2)，整个无界半空间被截项的绝对值之和至多
$$
 2R\sum_{y,z}\mu_R(y,z)
    \sum_{X\in\mathbb Z^3}(2+R+\|X\|_\infty)^{-N-5}
 =O_N(R^{-N}).                                                    \tag{3}
$$
同一估计覆盖紧支有界权。在有限盒可只允许盒内绕路，以上各界一致于盒。对每个固定空间截断，先将有限盒取得足够大以逼近原星期望，然后用同一个误差预算取平面耗尽。于是无需假设无限格单个割点事件的概率等于有限盒概率之极限。(3) 筛的是已经对颜色取过条件期望的 $a_X(H)$。直接在未平均的 $F_X(b^{(1)})-F_X(b^{(2)})$ 上筛选会改变颜色抵消。保留项可用原双电流计算。

## 独立发自同一点的两臂

用开关引理在 $X$ 和一个磁根之间换源。对任意只读无色支撑的非负量 $J$，
$$
 G(y,z)\mathbb E^{yz,\varnothing}[\mathbf1_{\{X\in M\}} J(H)]
 =G(X,y)G(X,z)\mathbb E^{Xy,Xz}J(H).
$$
右边的两份电流彼此独立，各从 $X$ 走向一枚远磁根。特别有
$$
 G(y,z)\mathbb E^{yz,\varnothing}|a_X(H)|
 \le 2G(X,y)G(X,z)
       \mathbb P^{Xy,Xz}(y\not\leftrightarrow z\ {\rm in}\ H-X).   \tag{4}
$$
在右边也可先固定两流奇偶，再按 (2) 控制割点。这样两条原二点线和它们各自携带的路径权均保留。

更一般，令 $S=B_b(X)$ 为半径 $b$ 的 $\ell^\infty$ 格立方体，$y,z$ 都在其外。设 $\epsilon(L)$ 是两枚**相邻**近根分别连到距离至少 $L$ 的两个远根时，两份独立电流的并图中近根不连通的概率上确界。则若两远根离 $X$ 至少 $L>b+1$，有
$$
 \mathbb P^{Xy,Xz}(y\not\leftrightarrow z\ {\rm in}\ H-S)
       \le C_\beta e^{C_\beta(b+1)^2}\epsilon(L-b-1).               \tag{5}
$$
这条比较由有限割直接得到。若删去 $S$ 使 $y,z$ 不通，则取 $H-S$ 中含 $y$ 的分量 $D$，它在 $H$ 中的整个割 $\delta_HD$ 位于洞的边界键 $\mathscr E=\partial_E S$。故必有某个 $A\subseteq\mathscr E$，使 $A\cap H$ 本身为分源割。在源为 $yz,\varnothing$ 的两色分配中，$\prod_{e\in A}(-1)^{b_e}$ 的两色条件期望之差，在这个事件上为 $-2$，在其余情形为零。这是圈空间与割空间的正交性。[同一无色图上的字符计算](magnetic-articulation.md)

该字符的协方差可直接在普通 FK 模型中上界。设 $p=1-e^{-2\beta_c}$，$\omega_e\in\{0,1\}$ 为 FK 占据，令 $\Gamma_e=e^{2\beta_c}$ 于闭边，$\Gamma_e=-1$ 于开边。单边换源对应 $\lambda_e=t+(t^{-1}-t)b_e$。写 $(-1)^{b_e}=(t^{-1}+t-2\lambda_e)/(t^{-1}-t)$，在乘积中把 $\lambda_e$ 对应的键自旋换成 $2\omega_e/p-1$ 即得 $\Gamma_e$。给定自旋，FK 键独立，所以不同边的乘积也保持这份对应。给定 FK 图，两磁自旋积的期望为 $\mathbf1_{y\leftrightarrow z}$。由此
$$
 2G(y,z)\mathbb P^{yz,\varnothing}(A\cap H\text{ 为分源割})
  =-\operatorname{Cov}_{\rm FK}\!\left(
      \prod_{e\in A}\Gamma_e,\,\mathbf1_{y\leftrightarrow z}\right).
$$
设 $v=(1+e^{2\beta_c})e^{2\beta_c(|A|-1)}$。$\sum_{e\in A}v\omega_e\pm\prod_{e\in A}\Gamma_e$ 均为递增函数。FK 正关联和单边协方差恒等式给该概率乘 $G(y,z)$ 的上界为 $(p v/4)\sum_{uv\in A}\operatorname{Cov}(\sigma_u\sigma_v,\sigma_y\sigma_z)$。对所有 $A$ 作并集上界，得到
$$
 G(y,z)\mathbb P^{yz,\varnothing}(S\text{ 分源})
 \le \tfrac p4 (1+e^{2\beta_c})^{|\mathscr E|}
          \sum_{uv\in\mathscr E}\operatorname{Cov}(\sigma_u\sigma_v,\sigma_y\sigma_z).
$$
每份键协方差由两种交叉二点配对分别乘对应的近根避让率给出。使用 (4) 前的换源式，再以 GKS 沿至多 $3b+1$ 键的路径将 $u,v$ 移至 $X$，每条二点线至多花 $t^{-3b-1}$。因 $|\mathscr E|=6(2b+1)^2$，即得 (5)。对固定端点，这里还可把分源事件本身传到无限体积。临界无源双电流的并图几乎处处没有无限分量。确实，Aizenman、Duminil-Copin 与 Sidoravicius 的定理 2.5 及式 (3.5) 将其渗流概率用零边界态的长程有序参数上盖，三维临界该数为零。他们使用正边界态与自由态各一份，在此临界点 Gibbs 态唯一，两种无源电流局部律亦相同（局部奇偶由有限换源自旋矩确定，给定奇偶后重数独立）。对每份有限源电流，沿一条固定有限路径翻转奇偶可从无源奇偶律得到它，测度的变化是有界的局部权。再用上文的同一批独立补边，有源并图与无源并图至多差有限条边，故各固定近、远根的分量仍几乎处处有限。对这样的构形，检验 $H-S$ 中的连通性只须查看含根有限分量及其紧邻外边界。因此有限盒局部耗尽也给这些事件的概率收敛。近根避让率在固定端点时还可直接由四点开关式取极限。[双电流与长程有序参数](https://arxiv.org/pdf/1311.1937)

采用此前注明来源的[固定近根输入 $\epsilon(L)\to0$](fixed-root-cancellation.md)，可取某个趋于无穷的 $b(L)=o(L)$，使 (5) 一致趋于零。例如取 $b+1\le L/3$ 并让 $C_\beta(b+1)^2\le \tfrac12|\log\epsilon(\lfloor L/2\rfloor)|$，对 $b$ 的增长再加一个 $\sqrt L$ 上限即可。于是两条共同近根的独立远臂，在挖去一个缓慢增长的立方体后，远磁端仍以趋于一的概率在外部相通。这里的近根输入是 Ising cache 已记录的结果。

在与两源均有固定宏观缓冲的紧致区域 $\Omega$，(4)–(5) 的 $b=0$ 情形给绝对磁性割点质量上界
$$
 R\sum_{X\in R\Omega}\sum_{y,z}\mu_R(y,z)
       \mathbb E^{yz,\varnothing}|a_X(H)|
     \le C_\Omega R\chi_R\,\epsilon(c_\Omega R).                    \tag{6}
$$
这是对取向相加以前的非负总量的界。因 $\#(R\Omega)=O(R^3)$ 且每条涂抹过的二点线为 $O(\chi_R/A_R)$，(6) 直接从 (4) 求和。因此能留下有向体贡献的割点，其两条原磁臂在洞外没有成功接通，可用的独立补边绕路总权也不超过 (3) 的对数界。目前 $\epsilon$ 的定性衰减不能支付 (6) 中的 $R\chi_R$，而保留割点的朝向还会相消。完整 Ward 匹配仍需要这个有符号强度。

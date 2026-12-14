# 全部有限能量磁投影的虚轴衰减

## 1　结论

设 $Z_X(f)=E e^{X(f)}$，$P_X=\log Z_X$ 在实轴取值。用[分盒稿](cellcost.md)、[全局增长律](actioncost.md)的候选前提。下文省略下标 $X$，所有常数统一于实际切线。令 $p_-=3/(3-\alpha)>1$。有绝对 $c>0$ 使全部实 $f\in H$ 满足
$$
  \boxed{\quad |Z(i f)|\le e^{-cP(f)}
       \le \exp\{-c'\min(\|f\|_H^2,\|f\|_H^{p_-})\} .\quad}          \tag{1}
$$
**范数中保留全部符号。** 更一般，对任意实 $h,f\in H$ 以及 $0<\theta<1$，
$$
  \boxed{\quad
       |Z(h+i f)|\le
       \exp\{\theta P(h/\theta)-c(1-\theta)P(f)\} .\quad}          \tag{2}
$$
这给出任意有限个线性无关磁读数的联合密度向整个复空间的解析延拓。任意固定实有限能量倾斜也成立。这里允许 $Z$ 有零点，不能由 (1) 推出整平面对数解析。以下均为纸面候选。

关键是对**源**本身选择网格。网格上的总二次量既要足以吸收整个实压力，又要在每个局部都小到虚指数尚能用四次余项。只按空间体积等分没有后一保证。

## 2　一个盒能消去多少模长

记 $N_Q=N_Q(f)$ 如[分盒稿第 1 节](cellcost.md)。先在实现格列上取 $f$ 为固定实光滑紧支源，$Z_a=X_a(f)$，$a$ 为格距。设有限组轴平行盒 $Q_i$ 满足 $8Q_i$ 闭包互离。对任意只读这些大盒外部的 $|U_a|\le1$，有
$$
 \limsup_{a\to0}|E[U_a e^{iZ_a}]|
    \le\exp\left[-c\sum_i N_{Q_i}^2+C\sum_i N_{4Q_i}^4\right].    \tag{3}
$$

给定所有 $2Q_i$ 外。每盒虚特征的模 $b_i\le1$ 只依赖邻接外壁。令 $D'_i$ 为[分盒稿第 6 节](cellcost.md)的盒内双样本差。用
$1-b_i\ge (1-b_i^2)/2$，$b_i^2=E[\cos D'_i\mid (2Q_i)^c]$，得到
$$
      E(1-b_i)\ge \tfrac14 E(D'_i)^2-\tfrac1{48}E(D'_i)^4 .
$$
二次项下极限至少 $cN_{Q_i}^2$，由该稿 (8)。四次项上极限至多 $C N_{4Q_i}^4$，因为给整份源乘光滑截断，在 $2Q_i$ 保持一且支在 $4Q_i$，不改变差。用无条件次高斯和分盒稿 (3)，两份整样本边际相同即可。这里没有断言固定外壁对有号读数给统一四次上盖。

给定全部 $8Q_i$ 外，$b_i$ 条件独立。且每个 $b_i$ 只读大盒内有固定缓冲的一张壁，其条件律至少为无条件律的固定正倍，由[全阶分裂第 3 节](criticalsplit.md)所用的相对混合与交叉比上盖，也可交换两张外表得下盖。因此
$E[b_i\mid (8Q_i)^c]\le1-c E(1-b_i)$。
在第一轮条件后取绝对值得 $E\prod b_i$ 的上盖，再用第二轮条件即证 (3)。上述操作在有限表上做完才取极限。对连续场外部的柱函数传递 (3)，由有界逼近也适用于联合外部资料的所有模至多一的函数。

## 3　为源选择分盒

固定足够小的绝对常数 $\epsilon$。先设 $\|f\|_H>\epsilon$。以 $B(x,l)$ 表最大范数球，定义
$$
      1000\rho(x)=\inf\{l:N_{B(x,l)}(f)>\epsilon\}.
$$
$\rho$ 有正下界。对光滑 $f$ 这来自小球内的二点积分，对一般 $H$ 由逼近及 $N_Q\le\|f\|_H$ 传递。$N_{B(x,l)}$ 随半径连续。事实上从内逼近由测试定义，从外逼近将单位能量测试以趋于一的倍率向内缩放。其范数至多 $1+o(1)$，由 $|\nabla\log W(p)|\le C/|p|$ 和 Fourier 换元；对偶源缩放在 $H$ 强连续，故配对误差一致小。于是上述球有 $N=\epsilon$。半径有限，$\rho$ 是 $1/1000$-Lipschitz。

按[作用量稿第 3 节](actioncost.md)的极大不交小球方法，取 $Q_i=B(x_i,\rho_i)$ 及从属分解 $\chi_i$，使 $8Q_i$ 可用固定 $k$ 色分开，交叠的大胞半径一致可比。令
$$
          a_i=N_{Q_i},\qquad d_i=N_{4Q_i},\qquad S=\sum_i a_i^2.
$$
$d_i\le\epsilon$，且
$$
      d_i^2\le C\sum_{j:Q_j\cap4Q_i\ne\varnothing} a_j^2.            \tag{4}
$$
确实将 $4Q_i$ 内单位能量测试乘 $\chi_j$，用[局部乘法 (3)](cellcost.md)，每份代价有界，只有有界个相交盒。反向计数同样有界。另外 $S\lesssim\|f\|_H^2$。对每一颜色，取近取等测试 $m_i$，能量一、支在 $Q_i$，用 $\sum a_i m_i$ 作试验。由于支撑不交，[分盒稿 (2)](cellcost.md)给总能量至多 $C\sum a_i^2$（每对点最多看到两项），先对有限表作即可。

对每种颜色用 (3) 再对对数平均，(4) 使四次和至多 $C\epsilon^2 S$。取 $\epsilon$ 小，得
$$
                       |Z(i f)|\le e^{-c S}.                        \tag{5}
$$
可先用有限组，再增加至全部。对 $f\in H$ 固定所选网格再用光滑源逼近，因每个有限表的 $N_Q$ 对 $H$ 连续，(3) 和上述推导仍成立。若 $\|f\|_H\le\epsilon$，直接用零场对称、二次与四次矩即得 (1)。

## 4　为什么总二次量不漏掉实压力

取半径 $1000\rho(x)$ 的阈值球族，按[作用量稿第 4 节](actioncost.md)从小到大两倍近似贪心，留下不交球及中心集 $F$。个数 $n$ 有限，因任意有限个都可选单位能量光滑内测试，各自同 $f$ 配对至少 $\epsilon/2$。把它们相加，总能量至多 $Cn$，故 $n\le C\epsilon^{-2}\|f\|_H^2$，算法必停。$d(x,F)\le C\rho(x)$。

对任意光滑紧支磁化 $m$，由 (4) 型的局部乘积估计及[作用量稿 (6)](actioncost.md)的有限点加权不等式，
$$
 \begin{split}
    \sum_i\mathcal E(\chi_i m)
      &\le C\left[\mathcal E(m)+\int |m(x)|^2/V(\rho(x))\,dx\right]\\
      &\le C\left[\mathcal E(m)+\int\Phi(|m|)+n\right],\\
    |\langle f,m\rangle|
      &\le C\sqrt S\left[\mathcal E(m)+\int\Phi(|m|)+n\right]^{1/2}.
 \end{split}                                                       \tag{6}
$$
先把 $m$ 取为上述阈值球内测试之和。由不交及[作用量稿 (8)](actioncost.md)，$\int\Phi(|m|)\le Cn$。于是 $n\lesssim_\epsilon S$。再在 (6) 取一般测试，配方并用有效作用下盖，得到
$$
       \langle f,m\rangle\le\Gamma(m)+C_\epsilon S .
$$
取上确界，$P(f)\le C_\epsilon S$。反向 $P(f)\gtrsim S$ 也由[分盒稿 (1)](cellcost.md)分颜色得到。结合 (5) 即得 (1)。这说明一个根据内区方差对偶选择的网格同时计算实轴增长量级和虚轴抵消的下限。

## 5　任意实倾斜与密度

在带 $0\le\Re z\le1$ 取 $Z(zh/\theta+i f)$。整带有界，右边界的对数模至多 $P(h/\theta)$。左边界至多 $-cP(f+yh/\theta)$，$y=\Im z$。用条带的调和测度在 $\theta$ 估计，左边权重为 $1-\theta$ 且关于 $y$ 对称，归一后 Jensen 给 $P(f)$ 的下盖。右边权重为 $\theta$，得到 (2)。可先将对数模从下截断再取极限，边界积分的二次增长由指数尾控制。

对 $d$ 份方差正交单位源 $f_j$，取实向量 $\xi$。用 $\sum \xi_j f_j$ 代 $f$，(2) 在任一固定 $h$ 下给出可乘任意 $e^{A|\xi|}$ 的 Fourier 可积上界。故联合读数有整解析密度。取 $\theta=1/2$ 和极坐标积分，还对整个 $z\in\mathbb C^d$ 给出
$$
           |p_h(z)|\le C_d
                \exp\big(P(2h)/2-P(h)+C|\Im z|^{3/\alpha}\big) .
$$
这里 $p_h$ 专指倾斜后的概率密度。取 $h$ 为这 $d$ 个源的实线性组合，指数倾斜再优化，在实轴得
$$
      p_0(x)\le C_d\exp\{-\tfrac12
            \sup_t(t\cdot x-P(\textstyle\sum t_j f_j))\}.
$$
指数中的量即 $\Gamma$ 在 $\langle f_j,m\rangle=x_j$ 下的极小值，因有限维压力超线性，最优 $t$ 产生的真实磁化取等。严格正性和给定外部后的结论见[局部密度](conditionaldensity.md)。

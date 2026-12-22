# 具有热玻色激发的 singlet 分块下界

令 $S_-(x)$ 和 $P_-(\beta)$ 为[有序判据](ordered-quotient.md)中的全整数秩下包络。这里得到实际物理对象的改进下界

$$
\begin{aligned}
 \liminf_{x\downarrow0} x^{-3/4} S_-(x)&\ge B,\qquad
 B=\frac{121}{20}\left(\frac4{27}\right)^{3/4},\\
 \liminf_{\beta\to\infty}\beta^3 P_-(\beta)&\ge
       \frac{27 B^4}{256}.
\end{aligned}
\tag{1}
$$

该证明使用[旧稿的精确分块坐标](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/multi-block-entropy.md)及[相关块的界面估计 (18)–(26)](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/correlated-block-entropy.md)，这两项在原单元有内部复核，未在此重证其几何部分。旧的相关块系数为 $s_F(337/50)^{-3/4}$，其中 $s_F\le8\log2-1$，故 (1) 严格改进该系数。新输入是典型占据数投影后的混合块、其算符范数控制及一个同时控制四次能和熵的显式不等式。算符范数控制使熵估计能用于累计计数。幂次仍不足以确定题卡的低温律。

## 内部热态

固定 $0<q<1,\omega>0$。在内部秩 $n$ 的原相对空间上，$\mathcal N$ 是频率 $\omega$、振子质量参数 $n$ 的九种玻色子总占据数。保留整个费米空间，将 $q^{\mathcal N}$ 投影至完整 singlet 并除以迹 $D_n(q)$，得 $\rho_n$。$q$ 是试探变分参数，和外部物理温度没有相等关系。记
$$
 d(q)=\lim_n n^{-2}\log D_n(q),\qquad
 a(q)=\frac{d}{d\log q}d(q),\qquad c=1+2a(q)/9.
$$
先取 $\log q$ 的可微点。这个选择可以任意接近 $q=3/10$。理由是 $\log D_n$ 对 $\log q$ 凸，有限的逐点极限仍凸。

这里复用[参考态极限 (4)–(8)](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/cutoff-rank-comparison.md)和[精确 Mehler 公式 (2)–(8)](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/gibbs-trial.md)。为明确所用假设和归一化，
$$
\begin{aligned}
 D_n(q)&=\int_{U(n)}
 \frac{\det(1+\operatorname{Ad}g)^8}{\det(1-q\operatorname{Ad}g)^9}\,dg,\\
 d(q)&=\max_{\mu\in\mathcal P(\mathbb T)}
 \iint [\log|1-e^{i\theta}|+8\log|1+e^{i\theta}|
             -9\log|1-qe^{i\theta}|]\,d\mu(u)d\mu(v),\quad\theta=u-v .
\end{aligned}
\tag{2}
$$
$\operatorname{Ad}$ 只作用在无迹矩阵上。第一式由对称与外代数的特征标直接相乘，根成共轭对，所以权非负。第二式的上界可把核从下截断，在 Weyl 积分中包括对角线再用紧性。下界对有界光滑概率密度用乘积测度 Jensen，熵损失为 $O(n)$。有限对数能的测度可用 Poisson 卷积逼近，依次对 $1-e^{i\theta}$ 和 $1+e^{i\theta}$ 的对数奇异性用 $|1-r e^{i\theta}|^2\ge r|1-e^{i\theta}|^2$ 及平移后的同式支配。故 (2) 对各固定 $q<1$ 成立。极限可微时 $n^{-2}\operatorname{Tr}\rho_n\mathcal N\to a(q)$。

## 角分布和能量

在 (2) 第一式的归一化权下取期望 $\mathbb E_q$。对 $g$ 的特征角 $\theta_i$ 置
$$
 k_{ij}=\frac{1-q^2}{|1-q e^{i(\theta_i-\theta_j)}|^2},\quad
 K=\frac{1+q}{1-q},\quad
 v_i=n^{-1}\sum_j k_{ij},\quad \bar v=n^{-1}\sum_i v_i .
$$
在固定 $g$ 下，九个矩阵的归一化扭曲位置积分为独立中心高斯，颜色协方差为
$$
\mathbb E_g (X_{ij}X_{kl})=(2n\omega)^{-1}
 \big(k_{ij}\delta_{il}\delta_{jk}-(K/n)\delta_{ij}\delta_{kl}\big).
$$
这里是试探态位置边缘的分解，无需声称真实相互作用热路径权为正。振子四分之一周期对称和上式给
$$
 n^{-2}\langle T\rangle\to(9\omega/4)c,\quad
 \langle m^2 W\rangle=(m^2/\omega^2)\langle T\rangle,\quad
 \mathbb E_q\bar v\to c .
$$
具体地，$\langle T\rangle=\frac\omega2(\langle\mathcal N\rangle+9(n^2-1)/2)=\frac{9\omega}4(n^2\mathbb E_q\bar v-K)$。Yukawa 项因玻色反演而均值为零。两次 Wick 收缩给
$$
 n^{-2}\langle V\rangle
 =\frac9{\omega^2}\left(\mathbb E_q\,\frac1n\sum_i v_i^2-K^2/n^2\right).
$$

新的估计只用 Fourier 展开和 Cauchy–Schwarz。在 $\mu_l=n^{-1}\sum_j e^{il\theta_j}$ 的记号下，
$$
 \bar v-1=2\sum_{l\ge1}q^l|\mu_l|^2,\qquad
 (v_i-1)^2\le (K-1)(\bar v-1).
$$
故 $1\le c\le K$，且 $\frac1n\sum_i v_i^2\le 1+(1+K)(\bar v-1)$。置 $D=1+(1+K)(c-1)$，取 $\omega=2(D/c)^{1/3}$。由 $\frac94\omega c+9 D/\omega^2$ 的最小值，
$$
 E=\frac{27}{4}c^{2/3}D^{1/3},\qquad
 \limsup_n n^{-2}\operatorname{Tr}\rho_n H_{n,m}
   \le E+C_qm^2.
\tag{3}
$$

## 混合态的计数控制

令 $h=d(q)-a(q)\log q$。给定 $\eta>0$，投影到
$|\mathcal N/n^2-a(q)|\le\eta$ 得投影 $P_n$。以 $q e^{\pm z}$ 对 $q$ 的两个小倾斜作指数 Markov 估计，由 (2) 的可微性得 $\operatorname{Tr}\rho_n P_n\ge1-e^{-c_\eta n^2}$（可减小 $c_\eta$）。并且
$$
 \|\rho_n P_n\|_{\rm op}\le
  \exp[-n^2(h-\eta|\log q|+o(1))].
\tag{4}
$$
再以偶的、共轭不变的 $0\le\chi\le1$ 乘子截断内部 $X_1$，在 $\|X_1\|_{\rm op}\le M/2$ 取一，在 $\ge M$ 取零，梯度有固定界。可用算符范数的 Lipschitz 截断。写
$$
 \sigma_n=\frac{\chi\rho_n P_n\chi}{\operatorname{Tr}\chi\rho_n P_n\chi}.
$$
按上面的协方差，给定单位向量 $v$，$v^*X_1v$ 条件方差至多 $K/(2n\omega)$。用复单位球面 $1/4$ 网（至多 $9^{2n}$ 个点）及 Hermitian 算符范数的两倍网点估计，取固定足够大的 $M$ 得 $\langle1-\chi^2\rangle_{\rho_n}\le e^{-c n}$。因 $P_n$ 与 $\rho_n$ 对易，归一化分母为 $1-o(1)$，故 (4) 在归一化后仍成立。

这里无需假定 $\chi$ 与 $P_n$ 对易。对每个正形式 $T,V,W$，被截断后未归一化的期望至多其在 $\chi\rho_n\chi$ 上的值。$V,W$ 与 $\chi$ 对易；对 $T$，乘法法则给
$$
 \operatorname{Tr} T\chi\rho_n\chi
 \le(1+n^{-1})\langle T\rangle_{\rho_n}
    +(1+n)\|\nabla\chi\|_\infty^2/(2n).
$$
$\sigma_n$ 保持玻色反演不变，故内部 Yukawa 期望仍为零。这证明 (3) 也适用于 $\sigma_n$，并有横向二阶位置矩 $O_q(n)$ 和动能 $O_q(n^2)$。由算符范数有 $S(\sigma_n)\ge n^2(h-\eta|\log q|+o(1))$。

## 拼接和两种包络

固定有限分块 $f_i>0,\ \sum_i f_i=1$，取所有整数 $N$ 上的 $n_i\sim N f_i$ 且 $\sum n_i=N$。内部态 $\sigma_{n_i}$ 作题卡的块缩放 $X_{\rm int}=(n_i/N)^{1/3}\widetilde X$。内部哈密顿量恰为 $(n_i/N)^{1/3}H_{n_i,m/(n_i/N)^{1/3}}$。给块取第一方向上的有序中心，距离 $2R|i-j|$，$R$ 大于统一的内部支撑宽度的两倍再加常数。采用上引旧稿的相对中心波包、八个横向复矩阵交叉振子及纵向满负能费米海。在有序旗流形坐标中乘逆部分 Vandermonde 给等距嵌入。相对 $U(1)$ 特征标由反向填充配平，内部态逐向量是 singlet。

具体使用旧稿的估计如下。块内向量只需在第一方向有上述一致支撑，且其混合态平均横向位置矩为 $O(N)$、平均带系数动能为 $O(N^2)$。于是轨道动能密度为 $O_f(R^{-1})$。横向交叉振子的基态能与费米负能的主项相消，余项密度至多 $O_f((1+m^2)/R)$，混合四次势和纯交叉四次势分别为 $O_f(R^{-1})$ 和 $O_f(R^{-2})$。纵向中心的额外质量能密度为 $O_f(m^2 R^2)$。这些是对任意块向量成立后用正权平均的二次型估计，允许非等权的 $\sigma_{n_i}$。交叉项不要求内部玻色和费米独立。

因此所得全物理态 $\rho^{\rm gl}$ 仍有 (4) 的乘积算符范数上界。先取秩，再去质量，最后令固定的 $R$ 任意大和 $\eta$ 任意小。Gibbs 变分原理和对 $\rho^{\rm gl}$ 使用 Markov 不等式给
$$
 \begin{aligned}
 P_-(\beta)&\ge h\sum_i f_i^2-\beta E\sum_i f_i^{7/3},\\
 S_-(x)&\ge h\sum_i f_i^2\qquad (x>E\sum_i f_i^{7/3}).
 \end{aligned}
\tag{5}
$$
计数时对严格余量先选 $R$ 再令 $m$ 充分小，随后取所有充分大 $N$。此时低能投影上的概率有固定正下界，该概率至多为投影秩乘 $\|\rho^{\rm gl}\|_{\rm op}$。只用 von Neumann 熵下界不能完成这一步。

等分 $k$ 块给出 $(h/k,E k^{-4/3})$。对计数取 $k=\lfloor(E/x)^{3/4}\rfloor+1$；对压力在 $k\sim(4\beta E/(3h))^3$ 取整数。每次 $k$ 在秩极限前为固定数。由此 (1) 的两下界对 $B=h/E^{3/4}$ 成立。

## 显式常数

只需令可微点 $q$ 逼近 $3/10$。在 (2) 取圆周密度正比于 $(2+2\cos u)^{16}$，相对于均匀测度的归一化因子为 $\binom{32}{16}^{-1}$。Fourier 展开给
$$
 d(3/10)\ge
 \sum_{j=1}^{16}\frac{8(-1)^{j-1}-1+9(3/10)^j}{j}
 \left(\frac{\binom{32}{16-j}}{\binom{32}{16}}\right)^2
 =\frac{1148180614147661272978205637658608128851}{173596287781341433008000000000000000000}
 >\frac{661}{100}.
$$
对数核可先 Abel 正则化，密度的 Fourier 系数只有有限项。又
$$
 \tfrac92\log(10/3)>9\sum_{j=0}^{7}\frac{(7/13)^{2j+1}}{2j+1}>\frac{541}{100}.
$$
取逼近列中 $c$ 收敛的子列，因 $K\to13/7$，其极限仍记 $c\in[1,13/7]$。$d$ 连续，而 $a=(9/2)(c-1)$，所以
$$
 \lim \frac{h}{E^{3/4}}
 \ \ge\
 \left(\frac4{27}\right)^{3/4}
 \frac{661/100+(541/100)(c-1)}
 {F(c)},\qquad F(c)=c^{1/2}\left(1+\tfrac{20}7(c-1)\right)^{1/4}.
$$
$F$ 是仿射正量 $c,\ 1+(20/7)(c-1),\ 1$ 的带权几何均值，权重为 $1/2,1/4,1/4$，故凹。在 $7/4$ 处的切线给
$$
 F(c)\le (77/8)^{1/4}\left(1+\tfrac{79}{154}(c-\tfrac74)\right).
$$
对 $c=1,13/7$，均有
$$
 \left(\tfrac{661}{100}+\tfrac{541}{100}(c-1)\right)^4
 >
 \left(\tfrac{121}{20}\right)^4\tfrac{77}{8}
 \left(1+\tfrac{79}{154}(c-\tfrac74)\right)^4 .
$$
两端差分别为 $68778777593034309/1123942400000000$ 和 $79260020989011075909/2698585702400000000$。取正四次根后是两个仿射函数的比较，所以整个区间成立。由此得 (1)，无需假定参考压力恰在 $3/10$ 处可微。

## 机制的界限

(5) 的每个分块满足
$\sum f_i^2\le(\sum f_i^{7/3})^{3/4}$，由以 $f_i$ 为权的幂均值即得。若各块的熵比能量的 $3/4$ 次幂的比值有共同上界，即使允许逐块独立优化参数，同样的 Hölder 不等式也限制该组输入能推出的幂次。这里没有给出完整谱的上界，也没有从压力下界单独推断能量的下界。

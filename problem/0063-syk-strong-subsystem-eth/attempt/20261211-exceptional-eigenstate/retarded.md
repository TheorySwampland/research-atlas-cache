# 物理空间的反对易子方程和四次转移

**结论**　对 [#63](../../problem.md) 的真实四次系综，四次方向均值的零频转移有逐初态的算符范数界。它也控制极窄能窗中的任意相干叠加。证明先在物理算符范数下建立延迟反对易子方程，再用正核估计。这里保留对全部四次方向的平均，尚未得到固定局部方向的强 ETH。

## 记号和定理

在整个自旋空间写

$$
 M=\binom{N-1}3,\qquad m=\binom N4=\frac{NM}4,\qquad
 h=\frac{\sqrt N}4 H=-\frac1{2\sqrt M}\sum_{|I|=4}g_I\gamma_I ,
$$

其中 $g_I$ 是独立标准实高斯，$\gamma_I$ 按递增顺序相乘，不带相位。演化记为 $X_i(t)=e^{ith}\gamma_i e^{-ith}$，$X_I(t)$ 是对应的有序乘积，$\Gamma_I(t)=\mathrm i^{|I|(|I|-1)/2}X_I(t)$ 是 Hermitian 对合。记

$$
 C(t,s)=\frac1N\sum_{i=1}^N X_i(t)X_i(s),\qquad
 R(t,s)=\operatorname{Re} C(t,s),\qquad
 K(t,s)=\operatorname{Re}\big(C(t,s)^3\big),
$$

其中 $\operatorname{Re} B=(B+B^\ast)/2$。所有无下标范数均是物理空间或指定直和空间上的算符范数。存在绝对常数 $a,c,c_0>0$，使得以至少 $1-C_0 e^{-cN}$ 的概率，下述估计同时成立。

* 对 $0\le s\le t\le c_0\log N$，

$$
 \boxed{\quad
 \left\|\partial_t R(t,s)+\int_s^t K(t,w)R(w,s)\,dw\right\|
 \le N^{-a}.
 \quad}
 \tag{1}
$$

* 对每个 $1\le T\le c_0\log N$，

$$
 \boxed{\quad
 \left\|\frac1m\sum_{|I|=4}
       \left(\frac1T\int_0^T\Gamma_I(t)\,dt\right)^2\right\|
 \le \frac4T+N^{-a}.
 \quad}
 \tag{2}
$$

* 对 $h$ 的任意谱投影 $P=\mathbf1_{[E-b,E+b]}(h)$，$bT\le1$，

$$
 \boxed{\quad
 \left\|\frac1m\sum_{|I|=4}(P\Gamma_I P)^2\right\|
 \le \frac{C_0}T .
 \quad}
 \tag{3}
$$

这里 $\Gamma_I=\Gamma_I(0)$。取 $T=c_0\log N$，在题面 $H$ 的能量中，(3) 适用于半宽至多 $4/(\sqrt N T)$ 的所有窗口。特别地，对任一精确本征态，转移到这一尺度内邻态的四次平均概率为 $O(1/\log N)$，包括对角在内。全空间结论可限制到任一宇称块。时间区间整体平移只会酉共轭相应算符。

## 条带给出的阶数控制

使用 [diffusion.md (3)](diffusion.md) 已核对的虚时间界，原始输入为 [Cai–Zhan–Zlokapa，第 5 节](https://arxiv.org/html/2610.05953v2)。存在固定 $\rho>0$，使以至少 $1-C_0 e^{-cN}$ 的概率，全部 $\|X_i(t)\|\le2$ 对 $|\operatorname{Im}t|\le\rho$ 成立。下文常数可随 $\rho$ 改变。对任意固定 $d$ 和 $|I|=d$，$X_I(t)$ 在此条带有界于 $2^d$。

令 $\mathcal N$ 作用在 Clifford 单项式上，乘以它的阶数。若 $Y$ 只有不超过 $l$ 阶的分量，则

$$
 \|\mathcal N Y\|\le l^2\|Y\|.
 \tag{4}
$$

事实上 $\lambda^{\mathcal N}$ 在 $-1\le\lambda\le1$ 上为收缩，因它是对各 $\gamma_i$ 作独立随机符号替换的均值，每个符号的均值为 $\lambda$。每次替换保持 Clifford 关系，给出保范数的自同构。对 $\lambda^{\mathcal N}Y$ 的单位向量矩阵元在 $\lambda=1$ 用 Markov 多项式不等式即得 (4)。

取 $z=\tanh(\pi t/(4\rho))$，该条带内部映至单位圆盘。在 $z=0$ 展开

$$
 X_I(t)=\sum_{k\ge0} z^k Y_{I,k}.
 \tag{5}
$$

由 Cauchy 估计，$\|Y_{I,k}\|\le 2^d$。第 $k$ 个系数只涉及最多 $k$ 次与 $h$ 的对易。四次单项式只在奇交叠时有非零对易，每次升阶至多二。故其阶数至多 $d+2k$。由 (4) 求和，在实区间 $|t|\le T$ 上有

$$
 \|\mathcal N X_I(t)\|\le C_d e^{C_d T}.
 \tag{6}
$$

实时间上的一次导数也有固定上界，直接由条带求导可得。

对任意奇算符 $Y$，按阶分量可验证 $2\mathcal N Y=NY+\sum_j\gamma_j Y\gamma_j$，偶算符则取减号。因此

$$
 \sum_j\{Y,\gamma_j\}^\ast\{Y,\gamma_j\}
 =2\big(Y^\ast\mathcal N Y+(\mathcal N Y)^\ast Y-\mathcal N(Y^\ast Y)\big).
$$

将 (6) 用在奇数个因子的酉乘积上，再平移时间，得 $d=1,3$ 时

$$
 \left\|\sum_j\{X_I(t),X_j(s)\}^\ast\{X_I(t),X_j(s)\}\right\|
 \le C e^{CT},\qquad |t-s|\le T .
 \tag{7}
$$

## 按标号重排

在有界个均匀互异标号的平均乘积中，若每个标号恰好出现两次，允许以 $O(e^{CT}/\sqrt N)$ 的算符误差交换异标号的相邻两个因子并改号。各时间落在一个长度 $T$ 的实区间。

为证此点，固定除所交换的一个标号 $j$ 外的其余标号。新旧两式的误差为 $L_j\{X_i(t),X_j(s)\}B_j$。若交换处是 $j$ 第二次出现，则 $B_j$ 不依赖 $j$。对剩余至少 $N-O(1)$ 个可选 $j$ 作平均，按算符列的 Cauchy–Schwarz 不等式和 (7)，此平均的范数至多 $C e^{CT}/\sqrt N$。若是第一次出现，则 $L_j$ 不依赖 $j$，对伴随式同样使用 (7)，其中的二因子反对易子是自伴的。固定次重排后，去掉不同标号之间的互异条件只需 $O(1/N)$，因重复的比例至多为此量且每项范数为一。

记 $d=1,3,4$ 时的列等距映射和 Gram 核为

$$
 Y_d(t)=\binom Nd^{-1/2}(\Gamma_I(t))_{|I|=d}^{\rm col},
 \qquad D_d(t,s)=Y_d(t)^\ast Y_d(s).
$$

于是 $D_1=C$，而且

$$
 \|D_d(t,s)-C(t,s)^d\|+
 \|[C(t,s),C(u,v)]\|\le C_0 e^{C_0T}/\sqrt N .
 \tag{8}
$$

第一项中将 Hermitian 乘积写成 $X_I(t)^\ast X_I(s)$，把同标号两次出现排到一起，跨过的总次数为偶数。第二项中交换两对标号同样是偶次。两式都可先对所有互异的有序标号取平均，再应用重排。因 $C(t,s)^\ast=C(s,t)$，下文涉及这些核及伴随的固定长度乘积也能以同阶误差换序。

## 高斯散度

先处理 $s=0$。设 $\epsilon(u,I)$ 是将 $u$ 从递增四元组中移至首位的置换符号，定义 Hermitian 矩阵

$$
 B_I(g,t)=\frac{\mathrm i}{2N\sqrt M}
 \sum_{u\in I}\epsilon(u,I)\{X_{I\setminus\{u\}}(t),\gamma_u\}.
$$

直接对 Heisenberg 演化求导，有 $\partial_t R(t,0)=\sum_I g_I B_I(g,t)$。由 (7) 对每个三元组求剩下一个标号的和，得

$$
 \left\|\sum_I B_I(g,t)^2\right\|
 \le \frac{C}{N^2 M}\binom N3 e^{CT}\le \frac{C e^{CT}}{N^2}.
 \tag{9}
$$

这里对四项之和的平方先用至多四倍的平方和。定义

$$
 \mathcal D(g,t)=\sum_I\partial_{g_I} B_I(g,t),\qquad
 F(g,t)=\partial_tR(t,0)-\mathcal D(g,t).
$$

精确的参数导数是

$$
 \partial_{g_I} X_J(t)
 =-\frac{\mathrm i}{2\sqrt M}\int_0^t [X_I(w),X_J(t)]\,dw .
$$

故若对互异的有序四元组 $(u,a,b,c)$ 作均匀平均，写 $W=X_u(w)X_a(w)X_b(w)X_c(w)$、$Z=X_a(t)X_b(t)X_c(t)$，则

$$
 \mathcal D(g,t)=\frac14\int_0^t
     \operatorname{avg}_{u,a,b,c}\{[W,Z],\gamma_u\}\,dw .
 \tag{10}
$$

因有 $NM$ 种带指定首元的四元组，系数是 $1/4$，其余三个标号同时换序不变。按上节重排，$WZ\gamma_u$ 给出 $-C(w,t)^3 C(w,0)$，$-ZW\gamma_u$ 给出 $-C(t,w)^3 C(w,0)$。把末尾 $\gamma_u$ 移至整个词前的另两项，分别将 $C(w,0)$ 换成 $C(0,w)$。这里先保留同一标号的原相对次序，最后只对各对的平均核使用 (8)。于是

$$
 \sup_{0\le t\le T}
 \left\|\mathcal D(g,t)+\int_0^t K(t,w)R(w,0)\,dw\right\|
 \le C e^{CT}/\sqrt N .
 \tag{11}
$$

### 小角旋转

另取独立标准实高斯 $g'$，令 $g_\theta=g\cos\theta+g'\sin\theta$、$g'_\theta=-g\sin\theta+g'\cos\theta$。固定 $g$，对 $g'$ 逐坐标高斯分部积分，得

$$
 \mathbb E_{g'} F(g_\theta,t)
 =-\cot\theta\,\mathbb E_{g'}\sum_I g'_{\theta,I}B_I(g_\theta,t).
 \tag{12}
$$

确切地，$\mathbb E_{g'}\sum_I g'_I B_I(g_\theta,t)=\sin\theta\,\mathbb E_{g'}\mathcal D(g_\theta,t)$，代入两次旋转便得 (12)。实时间下 (10) 使导数项有界，故可逐项积分。

取 $\theta=N^{-1/4}$，$T=c_0\log N$，下文 $c_0$ 充分小。先在联合概率下证明，除概率 $C e^{-cN}$ 外，

$$
\begin{aligned}
 \sup_{0\le t\le T}
 \left\|\sum_I g'_{\theta,I}B_I(g_\theta,t)\right\|
   &\le C e^{CT}/\sqrt N,\\
 \sup_{0\le t\le T}\|F(g,t)-F(g_\theta,t)\|
   &\le C e^{CT}\theta+N^{-2}.
\end{aligned}
 \tag{13}
$$

第一行中 $g'_\theta$ 与 $g_\theta$ 独立。给定满足条带界的 $g_\theta$ 后，由自伴高斯矩阵列的 $2N$ 次矩估计，见 [diffusion.md 的两项输入](diffusion.md)，其 $2N$ 次均值范数至多为 $C\sqrt N\,\|\sum_I B_I^2\|^{1/2}$。结合 (9)，对固定时刻扩大常数得到指数尾。在网距 $N^{-10}$ 的时间网格求并即可。事实上在 $\|g\|_2+\|g'\|_2\le C N^2$ 的事件上，$\|h(g_\theta)\|\le C N^{5/2}$，而 $\sum_I |g'_{\theta,I}|\le C N^4$，所以求一次时间导数后的粗界至多 $C N^4$。该事件的补集概率也至多 $C e^{-cN}$。

第二行使用 (5)。固定 $k\le N$，$Y_{I,k}(g_\varphi)$ 是关于 $\varphi$ 的次数至多 $k$ 的三角多项式，因每次对易对系数都是线性的。取圆周上 $N^2$ 个等距网格点，并加入 $0,\theta$。每点的高斯边缘分布都标准，故除联合概率 $C e^{-cN}$ 外，条带界在这些点同时成立。由标量三角多项式 Bernstein 不等式对单位向量矩阵元求导，网格上的系数界 $2^d$ 推得全圆界 $2^{d+1}$，且全圆导数界 $2^{d+1}k$。这里用到网距乘 $k$ 趋零。在 $0,\theta$ 两点，(5) 的 $k>N$ 尾项连同一次时间导数都是 $O(N^{-3})$，因为 $1-|z|\ge c e^{-CT}$，可把 $c_0$ 取得足够小。故

$$
 \sup_{0\le t\le T}
 \left(\|X_i(t;g_\theta)-X_i(t;g)\|
 +\|\partial_t X_i(t;g_\theta)-\partial_t X_i(t;g)\|\right)
 \le C e^{CT}\theta+O(N^{-3}).
$$

由 (10) 及 $\partial_t R(t,0)$ 的定义即得第二行。

为把 (13) 用于条件期望，注意在坏事件上其两个左侧仍有关于 $N,T,\|g\|_2,\|g'\|_2$ 的固定多项式粗界，这只用实时间酉性、(10) 和一次时间求导。由 Cauchy–Schwarz，坏事件贡献的联合期望为 $O(e^{-cN})$，允许缩小 $c$。用 Markov 不等式，除 $g$ 的概率 $C e^{-cN}$ 外，条件坏事件贡献也为 $O(e^{-cN})$，再缩小 $c$ 即可。因而由 (12) 和 (13)，

$$
 \sup_{0\le t\le T}\|F(g,t)\|
 \le C e^{CT}(\theta+N^{-1/2}/\theta)+O(N^{-2}).
 \tag{14}
$$

结合 (11) 并减小 $c_0$，可使 (1) 在 $s=0$ 时误差至多 $N^{-1/8}$。其余 $s$ 同时成立，因为把 $t,w$ 换成 $t-s,w-s$ 后整体共轭即得，积分下限对应改成 $s$。这也确认了 (1) 中的时间方向。

## 正核的能量估计

下面给出直接的算符证明，避免假设算符值核的转置仍为正。记 $\eta=N^{-1/8}$，减小 $c_0$ 后 (1)、(8) 的误差均至多 $\eta$。以下 $O(\cdot)$ 均按算符范数计，$1\le T\le c_0\log N$。

固定 $s\in[0,T]$，写 $R_t=R(t,s)$。对 $R_t^2$ 求导积分，因 $R_s=I$，由 (1) 有

$$
 I-R_T^2=\int_s^T\int_s^T R_t K(t,w)R_w\,dt\,dw+O(T\eta).
 \tag{15}
$$

事实上 $K(t,w)=K(w,t)$ 自伴，乘积求导的两项正好分别给正方形的两个三角形。由 (8)，$K(t,w)$ 与 $(D_3(t,w)+D_3(w,t))/2$ 相差 $O(\eta)$。对第二项交换积分变量，再用 (8) 把 $R_wD_3(t,w)R_t$ 改成 $R_tD_3(t,w)R_w$，误差 $O(\eta)$。这样 (15) 右侧成为

$$
 Z_s^\ast Z_s+O(T^2\eta),\qquad
 Z_s=\int_s^T Y_3(t)R(t,s)\,dt .
$$

于是 $\|Z_s\|\le1+C T^2\eta$。用等距映射 $Y_3(s)$ 测试，得

$$
 \left\|\int_s^T D_3(s,t)R(t,s)\,dt\right\|
 \le1+C T^2\eta .
$$

对 $s$ 积分，并用 (8) 使另一半三角形上的积分与前一半的伴随只差 $O(T^2\eta)$，得到

$$
 \left\|\int_0^T\int_0^T D_3(t,s)R(t,s)\,dt\,ds\right\|
 \le 2T+C T^3\eta .
 \tag{16}
$$

写

$$
 B=\frac1{T^2}\int_0^T\int_0^T D_4(t,s)\,dt\,ds,\qquad
 L=\frac1{T^2}\int_0^T\int_0^T D_3(t,s)D_1(s,t)\,dt\,ds .
$$

由定义 $B$ 正好是 (2) 中的正算符。由 (8)，$D_3(t,s)D_1(t,s)=D_4(t,s)+O(\eta)$。将 (16) 中的 $R$ 展开，得到

$$
 \|B+L\|\le 4/T+C T\eta .
 \tag{17}
$$

### 混合项的下界

说明 $\operatorname{Re} L\ge -O(N^{-a})I$。令 $q=\lfloor N^{1/200}\rfloor$，取 $[0,T]$ 的 $q$ 个等分段中点 $t_i$，在 $q$ 份物理空间的直和上写

$$
 A_{ij}=D_3(t_i,t_j)/q,\qquad G_{ij}=D_1(t_i,t_j)/q .
$$

两个块矩阵均为正收缩，因为分别是列映射 $Y_d(t_i)/\sqrt q$ 横排后的 Gram 矩阵。各时间偏导数由条带界一致控制，故

$$
 L=\operatorname{Tr}_q(AG)+O(T/q),
$$

其中 $\operatorname{Tr}_q$ 只对块标号取未归一化部分迹。

记 $S=\sqrt A$。对任意有界 $X$ 和正收缩 $A$，有

$$
 \|[\sqrt A,X]\|\le C\|X\|^{1/2}\|[A,X]\|^{1/2}.
$$

确实用 $\sqrt A=\pi^{-1}\int_0^\infty u^{-1/2}A(A+u)^{-1}\,du$，其中有理函数的交换子界为 $\min(2\|X\|,\|[A,X]\|/u)$，积分即得。由 (8)，$A,G$ 的任意两个块的交换子均为 $O(\eta/q^2)$。取 $X$ 为一个这样的块在对角线上重复 $q$ 次，$\|[A,X]\|\le C\eta/q$，故 $S$ 的任一块与 $A,G$ 的任一块的交换子为 $O(\sqrt\eta/q)$。再取 $X$ 为 $S$ 的一个块对角重复，得 $\|[A,X]\|\le C\sqrt\eta$，故 $S$ 的任意两个块的交换子为 $O(\eta^{1/4})$。

逐项比较 $\sum_{i,j,k} S_{ij} S_{jk}G_{ki}$ 和 $\sum_{i,j,k} S_{jk}G_{ki}S_{ij}$。前者为 $\operatorname{Tr}_q(AG)$，后者为正算符 $\operatorname{Tr}_q(SGS)$。由上述交换子界，两者之差至多 $C q^3\eta^{1/4}$。因此

$$
 \operatorname{Re} L\ge -C(T/q+q^3\eta^{1/4}) I.
$$

两项均以固定幂次趋零。结合 (17)，适当减小 $a>0$ 即证 (2)。

## 窗口内的相干压缩

在 $P$ 的像空间上记 $h_P=P(h-E)P$，$\|h_P\|\le b$。取算符列 $V=(P\Gamma_I P/\sqrt m)_I$，将其理解为从该像空间到 $m$ 份像空间直和的映射。在这种列算符上设

$$
 \mathcal A V=(I_m\otimes h_P)V-V h_P,\qquad \|\mathcal A\|\le2b .
$$

压缩后的时间平均列恰为 $e^{\mathrm iT\mathcal A/2}\operatorname{sinc}(T\mathcal A/2)V$，其中 $\operatorname{sinc}(z)=\sin(z)/z$。指数因子为等距映射。当 $bT\le1$ 时，$1/\operatorname{sinc}(z)$ 的幂级数在 $|z|\le1$ 绝对收敛，所以此平均列的范数至少为 $c\|V\|$。由 (2) 对整列作左右正交压缩，得到 $\|V\|^2\le C/T$，即 (3)。

(2) 和 (3) 的平均位于算符范数内。对单个固定方向，直接从平方和取出它会丢失因子 $m$。上述证明也没有把有界时间积分延长到任意时间来取得更小尺度的速率。

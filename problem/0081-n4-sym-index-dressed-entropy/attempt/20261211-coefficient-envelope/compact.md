# 紧核心与解析插入

本稿只核对 [双标量论证](double.md) 需要的紧核心输入。使用第一单元的 [模变换](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/squashed-core.md)、[有限轮廓证明](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/squashed-source.md)、[解析分子的处理](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/squashed-geronimus.md#additional-analytic-numerator) 和 [振幅论证](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/source-amplitude.md)。这里用相同秩和 Gaussian 级别，不需假设低层极点附近有外部粒子的全局估计。重列证明以固定两个衰减同时为零、有额外一体插入时的适用范围。

## 命题

用 $e(x)=\exp(2\pi i x)$，$p=e(\sigma),q=e(\tau),x_i=e(\Delta_i)$，$\sum\Delta_i=1+\sigma+\tau$。写 $\sigma=s b,\ \tau=s/b,\ s=i\rho e^{i\vartheta}$。取 $\vartheta$ 在 $\pi/6$ 附近小闭区间，$\rho\asymp\beta\downarrow0$，$b$ 在 $1$ 附近的小复邻域。任取 $\Delta_1,\Delta_2$ 的实部接近 $1/3$、虚部 $O(\beta)$，$\Delta_3$ 由平衡确定。下文可取前两虚部为零或微负。令
\[
 \mathcal F=-\pi i\Delta_1\Delta_2\Delta_3/(\sigma\tau).
\]
$D$ 是足够小的固定常数，$I$ 是包含 $[-D/2,D/2]$、包含于 $[-2D,2D]$ 的实区间。将原始秩 $n$ 的完整规范核（含 Haar 平方及平凡表示扣除）记为 $\mathscr K_n$，不含 $1/n!$。定义
\[
 \mathscr C_n[V]=\frac{1}{n!\sqrt n}\int_{\sum v_i=0,\ v_i\in I}
       \mathscr K_n(v)\prod_i V(v_i)\,d\mathcal H^{n-1}(v).
\]
角变量用圈数表示，超平面测度为诱导欧氏测度。这里未加共同平移的 $n$ 重系数。在所有差都小的区域，$\mathscr K_n$ 用连续乘积解析延拓，无标量极点。

存在与 $\beta,n$ 无关的有限常数 $A$，使得若 $V$ 在距 $I$ 不超过 $A\beta$ 的复邻域内全纯且 $|V|\le e^B,\ B\ge0$，则
\[
 \left| e^{-(n^2-1)\mathcal F}\mathscr C_n[V]\right|\le C e^{nB},
 \qquad
 e^{-(n^2-1)\mathcal F}\mathscr C_n[1]
    =1+O(e^{-c/\beta})+O(e^{-c n}).                         \tag{1}
\]
常数对充分小的固定 $\beta$ 和充分大 $n$ 一致。$V$ 允许有零点。对参数全纯延拓时，取邻域和 $B$ 覆盖下述整个参数圆。如果另有不依赖核心坐标的全纯因子，可先除出再应用最大模原理。若 $V$ 仅在参数圆上有这个界而在圆内处处全纯，也可对归一化后的积分用同一结论。

## 模变换与测度

令 $v=-is x$，轮廓为 $\mathcal S=e^{-i\vartheta}[-R_-,R_+]$，$R_\pm\asymp D/\rho$。定义
\[
 \mathcal D_b(x)=\prod_{i<j}2\sinh(\pi b(x_i-x_j)),\quad
 Z_n=\sqrt n\,\exp[-\pi i(n^2-1)(b^2+3+b^{-2})/12].
\]
变换后，(1) 左边的归一化泛函（取模前）为
\[
 \frac1{n! Z_n}\int_{\mathcal S^n,\ \sum x_i=0}
 e^{-\pi i n\sum x_i^2}\,\mathcal D_b(x)\mathcal D_{1/b}(x)\,
 e^{\mathcal R_n(x)}\prod_i V(-isx_i)\,d_H x .                \tag{2}
\]
$d_H x$ 沿同一线性变换输运，包含取向。对 $\omega=\sigma,\tau$，令 $\omega'$ 为另一周期，$H=e(-1/\omega), A_\omega=e(\omega'/\omega), T_j=e(-\Delta_j/\omega), R_j=H/T_j$。记 $c_\sigma=1/b,\ c_\tau=b$。余项为
\[
 \mathcal R_n=\sum_{\omega,k\ge1}a_{\omega,k}
 \left(\sum_{i,l} e^{2\pi k c_\omega(x_i-x_l)}-1\right),
 \qquad
 a_{\omega,k}=
 \frac{\sum_{j=1}^3(R_j^k-A_\omega^k T_j^k)/(1-A_\omega^k)-H^k}
 {k(1-H^k)}.                                                 \tag{3}
\]
此处 $\omega$ 的求和只遍历两周期。先在非实周期比使用 (3)。

核对 (2) 的方式如下。由原字母式，手征因子是每个 $j$ 的
$\prod_{i,l}\Gamma(\Delta_j+v_i-v_l;\sigma,\tau)/\Gamma(\Delta_j;\sigma,\tau)$，向量因子是
$(p;p)_\infty^{n-1}(q;q)_\infty^{n-1}$
乘各无序对的 $-e(-v)\theta_0(v;\sigma)\theta_0(v;\tau)$，此处 $v$ 取差值。按 [Narukawa (1)](https://arxiv.org/pdf/math/0306164#page=2) 在 $z-1$ 变换每个 $\Gamma(z)$，多项式部分为 $-\pi i Q(z-1)$，其中
\[
 Q(y)=\frac{y^3}{3\sigma\tau}
 -\frac{(\sigma+\tau-1)y^2}{2\sigma\tau}
 +\frac{\sigma^2+\tau^2+1+3\sigma\tau-3\sigma-3\tau}{6\sigma\tau}y
 -\frac{(\sigma+\tau-1)(\sigma\tau-\sigma-\tau)}{12\sigma\tau}.
\]
其余两乘积在变换后的严格环域展开，即 (3) 中的三项和。若 $|A_\omega|>1$，分子分母同除以 $A_\omega^k$。Jacobi 变换给每个向量对两个双曲正弦、指数
\[
 -\pi i\left[(\sigma^{-1}+\tau^{-1})v^2+
        (\sigma+\tau+\sigma^{-1}+\tau^{-1})/6\right]
\]
及 (3) 中 $-H^k$ 的非对角项。具体地
$\theta_0(v;\omega)=i\exp\{-\pi i[(v^2+v)/\omega-v+(\omega+1/\omega)/6]\}\theta_0(v/\omega;-1/\omega)$。
两个 Cartan 乘积由 $\eta$ 变换给 $(-is)^{-(n-1)}$、同一常数多项式的每个 Cartan 次数的一半及 $-H^k$ 的对角修正。尺度因子恰好抵消超平面测度的 $(-is)^{n-1}$。展开可核
\[
 \sum_j Q''(\Delta_j-1)=-\frac{1+\sigma+\tau}{\sigma\tau},\quad
 \sum_j Q(\Delta_j-1)+(\sigma+\tau+1/\sigma+1/\tau)/12
 =\frac{\Delta_1\Delta_2\Delta_3}{\sigma\tau}-
   \frac{b^2+3+b^{-2}}{12}.
\]
所以每对总二次项为 $\pi i v^2/s^2$，在零迹截面上得到 (2) 的 Gaussian。该计算只用平衡与实部的严格余量。

取 $b=e^\xi$。选固定小 $r>0$ 使 $e^{2r}$ 为二次无理数。在 $|\xi|=r$ 上，
\[
 |1-e(k e^{\pm2\xi})|/\max(1,|e(k e^{\pm2\xi})|)\ge c_r/k .
\]
的确，$k|\Im\xi|$ 有固定正下界时直接用模长。否则靠近实轴两端，$\Re e^{\pm2\xi}$ 距端点实值为 $O_r((\Im\xi)^2)$。二次无理数与倒数的 $k$ 倍到整数距离至少 $c/k$，取 $k|\Im\xi|$ 的分界足够小即可。保持 $s,\Delta_1,\Delta_2$ 固定，$\Delta_3$ 按平衡变化。由于三个实部近 $1/3$，$H,T_j,R_j$ 一致为 $O(e^{-c/\beta})$。故圆上 $|a_{\omega,k}|\le C_r e^{-ck/\beta}$，实端点取连续极限。此处不需要任何在正实周期比上分开求和的假设。最终归一化的原紧核在整盘全纯，因此只需在圆上估计。

## Gaussian 核的有限轮廓估计

先去掉 $\mathcal R_n$，插入两组全纯场
\[
 \prod_i\exp\{g(e^{2\pi b x_i})+k(e^{2\pi x_i/b})\},
 \quad
 X=\sum_{j\ne0}(|g_j|+|k_j|)e^{h|j|}.
\]
两组 Laurent 常数项均为零。取 $h=c_1/\beta$，$c_1$ 小于 (3) 的几何衰减率的四分之一，$D$ 小到 $h\gg 1+\max R_\pm$。以下证明归一化积分至多 $C e^{nB+C X^2}$，并在 $V=1,\ X=0$ 时等于 $1+O(e^{-c n})$。只在有限段上操作这些场。

用 $e^{\pi i L\sum x_i}$ 作 Fourier 投影，$L=e^{i\vartheta}\ell,\ \ell\in\mathbb R$。先积完整直积段再乘 $\sqrt n\,e^{i\vartheta}/2$ 对 $\ell$ 积分，恰得诱导零迹积分。设 $r_j=(n+1-2j)/2$。由两个 Weyl 行列式及 Andréief 公式，直积段积分（含 $1/n!$）是矩阵
\[
 M_{jk}=\int_{\mathcal S}e^{-\pi i n x^2+
      2\pi(br_j+b^{-1}r_k+iL/2)x}
 V(-isx)e^{g(e^{2\pi bx})+k(e^{2\pi x/b})}\,dx                 \tag{4}
\]
的行列式。右侧函数 $k$ 和整数列指标由上下文区分。完整衰减直线的无场 $V=1$ 结果是 $Z_n/\sqrt n$ 的模长乘一个固定相位和 Fourier Gaussian。具体地，$L=0$ 时矩阵为
\[
 e^{-\pi i/4} n^{-1/2} e^{-\pi i b^2 r_j^2/n}
 e^{-2\pi i r_j r_k/n}e^{-\pi i b^{-2}r_k^2/n}.
\]
中间的未归一化行列式为 $(-i)^{n(n-1)/2}n^{n/2}$，直接由 Vandermonde 得到。分离正交中心 Gaussian $e^{-\pi i/4}/\sqrt n$ 后即为 $Z_n$。非零 $L$ 增加的行列式因子为 $e^{\pi i L^2/4}$，因 $\sum r_j=0$，故投影归一化后为 $1$。

先处理 $|\ell|\ge\Lambda n$。把各实线参数沿 $\operatorname{sgn}(\ell)i\eta$ 平移固定小距离，保留两端连接段。每个一体积分的绝对值界由以下两项之和给出
\[
 e^{B+X+C n}\left(
 e^{-\pi\eta|\ell|}+e^{-c n\min(R_\pm)^2}
 \min(2\eta,2/(\pi|\ell|))\right).
\]
因为 Gaussian 的实部有严格负二次系数，线性指数至多 $Cn|x|$，端点可取在足够大固定距离外。$n!$ 及 $|Z_n|^{-1}$ 的成本为 $\exp(O(n^2))$。若至少一半选平移段，选 $\Lambda$ 足够大得到 $\ell$ 可积且指数含 $-c n^2$。否则至少一半为端点，积分 $|\ell|^{-j}$ 得同一结论（取 $n$ 足够大）。以 $nX\le c n^2/2+C X^2$ 吸收。这个界也保证 Fourier 反演的合法性。选择顺序为先固定 $\eta,\Lambda$，再选所需局部盒和 $A$，最后缩小 $\beta$ 使端点在盒外。

对 $|\ell|\le\Lambda n$，剥去上述行、列纯二次相位、$e^{-\pi i/4}$ 和每个矩阵元的 $e^{\pi i L^2/(4n)}$，以及行列上由 $L$ 产生的 $e^{\pi b r_j L/n},e^{\pi r_k L/(nb)}$。先只考虑无场矩阵。归一化后在扩展指标 $|r_j|,|r_k|\le 2n$ 上为
\[
 M^0_{jk}=n^{-1/2}e^{-2\pi i r_j r_k/n}a(r_j/n,r_k/n)
                 +O(e^{B-\Omega n}).                            \tag{5}
\]
$\Omega$ 可取任意足够大的固定数。事实上，切出固定长的中心段，移动至过 $-i(b r_j+b^{-1}r_k)/n+L/(2n)$ 的 $e^{-i\pi/4}$ 向直线段。选切点足够大，连接段和实段余尾的损失是 $-c n R_0^2+C_\Lambda n R_0+C_\Lambda n$。所有移动只需固定盒。$a$ 就是平移后 $V$ 对一维归一化 Gaussian 的截断平均，在参数小复邻域全纯，实参数上 $|a|\le e^B$。$V=1$ 时 $a=1+O(e^{-\Omega n})$。导数界对 $\ell/n$ 一致，因为移动盒有固定余量。中心盒与前面平移矩形在物理坐标内均由距 $I$ 至多 $A\beta$ 的域覆盖。

(5) 的主矩阵 $P$ 在原 $n$ 行列有 $\|P\|_{\rm F}\le\sqrt n e^B$，故
$\|\bigwedge^{n-j}P\|\le e^{(n-j)B+j/2}$。
任一截取的 $n$ 行 $n$ 列连续平移块又有 $\|P_{\rm shift}\|\le C e^B$。为此在实参数较大方形上对 $a$ 作固定光滑延伸并周期化，由固定阶导数界知双 Fourier 系数绝对和至多 $C e^B$。每一项是离散 Fourier 矩阵左右乘单位模对角阵，平移只加单位模因子。

现将 $e^g,e^k$ 展为 Laurent 级数，系数的 $e^{h|j|}$ 加权和乘积至多 $e^X$。对 $|j|<n$ 每个模式只把 (4) 的一个居中行或列指标平移整数，再乘剥去相位的比值。比值至多 $e^{C_\Lambda |j|}$，平方差的估计为 $O(n|j|)$。把实平移换成 $n$ 周期平移，仅改变首尾 $|j|$ 行或列。在周期平移里，纯二次相位通过对角共轭保留，$L$ 的线性比值则用未取模的位移，等于给场系数乘 $e^{\pi b j L/n}$ 或 $e^{\pi j L/(nb)}$。如此定义的周期平移幂的范数仍至多 $e^{C_\Lambda |j|}$，因为跨端点时两居中指标平方差仍为 $O(n|j|)$。全部周期平移求和给两个可逆矩阵 $S_g,S_k$ 夹住 $P$。其逆范数至多 $e^{C X}$，行列式模长对数的绝对值至多 $C n X e^{-c n}$，后者由场对数的零次项消失及只有 $n$ 的倍数在循环平移中有迹得到。

原矩阵剥去 $S_g,S_k$ 后为 $P+C_1+R_1$。对 $0\le j<n$，$C_1$ 有奇异值界
\[
 s_{4j+1}(C_1)\le C e^{B+C X-cj}.
\]
这是因为同时截到位移模长至多 $j$ 时，实与周期平移的差只占边界行列，秩至多 $4j$，其余用上面的算子范数和系数尾。$\|R_1\|\le e^{B+C X-\Omega' n}$，其中 $\Omega'>1$。这一项包含 (5) 的小误差及真实段上 $|j|\ge n$ 的尾。后者在平移前估计，代价至多 $e^{B+X+C_\Lambda n-(h-C\max R_\pm)n}$。足够大的 $h-C\max R_\pm$ 及 $\Omega$ 可覆盖剥相位和秩的多项式代价。对误差矩阵逐个按秩一奇异项展开行列式，每个选取 $j$ 个奇异项的子集只需以两侧单位外积向量配对 $P$ 的 $n-j$ 次外幂，故额外对数代价至多
\[
 C\sum_{j\ge0}\log(1+Ce^{C X-cj})
    + n\log(1+Ce^{C X-\Omega' n})\le C'(1+X^2).
\]
故低频上界为所需形式乘可积 Gaussian $|e^{\pi iL^2/4}|$。无场 $V=1$ 时 (5) 与单位 Fourier 矩阵只差指数小量，积分后误差为 $O(e^{-cn})$。

最后对 (3) 乘复参数 $z$。每一项 $a(P^+P^--1)$ 通过标准圆对称复 Gaussian $Y$ 写成
\[
 e^{-z a}\,\mathbb E\exp[\sqrt{za}(Y P^++\bar Y P^-)].
\]
其场满足 $X\le2\sqrt{|z|}\sum e^{hk}\sqrt{|a|}|Y|$。按正权用 Jensen，$|z|\le e^{c'/\beta}$、$c'$ 足够小时 $\mathbb E e^{C X^2}$ 一致有界。先对有限模应用，再在每个固定秩上用紧轮廓的正规收敛过极限。由此取得 (1) 的上界。对 $V=1$，在上述 $z$ 圆盘用 Cauchy 估计，$z=1$ 与 $z=0$ 之差为 $O(e^{-c'/\beta})$。整个归一化紧积分在 $\xi$ 盘内全纯，用最大模原理即可把两个结论传回实际参数。

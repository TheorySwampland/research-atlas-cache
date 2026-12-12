# 非对易径向传递的标量等式检验

Lacia，ising-06，2026-12-12 05:49 UTC。比较 08 的[三点实现](../../20261211-ising-c4-08-even-spectrum/helicity/exact.md)与[范数检验](../../20261211-ising-c4-08-even-spectrum/norm-test.md)，两稿依次取 Git blob `c6f7a433`, `096f7f62`。02 的[伸缩积分式](../../20261211-ising-c4-02-entropy/balance/virial.md)取 `d96cf2df`，08 的[联络型](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)取 `c47d8c16`。本页只检验下面明确列出的标量式。没有实现逐质量酉、双位置全动量倒数律或局域网。

**结论。** 在开半轴上可以同时实现以下数据，且 $d\ne0$，$Cd=0$。

* 真长度上的非负联络型 $A,C$，所有剖面的二阶速度等号，三个应力标签的支撑、质量交织、伸缩及正交。相应的 Mellin 传递有内函数边界范数。
* 与 08 [角矩阵 (2)](../../20261211-ising-c4-08-even-spectrum/helicity/example.md) 完全相同的四个向量的一次位置读数，允许任意辅助长度权。由此保留该稿给出的三个标签上的交换及 [08 两动量配对 (1)](../../20261211-ising-c4-08-even-spectrum/pair.md)。
* 02 伸缩积分式 (1)–(3) 的全部**标量**结论和下列质量能量相等。令 $\mathsf M$ 为内部质量，$N=\nu(1)Z$，$Z_1=z$，$v_1=Z-z$，$D_r=r\partial_r$，$\mathcal R v_1=\kappa z+D_r(D_r-1)v_1$。则
$$
 \boxed{\begin{aligned}
 B &=\pi/2,\qquad J_0=\tfrac{15}{14} B,\qquad
      \Re\langle v_1,\mathcal R v_1\rangle=2B,\\
 \|\mathcal R v_1/2\|^2&=\|N\|^2=\tfrac{13}{14}B,\qquad
 \|\mathsf M\mathcal R v_1/2\|^2=\|\mathsf M N\|^2=\tfrac{15}{14}B .
 \end{aligned}}                                                     \tag{1}
$$
这里 $r$ 为辅助长度，真长度为 $\lambda=\sqrt\kappa$。两者的 Euler 导数在固定角坐标下相同。特别是从这些数据无法推出 $3H_2(z)-8W_2(z)<10B$。若用 02 伸缩积分稿 (2) 的记号，左侧实为 $10J_0$。

## 模型

沿用 08 三点稿的构造，先给出实际修改以便核对。取 $p=4/7$，将原三点两块上的 $d$ 同乘 $\sqrt p$，原参数 $L=60$ 改为 $60/\sqrt p$。补上一块二点条件概率，仅 $d$ 在该块有值，取常数 $\sqrt{1-p}$，角算子在这一块为 $2I$。总矩阵的常数 $C$ 取 $6400$，下文记作 $c_*$ 以区别于联络。余下二点块的正矩阵仍按该页用新的 $L,c_*$ 求出。这样 $dd$ 边缘中的比例 $p$ 仍来自三点，比例 $1-p$ 来自二点，$dv,dw$ 两个交叉项不变。以下逐项验证。

用实角空间的复化，所有谱点带一份标量概率 $\rho$，位置为 $r y$，$y$ 条件律是 $\rho$，$K=\rho(y^2)$，$\kappa=r^2K$。记
$$
 \beta(dy)=\frac{2\,dy}{\pi(1+y^2)^2},\qquad
 \theta=\arctan y,\qquad u=\cos2\theta,\quad c=\cos4\theta,\quad s=\sin4\theta .
$$
四个实角向量写成 $d,e,v,w$，其中 $v$ 与有动量下标的 $v_1$ 不同。要求它们的矩阵读数为
$$
 \begin{pmatrix}
       1&0&3c&3s\\
       0&1&2&0\\
       3c&2&c_*-1+2u-6c&-3s\\
       3s&0&-3s&c_*+2u
 \end{pmatrix}\beta(dy).                                           \tag{2}
$$
这指按 $\rho(dy)$ 乘向量的按点 Gram 矩阵再作空间积分。每一块角空间为所列参数概率的 $L^2$，有限重数用欧氏内积。

**三点块。** 取 $k=1,2$ 各一份。$(n,j)$ 在 $\mathbb R^3$ 取均匀正交二标架，$\varphi\in[0,2\pi)$ 独立，概率正比 $|\sin(k\varphi)|^{2/k^2-1}d\varphi$。记
$$
 f=j\cos\varphi+(n\times j)\sin\varphi,\qquad
 \rho=\sum_{i=1}^3 n_i^2\delta_{f_i/n_i}.
$$
忽略 $n_i=0$ 的零集。角算子 $L_{\rm ang}$ 取 $\int|\partial_\varphi h|^2$ 在光滑周期函数上的闭包，按标架直积分。离有限个端点权为光滑正密度，故可闭。常数和 $\cos k\varphi$ 的特征值分别为 $0,2$，由分部积分即可，分段边项因权乘 $\sin k\varphi$ 趋零而消失。$\cos^2 k\varphi$ 平均为 $k^2/(k^2+2)$。每块取二维重数，令
$$
 \begin{aligned}
 H_2&=\sum_i n_i^2\big(j_i^2-(1-n_i^2)/2\big),\qquad H_1=\sum_i n_i^3j_i,\\
 d&=\sqrt p(\cos k\varphi,0),\qquad e=0,\\
 (v,w)&=(L(-H_2,\sqrt{1-H_2^2}),0)\quad(k=2),\\
 (v,w)&=(0,L(H_1,\sqrt{1-H_1^2}))\quad(k=1).
 \end{aligned}
$$
两个 $H_i$ 的绝对值至多一。反射为 $\varphi\mapsto\varphi+\pi$，$k=1$ 块的值另乘 $-1$。它反转位置和 $w$，保持其它向量。

每个固定 $\varphi$ 下 $(n,f)$ 仍均匀。按 $n_i^2$ 抽取一个坐标，比值 $y=f_i/n_i$ 的边缘为 $\beta$。确实固定第一坐标，在第一行 $(x,z,h)=(n_1,f_1,(n\times f)_1)$ 的均匀球面律下加权 $3x^2$。$t=x^2+z^2$ 与极角模 $\pi$ 独立，前者加权后为 $\operatorname{Beta}(2,1/2)$，后者密度 $2\cos^2\theta/\pi$。以 $f$ 代 $j$ 写 $H_k(n,f)$。固定第一行后，余两行各在其正交圆上均匀，二阶矩为平面投影矩阵的一半，四阶矩为三种成对投影乘积之和除以八。故 $H_2(n,f),H_1(n,f)$ 的条件均值为
$$
 \tfrac18-x^2-\tfrac14 z^2+\tfrac74 x^2z^2+\tfrac78 x^4,\qquad
                     \tfrac74 x^3z-\tfrac34 xz .
$$
用 $Et=4/5,\ Et^2=24/35$，在 $y$ 下即为 $-3c/40,\ 3s/20$。把 $f$ 转回 $j$，两个 $H_k$ 在圆上分别为纯 $k$ 次谐波，乘 $\cos k\varphi$ 积分即多一因子 $k^2/(k^2+2)$。故 (2) 的 $dv,dw$ 恰为 $3c,3s$，$dd$ 已给 $p$，$vv,ww$ 各给 $L^2=6300$。其它项为零。

**二点块。** $\theta$ 在 $(0,\pi/2)$ 均匀，条件概率为
$$
       \rho_\theta=\cos^2\theta\,\delta_{\tan\theta}
                  +\sin^2\theta\,\delta_{-\cot\theta}.
$$
其混合为 $\beta$。一份用上述 $2I$ 和常数 $d$ 补足 $dd$。另一份的 $L_{\rm ang}=0$，$d=0$，$e,v,w$ 取下列正矩阵的正平方根的三列
$$
 \begin{pmatrix}
    1&2&0\\
    2&c_*-L^2-5-6c&-3s\\
    0&-3s&c_*-L^2-4
 \end{pmatrix}.
$$
消去第一项后仍严格对角占优且对角为正。反射为 $\theta\mapsto\pi/2-\theta$，三维重数的作用取 $\operatorname{diag}(1,1,-1)$，故正负位置均给预期的矩阵密度。

**缩放块。** $v,w$ 各补一份常数 $\sqrt5$，其余向量为零。取 $a=\sin\zeta,\ 0<\zeta<\pi/2$，概率 $3a^2da$，角型为按此权计的 $\int|\partial_\zeta h|^2$，取最大弱导数域。再取独立的 $\theta$，概率 $(1-c/5)2d\theta/\pi$，将 $\rho_\theta$ 在 $y\mapsto ay$ 下推前。反射同上，在 $w$ 块另乘 $-1$。两份条件方差均为 $a^2$，其它块为一。每个缩放块的向量加权读数为 $(4+2u)\beta$。验证时取 $|y|^h$ 的矩，$-1<\Re h<3$，除以 $\beta$ 的同阶矩。由 $y^2=t$ 的 Beta 积分，$u,c$ 的相对矩分别为 $(1-h)/2,h(h-2)/3$。故读数相对矩 $5\cdot3(1+h(2-h)/15)/(3+h)=5-h$，正是所需值。用纯虚 $h$ 的 Fourier 唯一性即可。这完成 (2)。

## 质量和联络

内部空间取 $L^2(dr)$ 与上述角空间的张量积。质量平方是
$$
  \int_0^\infty\left(\|\partial_r h\|^2+
                    r^{-2}\|\sqrt{L_{\rm ang}} h\|^2\right)dr
$$
对应的自伴算子。取两型域交，径向 $H^1$ 的零端迹要求反射奇部为零。型闭、稠密且同次。$d$ 上角特征值为二，$e,v,w$ 上为零。令 $\mathcal C,\mathcal S,\mathcal H$ 是归一余弦、正弦、三半阶变换，末者的核为 $\sqrt{2/\pi}(\sin(Mr)/(Mr)-\cos(Mr))$，也是 Hardy 平均减恒等作用于 $\mathcal C$，故酉。取
$$
  J_t=d\mathcal H-v\mathcal C,\qquad
  J_w=iw\mathcal S,\qquad J_\ell=-2d\mathcal H-e\mathcal C .
$$
核在 $M$ 正紧带上微分两次即证质量交织，三半阶像在零端为 $O(r^2)$，无额外边项。三列的 Gram 矩阵由 (2) 积分为 $\operatorname{diag}(D,D,5)$，$D=c_*+1$。三半阶参考支撑经 $J_t,J_\ell$ 保持，因为 $\mathcal C\mathcal H$ 是 $\int_r^\infty h(t)dt/t-h(r)$；正弦参考的支撑经 $J_w$ 同样保持。$J_t+J_\ell/2$ 还保持余弦参考支撑。真长度 $\lambda=r\sqrt K\le r$，故上述支撑上界继续成立。三列均交织伸缩，零长度无谱。因而对数伸缩下的三个乘子有对应的等距边值及正 Pick 核，这是半轴支撑和等距的直接结果，或见 08 [边界 (3)](../../20261211-ising-c4-08-even-spectrum/helicity/radial.md)。在 $d$ 的块上 $\lambda=r$，故 $u_t(1)=d$。

对 $G(g)=\rho(g(ry))$，径向梯度为 $\rho(y g'(ry))$。三点块的 $1,y,\partial_\varphi y$ 在 $L^2(\rho)$ 中按三项带权表示组成标准正交基，故把径向梯度平方与 $r^{-2}|\partial_\varphi G|^2$ 相加，恰为 $\rho(g'^2)-\rho(g')^2$。二点块用 $1,y$ 即可。缩放块上径向和角向梯度分别为 $a,\cos\zeta$ 乘同一份原二点律的 $y g'(ray)$ 平均，平方和仍是条件方差。这里各点按参数表示取梯度即可，即使两位置重合也不影响加权和。梯度有界，$|G-g(0)|\le r\|g'\|_\infty$，故实有界光滑且一阶导有界的乘子保质量型域，扩开乘积导数得全部二阶速度等号。$g(x)=x^2$ 时相同计算给 $4\kappa$，按型域交作截断。

为看清联络，将缩放块换成真长度。物理波 $f(r,\zeta)$ 映至 $a^{-1/2} f(\lambda/a,\zeta)$，令其等于 $\sqrt\lambda\,h(x,\zeta)$，$x=\log\lambda$。对数坐标下的质量型为
$$
 \int \big(a^2|h_x+h/2|^2+
              |\partial_\zeta(ah)+a'h_x|^2\big)\,dx\,3a^2da
$$
并按 $\theta$ 积分。在 $x$ Fourier 变量上，二次系数为一。记符号为 $\xi^2+2\xi C+A$。在 $\zeta$ 内部紧支光滑核上，$A$ 的二阶首项为 $-a^2\partial_\zeta^2$，$C$ 的一阶首项为 $-i aa'\partial_\zeta$。两者的对易子二阶首项系数为 $2i a^3a''=-2i a^4\ne0$。故即使取含该核的自伴实现也不强对易。非缩放块 $C=0$，特别有 $Cd=0$。

## 整体范数

令 $\sigma=\sqrt{\pi/2}$。由三列在辅助径向的表达，
$$
 \begin{gathered}
 Z=\sigma d/r,\qquad z=\sigma e^{-r}((1/r+1)d+v+iw),\\
 N=\sigma(1-\rho(e^{iry}))d/r,\qquad
 n=1-(1+r)e^{-r}.
 \end{gathered}
$$
$B=\Re\langle Z,N\rangle=\sigma^2$，因为 $dd$ 边缘为 $\beta$，其特征函数为 $(1+r)e^{-r}$，且 $\int n\,dr/r^2=1$。由同一条件概率上的两次独立抽样 $Y,Y'$，
$$
  J_0/B=\frac{\pi}{2}\,E_d |Y-Y'|,\qquad
            \|N\|^2/B=2-J_0/B .
$$
这里 $E_d$ 指按 $d$ 的平方谱权平均。上式来自 $\int(1-\cos(ry))dr/r^2=\pi |y|/2$。二点部分的绝对差均值为 $2/\pi$，因为二点均值零时与单样本绝对值均值相等。三点部分为 $6E|n_1n_2(n\times f)_3|=9/(4\pi)$，此处 $n$ 指三点模型的单位向量。确实固定 $n$ 后第三轴第三坐标的绝对均值为 $2\sqrt{1-n_3^2}/\pi$，给定 $n_3$ 后 $|n_1n_2|$ 的均值为 $(1-n_3^2)/\pi$，而 $(1-n_3^2)^{3/2}$ 的均值为 $3\pi/16$。故 $J_0/B=1+p/8=15/14$。对 $N$ 用二阶速度或直接分部积分，$\|\mathsf M N\|^2/B=\int E_d(1-|\rho(e^{iry})|^2)dr/r^2=J_0/B$。具体地 $Z$ 在开半轴上调和，先以两端平滑截断近似 $N$，零端用 $|1-\rho(e^{iry})|\le r^2/2$，无穷端用其有界性，消除截断导数代价。

由角特征值与伸缩方程，$\mathcal R v_1=\kappa z+D_r(D_r-1)v_1$。用 $D_r(D_r-1)=r^2\partial_r^2$ 展开即得
$$
 \frac{\mathcal R v_1}{2\sigma}
   =\frac{n}{r}d-\frac12(1-K)r^2 e^{-r}(v+iw).
$$
两项分属不同角块。$n/r$ 的普通平方积分及在 $-\partial_r^2+2/r^2$ 的能量都为 $1/2$，先用 $n'=re^{-r}$ 分部积分，再用该算子作用为 $(1+1/r)e^{-r}$。缩放块总权为十，$E(1-K)=2/5$，$E(1-K)^2=8/35$，$E|\partial_\zeta K|^2=24/35$。$r^2e^{-r}$ 的平方积分为 $3/4$，导数及除以 $r$ 后的平方积分各为 $1/4$。从而
$$
 \begin{aligned}
 \|\mathcal R v_1/2\|^2/B&=\tfrac12+\tfrac{10}4\tfrac34\tfrac8{35}=\tfrac{13}{14},\\
 \|\mathsf M\mathcal R v_1/2\|^2/B&=\tfrac12+\tfrac{10}{16}\tfrac{32}{35}=\tfrac{15}{14},\\
 \Re\langle v_1,\mathcal R v_1\rangle/B&=1+10\cdot\tfrac25\cdot\tfrac14=2 .
 \end{aligned}
$$
最后一式使用 $d\perp v,w$。这给出 (1)。

同样由辅助径向积分，
$$
 \frac{A_0}B=\frac{\|\lambda z\|^2}B=\frac D2,\qquad
 \frac PB=\frac{\|\lambda(D_r+1)z\|^2}B=\frac{D-1}2,\qquad
 \frac{Y_2}B=\frac{\|\kappa z\|^2}B=\frac{3D}2-\frac{23}7 .
$$
其中 $\|v\|^2+\|w\|^2=2D-1$，乘一次 $K$ 后损失 $4$，乘 $K^2$ 损失 $40/7$。所以 $5A_0/4-P/2-Y_2/4=15B/14=J_0$。02 伸缩积分稿 (2) 的角型值可直接按其 (4) 对 $v_1,z$ 分部取得，这里两者在辅助长度的真长度图域要求由显式波、$0<a<1$ 与 $\int a^{-2}\,3a^2da<\infty$ 给出。若改用 08 [全范数式 (2)](../../20261211-ising-c4-08-even-spectrum/norm.md) 的 $V$，由于 (2) 完全不变，08 [检验 (3)–(5)](../../20261211-ising-c4-08-even-spectrum/norm-test.md) 的计算仍给 $\Re\langle V,N\rangle/B=7/8$，因此不带质量窗的 $\|N-V\|^2=\|\kappa z/2\|^2$ 也成立。

**界限。** 这个模型仍不能满足每个质量窗上的范数相等。$d$ 的边缘 $\beta$ 有无穷三阶绝对矩，而 $(I-P_d)\kappa z$ 在质量平方域内，$P_d$ 是逐辅助长度向 $d$ 的投影。后一项唯一要额外检查的是缩放块的 $K=a^2$，其角算子像在最大弱导数型的自然边界条件下有界，因 $3a^2\cos\zeta\,\partial_\zeta K$ 在两端为零。故 08 [同号排除 (1)–(6)](../../20261211-ising-c4-08-even-spectrum/helicity/pair.md) 的矛盾适用。这里没有从 (1) 构造换轴算子。只凭同一组标量等式作消去，即使同时有 $Cd=0$，也会漏掉这个模型。

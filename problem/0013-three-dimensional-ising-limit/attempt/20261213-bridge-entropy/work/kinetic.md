# 低振子波必须跨过每一个位置切口

## 结果

用[两方向稿](stop.md)的实际磁切线 $X$，偶内部空间，$H=M^2$，真长度 $r=\Lambda$，静止转动 $J=MS$，$D=(1+H)^{1/2}$。采用[逐纤维转动][fiber]、[有限读数密度][rank]、[内部质量型][mass]、[弱零下界][weak]及各自候选上游。共同位置谱上 $P$ 是均值为零、方差为 $r^2$ 的概率，$G_f=P(f)$，$\mathbb E_v$ 表示以向量 $v$ 的平方谱质量积分。

**固定切口的质量比例。** 对任意预先给定的 $c\in\mathbb R$，令 $A=P((c,\infty))$。则
$$
     \boxed{\qquad
       \mathbf1_{A\in E}=0
       \quad\big(E\subset(0,1)\text{ 为 Borel 集},
                          \ \dim_{\rm H}E<1/5\big).
     \qquad}                                                       \tag{1}
$$
特别，$(0,1)$ 内没有谱原子。不要求 $P$ 在切口有任何空隙，亦不预设它离散。支撑穿过切口的连续部分是这里主要处理的情形。左右质量用同一个固定 $c$ 统计。此前[有限读数密度][rank]适用于光滑剖面，含空隙的质量比例可用光滑读数得到；阶跃不属于那组剖面。

**低能波的横向密度。** 令 $e$ 是实际振子 $(H+r^2)/2$ 的单位本征波，本征值 $\lambda<\lambda_*$，其中 $\lambda_*>1/2$ 是[弱零余量][weak]。以 $\rho(x)dx=\mathbb E_e P(dx)$ 表示抽一个位置的概率。密度由[位置零集稿][atom]及[单点层排除][one]给出。设 $I$ 是该概率支撑的最小闭区间，端点可无穷。则 $0\in I^\circ$ 且
$$
 \boxed{\qquad \rho^{-1}\in L^1_{\rm loc}(I^\circ).\qquad}          \tag{2}
$$
约定零值的倒数是正无穷。故在整个 $I^\circ$ 上几乎处处严格为正。对每个 $c\in I^\circ$ 有
$$
        \frac{\mathbb E_e P([c-d,c+d])}{d^2}\longrightarrow\infty,
        \qquad
        \sum_{n\ge n_0}
          \frac{4^{-n}}{\mathbb E_e P([c-2^{-n},c+2^{-n}])}<\infty .
                                                                    \tag{3}
$$
由 [03 半阶以下][low]，C 的每份反例平衡测度都必须在正测度集合上提供 $\lambda<1/2$ 的真实本征波。于是 (2)–(3) 约束所有这类反例，包括平均双迹谱非零者。这里排除了靠位置分布的细颈分隔低能读数的可能性，尚未排除有 (2) 的低能波。

## 1　稠密测试上的次一阶图

令 $1/2<s<1$。在每条切线上有稠密测试族 $v\in\operatorname{Dom}M^2\cap\operatorname{Dom}J$，使对每枚光滑紧窗 $f$，
$$
                \|D^{-s} JG_fv\|<\infty .                         \tag{4}
$$
这里可取一列 $s\downarrow1/2$ 的共同族。说明相对[多项式稿「两侧测试的加权自旋」][alg]的变动，该稿只在内部分解中写出了 $s=1$。在[逐纤维稿][fiber]的有限中心窗、紧局域推进 Gaussian 测试 $x_0$ 上，按 [02 混合稿 (1)、(3)][mix] 取指数 $s/2>1/4$，令 $\psi=H_f x_0$，则
$$
         (1+a)^{-s/2}N\psi,\quad (1+a)^{1-s/2}\psi
                               \ \text{为 Hilbert 向量}.
$$
$a,b$ 是光动量，$2ab=M^2+k^2$，$k$ 为横动量。混合稿两式的有限中心窗版本使用逐纤维稿列出的同一套 $dM$ 上盖、双代表和固定横壳估计。其四分之一阶阈值来自固定横壳的求和，有限段换元不改该幂。这里 (3) 只用紧支 $f$。各式允许换入有限个群导数后的 $x_0$ 及剖面导数，如多项式稿所用的测试族。

在 $b$ 正紧带，$(1+a)^{s/2}/D^s\le C_b(1+|k|)$。$k$ 移过 $N$ 产生的 $a\psi$ 由第二个图支付，移过 $H_f$ 只需剖面导数，故 $D^{-s}bN\psi$ 有界。用该稿 $J=bN+kB_0-aG_0$，$G_0=bY$，$B_0$ 为推进。中项照旧把 $k$ 移过剖面；末项用
$$
           D^{-s}a\le C_b\big((1+a)^{1-s/2}+k^2\big),
$$
$G_0\psi=H_fG_0x_0$，两次移过 $k$ 即可。此处保留了 $1-s/2$ 阶能量图，单靠质量半阶不够。再如逐纤维稿的「先拆回向量式」，对固定支撑上的剖面 Fourier 模加可和逆幂权，在几乎处处的 $(t,b,Y)$ 上得到内值图，平移剖面去掉 $Y$，选稠密族并换单位回指定切线，即得 (4)。此后不需要平均切线。

记
$$
 B(f,g)=P\big((xf'-f)g'-f'g\big)+P(f')G_g+P(g')G_f .
$$
对固定 $f$ 和任一有限光滑紧窗的实光滑柱函数 $W$，以 $B(f,W)$ 表示按导子延拓。由[多项式递推 (1)][alg]及逐纤维稿，
$$
 \mathbb E_v B(f,W)
    =2\Re\langle JG_fv,Wv\rangle
                  -2\Re\langle Jv,G_f Wv\rangle .
$$
由 (4) 其绝对值至多 $C_{v,f,s}\|D^s Wv\|$。与[一次抽样 (2)–(4)][pos]不同，此处允许 $Jv\ne0$，第二项用普通范数。由质量型平方乘子公式
$$
 \|M Wv\|^2=\Re\langle Hv,W^2v\rangle+\mathbb E_v\Gamma(W),\qquad
         \Gamma(G_g)=P((g')^2)-P(g')^2 ,
$$
多变量按梯度链式法则。只对固定有限参数使用等式，之后再估计各项。

## 2　远窗加权的小窗上盖

固定切口 $c$ 和 $f\in C_c^\infty(c,\infty)$，$F=G_f$。固定 $\delta>0$。对任意 $\beta<2(1-s)$，有
$$
                 \mathbb E_v\mathbf1_{|F|\ge\delta}
                  P([c-d,c+d])\lesssim d^\beta,\quad 0<d\le1 .      \tag{5}
$$
先以 $F^2$ 代指示，设已有指数 $b\ge0$，初始为零。取 $g=h((x-c)/d)$，$h$ 为固定光滑紧窗，$d$ 足够小使与 $f$ 分离。用 $W=FG_g$，则
$$
 B(f,W)=F^2 P(g')+F P(f')G_g+B(f,f)G_g .
$$
后两项有共同上界。概率 Cauchy 给 $\|Wv\|\lesssim d^{b/2}$，质量公式给 $\|DWv\|\lesssim d^{-1+b/2}$，因为落在 $g$ 的梯度只花 $Cd^{-2}\mathbb E_v F^2P(|h'((x-c)/d)|^2)$。故
$$
    \big|\mathbb E_v F^2P(h'((x-c)/d))\big|
                             \lesssim d^{1-s+b/2}.
$$
令 $h'=2\phi(2\cdot)-\phi$，其中 $\phi$ 为非负紧窗且在 $[-1,1]$ 至少为一。按二幂从固定尺度向下求和，因 $1-s+b/2<1$，先验可更新至 $1-s+b/2$，有限次得到 (5)。

## 3　横截质量比例

把共同谱限制在
$$
             F<-2\delta,\qquad G_{f'}>2\delta,\qquad r\le R .        \tag{6}
$$
取固定 $0\le L\le1$ 为 $F,G_{f'}$ 的光滑函数，前两条件成立时等于一，支在 $F<-\delta,\ G_{f'}>\delta$。选光滑 $a_d$ 在 $x<c-d$ 时为零，在 $[c+d,d^{-1}]$ 为一，中心过渡不减，导数至多 $C/d$，右端截到 $2/d$，右端导数至多 $Cd$。令 $A_d=G_{a_d}$。充分小的 $d$ 下
$$
              B(f,a_d)=-(1-A_d)G_{f'}+F P(a_d').
$$
在 $L$ 的支撑上，只要 $A_d\le1-\delta_1$，该式至多 $-\delta\delta_1+O_f(d)$。这一步使没有硬空隙时也能使用中心过渡，过渡处的正导数只会加强负号。

对 $\alpha$ 在 $(0,1)$ 任意固定紧段，取光滑实 $\Phi$，$0\le\Phi'\le1$，在 $|u-\alpha|\le2\epsilon$ 时导数为一，$|u-\alpha|\ge3\epsilon$ 时导数为零，$|\Phi|\le6\epsilon$。代 $W=L\Phi(A_d)$。导数落在 $L$ 时只花 $O(\epsilon)$。由 (5) 及平方乘子公式，
$$
 \|Wv\|\lesssim\epsilon,\qquad
 \|DWv\|\lesssim 1+d^{-1+\beta/2}.
$$
所以按 (4) 后的式子及符号，
$$
 \mathbb E_v L\mathbf1_{|A_d-\alpha|\le2\epsilon}
           \lesssim\epsilon+\epsilon^{1-s}d^{-s(1-\beta/2)} .
$$
另一方面 $|A-A_d|\le P([c-d,c+d])+d^2r^2$。取 $d=\epsilon^{6/5}$ 并用 (5) 控制第一项超过 $\epsilon/2$ 的谱质量，得
$$
 \mathbb E_v \mathbf1_{\text{(6)}}\mathbf1_{|A-\alpha|\le\epsilon}
   \lesssim \epsilon+\epsilon^{1-s}d^{-s(1-\beta/2)}
                           +d^\beta/\epsilon
   \lesssim_\gamma \epsilon^\gamma,\qquad \gamma<1/5 .             \tag{7}
$$
最后按 $\gamma$ 先选 $s>1/2$ 充分近 $1/2$，再选 $\beta<2(1-s)$ 充分近一。以小区间覆盖零 Hausdorff $\gamma$ 测度集，对稠密族得到零投影。

还要证明这些图表没有漏掉实质部分。取可数稠密的 $f$ 和正有理 $\delta,R$。若 $0<A<1$，但找不到 $f$ 同时满足 $P(f)<0$、$P(f')>0$，则在 $C_c^\infty(c,\infty)$ 上两线性泛函满足 $P(f')=kP(f)$，$k\ge0$。否则其二维像含有所需象限或为负斜率直线。因此 $P$ 在右半轴上必有密度 $Ak e^{-k(x-c)}$，有限非零性要求 $k>0$。这种事件本身就是零谱投影。事实上取三枚固定的不交非零光滑紧窗支在该半轴。读数全由 $(A,k)$ 两实参数光滑决定，像为三维 Lebesgue 零集；另一方面整个右半轴在支撑中，三窗线性组合在支撑上为仿射只能全为零，故[有限读数密度 (1)–(2)][rank]适用。此即 (1)。

## 4　低能波的截点容量

固定任一 $c\in I^\circ$。必有 $\Pr_e(0<A<1)>0$。当 $c\ge0$，条件概率均值为零排除 $A=1$，且 $\mathbb E_e A>0$。当 $c<0$ 同理交换方向。$r>0$ 和条件均值零还给 $0\in I^\circ$。

假设在 $c$ 的每个邻域都有 $\int \rho^{-1}=\infty$。可取光滑不减阶跃 $a_n$，从零过渡到一，过渡限在 $|x-c|<1/n$，且
$$
                       \int |a_n'|^2\rho\,dx\to0.                 \tag{8}
$$
具体在每段取 $q=\min(K,1/\rho)$，则 $\int q\to\infty$ 而 $\int q^2\rho\le\int q$。可先缩到段内紧集使积分仍任意大，再以非负光滑紧窗同时在 $L^1(dx)$ 和 $L^2(\rho dx)$ 逼近，除以其积分作为导数。

令 $A_n=G_{a_n}$，则 $A_n\to A$ 在 $e$ 的谱上几乎处处，因 $\mathbb E_eP(\{c\})=0$。对任意固定光滑 $\phi$，振子本征方程与质量型给
$$
 \tfrac12\big(\|M\phi(A_n)e\|^2+\|r\phi(A_n)e\|^2\big)
    -\lambda\|\phi(A_n)e\|^2
        =\tfrac12\mathbb E_e |\phi'(A_n)|^2\Gamma(A_n)\to0 .
$$
这里只用振子型测试 $\phi(A_n)^2e$，不要求 $He$ 普通可积。由普通范数收敛和型的下半连续，所有 $\phi(A)e$ 都有至多 $\lambda$ 的 Rayleigh 商。同一结论适用于任意有限线性组合。由 (1) 这给无限维试探空间，违反[弱零谱隙及低谱计数][count]在 $\lambda<\lambda_*$ 下的有限秩。故 (8) 的前提不成立。用有限子覆盖得 (2)。对二幂环带 $E_n=\{2^{-n-1}<|x-c|\le2^{-n}\}$ 用
$$
       |E_n|^2\le\left(\int_{E_n}\rho\right)\left(\int_{E_n}1/\rho\right)
$$
求和即得 (3)，任意半径以二幂比较。

(2) 实际利用了两种速度。质量型控制在切口改变权重所需的能量，转动混合交换子排除了该权重停在少数值上。若仅知道固定一枚光滑位置读数的密度，不能直接令窗趋于阶跃。本页尚未将这种局部正性升级为[四分之一 Hardy](stop.md)所需的长度方向动能下界。

[fiber]: ../../20261211-conformal-locality/marginal/fiber.md
[alg]: ../../20261211-conformal-locality/marginal/algebra.md
[rank]: ../../20261211-conformal-locality/marginal/rank.md
[atom]: ../../20261211-conformal-locality/marginal/atom.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[mix]: ../../20261211-ising-c4-02-entropy/audit/mixed.md
[weak]: ../../20261211-ising-c4-02-entropy/track/bridge.md
[count]: ../../20261211-ising-c4-02-entropy/track/volume.md
[low]: ../../20261211-ising-c4-03-even-channel/ray/below.md
[one]: ../../20261211-ising-c4-07-radial-comparison/commutator/exclude.md
[pos]: ../../20261213-single-source-dynamics/work/position.md

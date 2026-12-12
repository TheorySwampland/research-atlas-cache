# Laurent 核的原函数与扭度四的非负幂

本节把 [原函数式 (9)](primitive.md) 推广到每个在 $x\mapsto1/x$ 下不变的 Laurent 一形式，再加一个任意倍的基本核 $K(x)\,dx$。共同时间与热多项式均可保留全部常数。对 [第二幂的公共核](layer.md) 而言，所得原函数在上端点作一次、两次 $D=A\partial_A$ 仍只有 Laurent 前因子。

在 [小片对](pair.md)、[荷二胶子](fusion.md) 与 [标量原函数](primitive.md) 的谱约定下，扭度四的三个附着通道和荷二胶子共用一个小片乘子。去掉小片快度的负幂后，剩下的全部阶、全部长度可由上述原函数算出，模局部处方项。记 $q=g^2,\ Q=e^{-2\tau},\ A=e^{2\sigma},\ X=\log A$，这里保持 OPE 坐标。记这一批贡献为 $B_{2,\ge0}$，它属于 $[Q^2]\mathcal W_3$。结论为

$$
[q^L]B_{2,\ge0}\ \in\
 \sum_{\nu=-2}^{2} A^\nu\mathcal H_{\le 2L-1}
 \pmod{\mathcal P_2}.
\tag{1}
$$

$\mathcal H$ 用 $u_0=1/(1+A)$ 的 $0,1$ 调和多对数、$\log Q$ 和多重 zeta 值，常数权也计入。$\mathcal P_2$ 是 $A^\nu$ 乘 $X,\log Q$ 多项式之和，$|\nu|\le2$，见 [第二幂稿式 (4)](layer.md)。若直接使用下文的坐标有限部，式 (1) 无须取模。真实谱线与该有限部可能相差局部项。这里没有单独要求这批态服从整个余项的双软条件。

## 任意阶 Laurent 核

采用 [原函数稿式 (2)–(10)](primitive.md) 的 $X,Z$ 基和共同时间。为简洁，本节将其对偶字母 $b_*,n_*,a_*$ 写作 $b,n,a$，其中 $a=n-b$。两个热多项式可不同。所有标记等式均在该稿 $\mathcal B$ 的配对下使用。由
$$
n b^i n=b_i n,\qquad n a^i n=\tilde b_i n
$$
可在任何上下文中收缩。系数 $b_i,\tilde b_i$ 是共同时间的幂级数，取时间导数时也要微分它们。写 $\bar V$ 表示标记 $V$ 的逆序。令
$$
l=\frac1x-\frac1{x+A},\quad r=\frac1{x+A^{-1}},\quad K=l-r,
\qquad
\mathcal D M=\partial_xM+[M,b]/x+l nM-r Mn.
$$
在原函数稿的记号中 $\partial_x\mathcal B_M=\mathcal B_{\mathcal D M}$，且 $\mathcal B_n=2G$。

设所需核为
$$
\mathcal R(x,A)=f(A)K(x)+\sum_{m=1}^d s_m(A)(x^{m-1}-x^{-m-1}).
\tag{2}
$$
这正包含任意在倒数变换下不变的 Laurent 一形式的系数。令 $L_b,R_a$ 分别表示左乘 $b$、右乘 $a$，从 $m=d$ 递降至 $1$ 定义

$$
\boxed{\displaystyle
(m-L_b-R_a)Q_m=s_m n-
\sum_{j=1}^{d-m}(-1)^{j-1}
       \big(A^j nQ_{m+j}+A^{-j}Q_{m+j}n\big).
}
\tag{3}
$$

逆算子为 $\sum_{k\ge0}m^{-k-1}(L_b+R_a)^k$。每个 $Q_m$ 都可写成 $\sum_{i,j}q_{m,ij}b^i n a^j$。事实上，若大于 $m$ 的各项已有此形式，左乘或右乘 $n$ 后分别化为 $nF(a)$ 或 $G(b)n$，而逆算子保持这种单个中间 $n$ 的表示。明确记
$$
F_m(a)=\sum_{i,j}q_{m,ij} b_i a^j,\qquad
G_m(b)=\sum_{i,j}q_{m,ij}\tilde b_j b^i .
$$
于是 $nQ_m=nF_m$，$Q_m n=G_m n$。注意 $G_m$ 是标记，与双腿函数 $G(x)$ 不同。形式无穷和无歧义，因为每次把长度 $i+2$ 的块收缩到 $n$，系数至少耗去 $i+1$ 的时间权。按时间权加标记长度截断，逆算子和所有收缩都只需有限项。

定义
$$
\boxed{\displaystyle
M(x,A)= f+\sum_{m=1}^d
 \left[x^m Q_m+x^{-m}\bar Q_m
         -(-A)^mF_m-(-A)^{-m}G_m\right].
}
\tag{4}
$$
则
$$
\mathcal D M=\mathcal R\,n,\qquad
\partial_x\frac{\mathcal B_{M(x,A)}(x)}2=\mathcal R(x,A)G(x).
\tag{5}
$$

证明只需比较有理极部。先减去 $f$ 与 $fK\,n$。无穷远的 $x^{m-1}$ 系数中，$x^m Q_m$ 给 $mQ_m-bQ_m-Q_m a$，更高幂给 (3) 中移到左侧的和。由递推得到目标 $s_m n$。逆序同时交换 $x$ 与 $1/x$，得 $x^{-m-1}$ 系数为 $-s_m n$。也可直接展开 $l,r$ 在零点的 Taylor 正则部验证。移动的简单极点由
$$
nM(-A,A)=f n,\qquad M(-A^{-1},A)n=f n
\tag{6}
$$
消去。这两式仅用 $n\bar Q_m=nG_m,\ \bar Q_m n=F_m n$ 及上述两个收缩。原点的简单留数在减去 $f$ 后为
$$
-\sum_{m=1}^d(-A)^m[a,F_m(a)]=0 .
$$
故差没有极点并且在无穷远趋零。对一般 $A$ 的证明由连续性覆盖正实 $A=1$。取 $d=1,s_1=1$ 即还原 [原函数稿式 (8)](primitive.md)。

## 上下端点与两个外部导数

现在要求 $f,s_m$ 为 Laurent 多项式且分别只有 $|\nu|\le d,|\nu|\le d-m$ 的 $A^\nu$。式 (3) 保证 $Q_m,F_m,G_m$ 的 $A$ 次数也在 $|\nu|\le d-m$。因此上端点 $M(1,A)$ 的各项均在 $|\nu|\le d$。下端点取共同截断的幂对数常数项。上式的 $x^{-m}$ 只会提取 $H_r(A/x)H_{\operatorname{rev}s}(Ax)$ 的 $x^m$ 项。这一项是 $A^{-m},A^{-m+2},\ldots,A^m$ 各乘对数多项式与多重 zeta 值之和，因为两腿分别在无穷、零点展开。相乘后也不超出 $|\nu|\le d$。

还可去掉 $D,D^2$ 可能引入的 $A=-1$ 有理极点。为此只需增加条件 $f(A)=O((1+A)^2)$。置
$$
N(A)=M(1,A),\qquad V=\partial_x M(1,-1),\quad h=1+A.
$$
对上端点求 $D$，两腿的 $X,Z$ 各给 $1,-A/(1+A)$。所以作用在标记上的算子是
$$
\mathscr L N=D N+\{b-A n/(1+A),N\},
\qquad \{B,C\}=BC+CB .
\tag{7}
$$
外部显含的 $X$ 按通常乘法求导。由 (6) 在 $A=-1$ 的形式展开，
$$
nN=h nV+O(h^2),\qquad Nn=-h Vn+O(h^2).
$$
故 $\mathscr L N$ 无极点。再把 (5) 的标记等式先取 $A=-1$，后取 $x\to1$。右边为零，因为 $f(-1)=0$ 且 Laurent 部分在 $x=1$ 为零。左边用 $nN(-1)=N(-1)n=0$ 得
$$
V+[N(-1),b]-nV-Vn=0.
$$
另一方面
$$
\begin{aligned}
\left.\{n,\mathscr L N\}\right|_{A=-1}
 &=-nV+Vn+n b N(-1)+N(-1)b n+n^2V-Vn^2\\
 &=0
\end{aligned}
$$
由上一式分别在左、右乘 $n$ 得到。故 $\mathscr L^2 N$ 也无极点。这些等式仅在有理标记级数上取 $A=-1$，没有把 HPL 的实支移至其分支点。因 $A/(1+A)$ 在零点与无穷都有界，两个导数都保持原有 Laurent 次数范围。下端点只需普通 Laurent–对数微分，结论相同。

若 $G$ 是总权至多 $w$ 的共同时间与热乘子输出，上端点、下端点及两个导数的权至多 $w+1$。这是因为配对词的总长加常数权至多 $w+1$，标记及其时间系数只减少剩余权。微分对纯词删一字，对 Laurent 系数不增权。

## 扭度四的共同小片乘子

以下是条件性的物理应用。采用 [小片对稿](pair.md) 的矩阵规范、有限留数、同片支撑、无额外独立大腿热指数及中性相位约定。特别是 [1402.3307v1 附录 C](https://arxiv.org/pdf/1402.3307v1) 的小片源和 [1508.02987v2 附录 A.2](https://arxiv.org/pdf/1508.02987v2) 的代数因子要按该稿所述配套。采用 [原函数稿](primitive.md) 的完整交错正弦源、标准 BES 二次型与八边形终端，胶子采用 [1407.1736v1 附录 A](https://arxiv.org/pdf/1407.1736v1) 及 [移位稿](fusion.md) 校正的异号 Gamma 方向。所有等式逐阶使用大根
$$
x_{\rm Zh}(t)=\frac{t+\sqrt{t^2-4q}}2\sim t.
$$
这里 $t$ 是小片快度，与坐标 $x$ 和共同时间变量均不同。

记 $\mathcal M=\mathbb Q\mathbb M$，$\mathbb M$ 为完整 BES 逆矩阵。两条标量腿的标准源之和记作 $K_\Sigma,T_\Sigma$，后者已乘 $\Pi_{nn}=(-1)^n$。它们在相对移位 $j=1,2$ 恰为两条大费米子或荷一胶子腿的源之和，见 [原函数稿式 (12)](primitive.md)。小片源为
$$
k_{f,n}=\frac{\cos(n\pi/2)}{2n}
                \left(\frac{g}{x_{\rm Zh}(t)}\right)^n,\qquad
\tilde k_{f,n}=-\frac{\sin(n\pi/2)}{2n}
                \left(\frac{g}{x_{\rm Zh}(t)}\right)^n .
$$
其异常能量与动量分别为 $e_f=4g(\mathcal M k_f)_1$、$p_f=-4g(\mathcal M\tilde k_f)_1$。

剥去大对修正、裸传播和 [小片对稿式 (2)](pair.md) 的 $t^2 R(t)$，三个附着通道的共同乘子为
$$
\begin{aligned}
C(t)=\frac{x_{\rm Zh}(t)^2}{t^2}\exp\big[&
 -4 k_f^t\mathcal M K_\Sigma+4\tilde k_f^t\mathcal M T_\Sigma\\
 &-4k_f^t\mathcal M k_f+4\tilde k_f^t\mathcal M\tilde k_f
    +i X p_f-2\tau e_f\big].
\end{aligned}
\tag{8}
$$
向量上标 $t$ 表示转置。确实，四个跨对逆五边形的反对称相位抵消，一条大腿与两小腿的对称配对给 $-4 k_f^t\mathcal M\kappa_i+4\tilde k_f^t\mathcal M\widetilde\kappa_i$。小片测度与共轭逆五边形给第二行的自配对。根式相消，仅 $t^2$ 换为 $x_{\rm Zh}(t)^2$。该论证不需要把 BES 逆矩阵换成单位阵。它依赖上述小片混合五边形提案，未独立证明该提案的物理完备性。

### 荷二胶子也使用式 (8)

在相对移位 $j=3$，即标量快度 $r\pm 3i/2$，取 $t=r$。由 [移位稿式 (4)](fusion.md) 的内部格 $I_2=\{0\}$ 得
$$
\kappa_2=\tfrac12 K_\Sigma+k_f(r),\qquad
\widetilde\kappa_2=\tfrac12 T_\Sigma+\tilde k_f(r).
\tag{9}
$$
这两条源等式早于任何逆矩阵的使用。荷二共轭对与移位双标量的二次指数之差正是 (8) 中两个双线性项及两个自配对。两对的异常能量与总动量之差依次为 $2e_f,2p_f$。裸扭度差已经计入 $Q^2$。投影热源之差在整数移位为零，所以八边形因子等于一。两个初等因子之比为 $(1+(g/x_{\rm Zh}(r))^2)^{-2}=x_{\rm Zh}(r)^2/r^2$，见 [移位稿的初等因子推导](fusion.md)。这就逐阶证明荷二对与移位双标量相比的完整相对乘子亦为 $C(r)$。计算中标量先除去 Born 密度，再对相对修正作移位。

荷二的裸密度是 $r^2\mu_3(r)/8$，$\mu_3=4\pi^2\operatorname{csch}^2(\pi r)$。所以它在 $I_3$ 核上的插入恰为 $r^2 C(r)/8$，不需要真的加一个小片积分。可先在 $\mathbb R+i\eta,\ 0<\eta<1$ 的直线上展开。原荷二被积式在所过带内正则，避免了在 $r=0$ 逐项使用大根展开。

### 取所有非负幂

展开 $C(t)=1+c_1/t+c_2/t^2+\cdots$。直接由 (8) 得
$$
\begin{aligned}
c_1&=-2g(\mathcal M T_\Sigma)_1+2iq\,\mathcal M_{11}X,\\
c_2&=\tfrac12 c_1^2+
 q\left[-2+\mathcal M_{11}+(\mathcal M K_\Sigma)_2
                        +2g\tau\mathcal M_{12}\right].
\end{aligned}
\tag{10}
$$
第一条小片正弦源为 $-g/(2t)+O(t^{-3})$，第二条余弦源为 $-q/(4t^2)+O(t^{-4})$。因而 $-2q$ 来自 $x_{\rm Zh}(t)^2/t^2$，$q\mathcal M_{11}$ 来自小片自配对，$2qg\tau\mathcal M_{12}$ 来自小片能量。后者在自由逆核近似下消失。这里的非负幂指 $t^2 C(t)$ 的 $t^2,t,1$，有理矩阵 $R(t)$ 保持未展开。

令 $m$ 为两标量裸快度之和，局域对时 $m=2r$。置 $z=im$。对每个附着通道，$P_i(z)=\oint t^2 R_i(t)\,dt/(2\pi)$ 为 [小片对稿式 (4)](pair.md) 的二次多项式。保持大腿相对快度不变，对 $m$ 求导时，留数点和围道共同平移 $\delta m/2$。所以
$$
\oint t R_i(t)\frac{dt}{2\pi}=iP_i'(z),\qquad
\oint R_i(t)\frac{dt}{2\pi}=-2P_i''(z) .
$$
这里求导只用裸矩，$c_j$ 不参与。于是每一个通道的全部非负幂给出
$$
P_i(z)+i c_1 P_i'(z)-2c_2P_i''(z).
\tag{11}
$$
荷二另取 $P_3(z)=-z^2/32$，式 (11) 正是 $(r^2+c_1 r+c_2)/8$。

## 两个公共核的全长度公式

写 $H=2+J,\ J=A+A^{-1}$。记 [第二幂稿式 (6)](layer.md) 的两种核为
$$
\begin{aligned}
\mathcal R_1&=H K+1-x^{-2},\\
\mathcal R_2&=-\frac{H^2}{8}K
  -\frac{J+4}{8}(1-x^{-2})+\frac18(x-x^{-3}).
\end{aligned}
\tag{12}
$$
它们分别是三种大对的裸核之和和四个 $P_i$ 的二次系数在各自裸核上的和。具体地，三种附着的常数项与线性系数分别为 $-1/2,-1$，荷二没有这两项。二次系数分别为 $-5/(2(d_{12}^2+9)),-5/16,-1/2,-1/32$，其中 $d_{12}$ 为标量快度差。上述 $\mathcal R_2$ 正是该稿的 $P$。两种核都满足导数引理的条件，因为 $H=(1+A)^2/A$，相应的 Laurent 次数界为 $1,2$。

令 $\mathcal I_i[W]$ 表示给共同双标量相对密度与传播额外插入谱乘子 $W$，再以 $\mathcal R_i$ 作 $q\,\operatorname{FP}\int_0^1 dx$。精确定义是先按 [原函数稿式 (13)](primitive.md) 把含 $W$ 的整个谱修正分解成热多项式、共同时间导数和外部对数，再用 (3)–(5) 执行每个坐标积分，最后取时间导数。写 $\mathcal I_i=\mathcal I_i[1]$。令
$$
m_{\rm ph}=m-2g(\mathcal M T_\Sigma)_1,\qquad
\lambda=2q\,\mathcal M_{11}X,\qquad
W=c_1^2+4\big(c_2-c_1^2/2\big).
$$
于是 $m+c_1=m_{\rm ph}+i\lambda$。用 (11) 把非负幂的贡献分为两项。$\mathcal R_1$ 的乘子为 $-1/2-i(m+c_1)$，$\mathcal R_2$ 的乘子为
$$
-m^2-2m c_1-4c_2=-(m_{\rm ph}+i\lambda)^2-W.
$$
完整大对相位为 $\exp(iX m_{\rm ph})$，故 $im_{\rm ph}$ 由 $D$ 实现。得到
$$
\boxed{\displaystyle
B_{2,\ge0}
 \equiv(-\tfrac12-D+\lambda)\mathcal I_1
       +(D^2-2\lambda D+\lambda^2)\mathcal I_2
       -\mathcal I_2[W]
 \pmod{\mathcal P_2}.}
\tag{13}
$$
$\lambda$ 全部左乘，$D$ 固定 $\tau$。$\mathcal M_{11}$ 为尖点归一化 $\Gamma_{\rm cusp}/(4q)$。式 (13) 在使用 $j=1,2,3$ 各自的直线谱表示时是精确代数恒等式。与共同坐标有限部之差只需 [第二幂稿的越线论证](layer.md)，因为新乘子由相同源组成，未改变热极点位置。接触项在 $D$ 以及左乘 $X$ 下保持于 $\mathcal P_2$。

$W$ 仅含两个总源、BES 常数和显式对数，故仍由共同时间与热多项式产生。$[g^k]\lambda$ 的权至多 $k-1$，$[g^k]W$ 的权至多 $k-2$。这是因为 $\mathcal M$ 的 $g^j$ 系数权至多 $j$，每个大源同样计数，而 (10) 的 $g$ 与显式对数给出了所示的净差。由 (12) 及端点和导数引理即得 (1)。在最高两个长度，$W$、$\lambda^2$ 及 $\mathcal M_{11}-1$ 产生的额外项都消失，正好回到 [第二幂稿式 (5)](layer.md)。


## 剩余部分

式 (13) 保留了 $t^2C(t)$ 的全部非负幂，尚未加回 $t^{-k},\ k\ge1$。这些负幂在固定阶只有有限个。其最早可能出现的阶恰好与 [四个大粒子](four.md) 相同，均为 $q^4 Q^2$。具体地令 $z=x_{\rm Zh}(t)$，$t=z+q/z$。在 (8) 的自配对中先分离 $\mathbb M=1$ 的部分。由奇、偶投影的平方和，
$$
-4 k_f^t\mathbb Q k_f+4\tilde k_f^t\mathbb Q\tilde k_f
=-\log(1-q/z^2).
$$
因此
$$
t^2 C(t)=\frac{z^2}{1-q/z^2}\sum_{j\ge0}E_j z^{-j},
\qquad E_0=1,\qquad E_j=O(q^j).
\tag{14}
$$
最后一个界来自剩余指数。其余的自配对在第 $n,m$ 两模上有 $O(g^{n+m})$ 的核修正，交叉指数中大源第 $n$ 模从 $g^n$ 开始，非对角收缩只会增加次数。动量与能量在第一模另有一个 $g$，高模则还需非对角收缩。故 $z^{-j}$ 至少消耗 $g^{2j}$。按 $t^{-1}$ 展开，
$$
\frac1{1-q/z^2}\,(z^2,z,1)
=\big(t^2-q+O(q^3/t^4),\
      t+O(q^2/t^3),\
      1+O(q/t^2)\big).
$$
所以所有负幂均至少消耗 $q^3$，再乘全局的 $q$。此论证还说明在完整 BES 约定下 $c_1=E_1,\ c_2=E_2-q$。同阶起始本身不能证明两批之间有或没有消去。相对位移的局部项也还没有逐个确定。式 (13) 不能单独用作整个 $\mathcal W_3$ 第二幂或余项的全长公式。

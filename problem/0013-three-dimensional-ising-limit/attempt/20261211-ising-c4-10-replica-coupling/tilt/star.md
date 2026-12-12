# 固定星形图上同协方差噪声与三阶比较的限度

ising-c4-10 内部 tilt。这里给一项有限表反例。两层同律，读数始终用固定铁磁图的正线性组合，参数作统一光滑变化，协方差完全不变。在全部三阶变分非负的测试上甚至有 $0\le B\le R$。尽管如此，给定任意固定正强度的同协方差高斯噪声，$b/(p+d)$ 在两次递增奇函数复合上没有上盖。

**适用范围。** 本稿改变的是读数系数。它不实现三维最近邻模型中的几何伸缩，根也不是实际无限远端。没有反驳[主端噪声判据](../plane/noise.md)。它只限制用实轴正源、三阶正性和共同协方差直接推该判据所需上盖的尝试。

## 两层和固定参数族

一份图有中心公平符号 $\sigma$。对每个整数 $k\ge4$ 和每个 $i\ge1$，有一枚叶 $\xi_{ki}$，给定 $\sigma$ 后独立，$E[\xi_{ki}\mid\sigma]=m_k\sigma$，其中
$$
        m_k=\sqrt{1-1/k}.
$$
另有独立公平符号 $\zeta_{ki}$，与上述全部独立。只使用任意有限表，故可直接取有限零场铁磁星形图，边耦合为 $\operatorname{arctanh}m_k$，另加孤立站。各有限表相容，无需给无穷度中心使用 Gibbs 条件律。定义
$$
 \begin{aligned}
   a_k(s)&=2^{-k}\exp(k(\tanh s-1)),\\
   B_k(s)&=(1-a_k(s))/m_k,\qquad
   C_k(s)=\sqrt{1-(1-m_k^2)B_k(s)^2},\\
   X_{ki,s}&=a_k(s)\sigma+B_k(s)\xi_{ki}+C_k(s)\zeta_{ki}.
 \end{aligned}                                                       \tag{1}
$$
大写 $B_k,C_k$ 是系数。对实 $s$，三系数均严格正，且
$$
    E[X_{ki,s}\mid\sigma]=\sigma,\qquad
    K_{ki,\ell j}=E X_{ki,s}X_{\ell j,s}
                            =1+\mathbf1_{\{(k,i)=(\ell,j)\}} .
$$
各系数在共同复条带 $|\Im s|<\pi/4$ 内全纯有界，因 $\Re\tanh s\le1$，从而 $|a_k|\le2^{-k}$，根号内的第二项模小于一半。特别地，共同参数的任意固定阶导数有统一上盖。

取独立同律第二层 $Y$，中心记 $\tau$，另取独立中心高斯表 $Z$ 协方差为 $K$。固定 $\lambda\ge0$。按[主端复合稿](../plane/compose.md)把第二层整体翻号后写成和，令
$$
 \begin{aligned}
   A_G(s,r)&=E\big[\sigma G(e^r X_s+e^{-r} Y_{-s}+\lambda Z)\big],\\
   p(G)&=A_G(0,0),\quad d(G)=\partial_r A_G(0,0),\quad
   b(G)=\partial_s A_G(0,0).
 \end{aligned}                                                       \tag{2}
$$
这样 $B=2b,\ R=2(p-d)$，对应远端磁荷泛函由 $\mathcal L_X F=E[\sigma F]$ 代替。对递增 $G$，$p,d$ 非负。$p$ 用 FKG。$d$ 用两份相同图，给定逐站两份自旋乘积后，和表与差表各自的非零符号分别服从两张独立的零场倍键图。根差和坐标差的条件配对非负，且梯度只读和表及独立噪声即可。

## 实倾斜的显式式子

暂将标签缩为 $j$，省略零时参数。记 $m_j,a_j,B_j,C_j$ 为其所在块的四个数。对实向量 $h$ 置
$$
 \begin{aligned}
  A_j&=a_j h_j,\qquad y_j=B_j h_j,\qquad
  D_j=1+(1-m_j^2)\sinh^2 y_j,\\
  H_j&=A_j+\operatorname{arctanh}(m_j\tanh y_j),\qquad H=\sum_j H_j,\\
  M(h)&=E e^{h\cdot X}=\cosh H\,\prod_j\sqrt{D_j}\cosh(C_jh_j),\\
  L(h)&=\frac{E\sigma e^{h\cdot X}}{M(h)}=\tanh H .
 \end{aligned}                                                       \tag{3}
$$
条件于中心后直接相乘即得。每个 $s$ 下的 $L_s$ 同式。对非负 $h$，$H_j\ge c\min(h_j,1)$，且 $H_j\le h_j$，故
$$
                  L_s(h)\asymp \min(1,\textstyle\sum_j h_j)
$$
对所有 $s$ 和有限表一致。特别是任何两时刻都满足[有限高斯稿 (1)](gaussian.md#定理)所需的正实源严格比较，取足够大固定倍数减另一份即可。单窗方差和两根范数也统一，配分积上盖用有限图的共同实场差比较。

对指数 $G_h(x)=e^{h\cdot x}$，除以共同的 $E G_h(X+Y+\lambda Z)$ 后，$p,d,b$ 依次为 $L(h),D L(h)[h],\partial_s|_0 L_s(h)$。由 (3)，
$$
 \begin{aligned}
 \cosh^2 H\,D L(h)[h]&=\sum_j (A_j+m_j y_j/D_j),\\
 \cosh^2 H\,\partial_s|_0 L_s(h)
     &=\sum_j a'_j h_j(1-m_j^2)\sinh^2 y_j/D_j ,
 \end{aligned}                                                       \tag{4}
$$
其中 $a'_j=k a_j$。这些只需零附近的 Taylor 系数，噪声因子始终相同。

## 全部三阶正测试上的比较

在任意有限表上，若 $G$ 是多项式或光滑且前三阶导数至多多项式增长，且每份三阶偏导非负，允许重复指标，则
$$
                         0\le b(G)\le p(G)-d(G).                    \tag{5}
$$
以下先不加噪声。用 $h_i h_j h_k$ 乘一份非负紧支测度的 Laplace 变换，表示在 $G$ 上按该测度积分 $\partial_{ijk}G$。一次和二次同理。乘法时测度作卷积，因而三份一次、一次与二次的积，均给所需的三次测试。以下只用非负和。$\cosh u$ 和 $\sinh(u)/u$ 都是正测度的变换，$u$ 为某一 $h_j$ 的非负倍数。$\sinh u$ 可作一次，$\cosh u-1$ 可作二次，$\sinh u-u$ 可作三次，由 Taylor 积分余项即得。它们也适用于相应正测度因子的乘积。某个表达式可作一次的同时，未必能直接当零次正测度，下文逐项区分。

记
$$
         S_j=D_j\sinh(2H_j),\qquad T_j=D_j\cosh(2H_j).
$$
下文用单指标的显式式子
$$
 S_j=\sinh(2A_j)(\cosh^2 y_j+m_j^2\sinh^2 y_j)
                 +2m_j\cosh(2A_j)\cosh y_j\sinh y_j .
$$

现在从 $p-d-b$ 的母函数提出 $\prod_j\cosh^2(C_jh_j)$。由 (3)–(4)，剩余为
$$
 \tfrac12\sum_{\substack{I\\|I|\ {\rm 奇}}}
        \prod_{j\in I}S_j\prod_{j\notin I}T_j
      -\sum_j [A_jD_j+m_j y_j+
                a'_j(1-m_j^2) h_j\sinh^2 y_j]\prod_{\ell\ne j}D_\ell .
                                                                    \tag{6}
$$
这里不用逐项处理含五枚以上 $S_j$ 的乘积。若将三枚作为一次，其余 $S_j$ 不保证给出零次正因子。

对任意标签组 $J$，写 $H_J=\sum_{j\in J}H_j$，$D_J=\prod_{j\in J}D_j$，$S_J=D_J\sinh(2H_J), T_J=D_J\cosh(2H_J)$。$T_J$ 是两份同中心号的整组叶权平均。$D_J$ 是两份相反中心号的平均。此外 $S_J$ 是一阶正测试，而 $T_J-D_J$ 是二阶正测试，理由如下。令 $W^+,W^-$ 是分别在中心正、负时的一份叶读数表，先只用 $a\sigma+B\xi$，不加 $C\zeta$。它们可逐站用同一均匀数耦合使 $W^+\ge W^-$。再取一份独立耦合 $\widetilde W^\pm$。则 $S_J$ 是
$$
    \tfrac12 E\left[e^{h\cdot(W^++\widetilde W^+)}
                      -e^{h\cdot(W^-+\widetilde W^-)}\right],
$$
由沿非负线段积分得一次表达。$T_J-D_J$ 是同两端配对减去两种交叉配对的平均，由两条非负线段积分得二次表达。这一步亦包括多坐标的重复插入。

实际将 (6) 第一项写作 $S_{\rm all}/2$，不用逐项展开所有奇子集。对不交组 $J,K$，
$$
        S_{J\cup K}-S_J D_K-D_J S_K
                  =S_J(T_K-D_K)+(T_J-D_J)S_K .
$$
右边可作三次。二分归纳即把 $S_{\rm all}/2$ 化为单份 $S_j/2$ 乘其它 $D$ 的和，再加三次正测试。每个单份剩余为
$$
 \begin{aligned}
 &S_j/2-A_jD_j-m_j y_j-a'_j(1-m_j^2)h_j\sinh^2 y_j\\
 &\quad =D_j\big(\tfrac12\sinh(2A_j)-A_j\big)
          +[m_j^2\sinh(2A_j)-a'_j(1-m_j^2)h_j]\sinh^2 y_j\\
 &\qquad\quad +m_j[\cosh(2A_j)\cosh y_j\sinh y_j-y_j].
 \end{aligned}
$$
第一项显然可作三次。末项写成 $\cosh(2A_j)(\sinh(2y_j)/2-y_j)+(\cosh(2A_j)-1)y_j$。对中间一项要比较的是乘上 $\sinh^2 y_j$ 后的三次测度，不能单独从一枚均匀分布减去原点质量。省去下标，$\sinh^2(Bh)$ 是 $B^2 h^2$ 乘两个 $[-B,B]$ 均匀变量之和的变换。写其三角密度为 $w(t)=(2B-|t|)_+/(4B^2)$。$\sinh(2ah)$ 是 $2ah$ 乘 $[-2a,2a]$ 均匀律 $U$ 的变换。于是中间一项给出的三次密度恰为
$$
               B^2\big[2am^2(w*U)(t)-a'(1-m^2)w(t)\big].
$$
这里 $w*U\ge(2/3)w$。当 $|t|\ge2a$，在相应一侧 $w$ 凸，直接用 Jensen。当 $|t|<2a$，用 Lipschitz 常数 $1/(4B^2)$ 及 $E_U|u|=a$，相对损失至多 $a/(2B-2a)\le1/3$，因 $a\le1/16$、$B\ge15/16$。再由 $m^2\ge3/4$ 与 $a'(1-m^2)=a$ 得所需非负性。这就证明 $p-d-b$ 是三次正测试。

$b$ 的非负性由 (4) 乘回分母即可，每项为一枚 $h_j$ 乘 $\sinh^2 y_j$ 和若干零次正因子。

对多项式可逐个比较 Taylor 系数。对一般光滑测试，有限支撑分布的 Laplace 变换唯一，或用 Fourier 反演及紧支截断即可。最后先对固定 $Z$ 平移测试并取平均，三阶正性保留，故带噪声也成立。

## 归一伸缩响应也有完全单调性

在 (4) 取 $h=t f$，$f\ge0$，$t>0$。则
$$
               t^{-3}\partial_s|_0 L_s(tf)
            \quad\text{是 }t^2\text{ 的完全单调函数}.                \tag{7}
$$
只需在星形图上用[反号删除稿的有限图结论](../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性)。略去独立 $\zeta$ 部分，记中心场为 $\sum a_i h_i$、各叶场为 $y_i$ 的归一配分为 $M_0$。对单枚 $\xi_j$ 删掉它与中心之间的边，保留所有场，所得归一配分和中心方差分别为 $M_j',V_j'$。由 (3)，
$$
       V_j' (M_j'/M_0)^2=\cosh^2 y_j\prod_{\ell\ne j}D_\ell/M_0^2 .
$$
于是 (7) 是
$$
     \sum_j a'_j(1-m_j^2) B_j^2 f_j^3
        \left(\frac{\tanh y_j}{y_j}\right)^2 V_j'(M_j'/M_0)^2 .
$$
第一份括号是单站磁化除强度，$V_j'$ 是带场协方差，配分比是删边比，三者均关于 $t^2$ 完全单调。初始 $D L(tf)[f]$ 的完全单调性亦由协方差给出。故[射线稿 (4)–(8)](ray.md)的逐分位方向也保留。这里没有实际几何平面。

## 选取两侧极尾

固定 $\lambda>0$。对任一固定 $k$，只取该块的 $n$ 枚坐标，以下省 $k$。令 $\Phi,\varphi$ 为标准正态分布函数和密度，取
$$
    g_T(x)=\Phi(x-T)-\Phi(-x-T),\qquad
    G_{n,T,L}(z)=\tanh\left(\frac L n\sum_{i=1}^n g_T(z_i)\right).
$$
两种函数都奇且递增。先令 $n\to\infty$，再令 $L\to\infty$，最后令 $T\to\infty$。在这些迭代极限下，
$$
 \boxed{\quad
    p\longrightarrow \Phi(2a/\lambda)-\tfrac12,\qquad
    d\longrightarrow 2a\,\varphi(0)/\lambda,\qquad
    b\longrightarrow 2a'\,\varphi(0)/\lambda .
       \quad}                                                       \tag{8}
$$
其中 $a=a_k(0)>0$，$a'=ka$。故每个固定 $\lambda>0$ 都有
$$
      \sup_{k,n,T,L}\frac{b(G_{n,T,L})}{p(G_{n,T,L})+d(G_{n,T,L})}
                          =+\infty.                                \tag{9}
$$

证明把高斯写成 $Z_i=N_0+N_i$，各 $N$ 独立标准正态。给定 $\sigma,\tau,N_0$，在 (2) 中每个输入为
$$
 \begin{aligned}
    x+Y_\omega(s,r)+\lambda N_i,\qquad
    x&=A(s,r)+\lambda N_0,\qquad
    A(s,r)=e^r a(s)\sigma+e^{-r}a(-s)\tau,\\
    Y_\omega(s,r)&=e^r[B(s)\xi_i+C(s)\zeta_i]
                 +e^{-r}[B(-s)\xi'_i+C(-s)\zeta'_i].
 \end{aligned}
$$
$\omega$ 记录四枚卫星的符号。给定两中心时，每种记录的概率 $\pi_\omega$ 均正，和参数无关。取 $\alpha=\sqrt{1+\lambda^2}$，
$$
   u_T(x;s,r)=\sum_\omega\pi_\omega
          \left[
             \Phi((x+Y_\omega-T)/\alpha)
              -\Phi((-x-Y_\omega-T)/\alpha)
          \right].
$$
由条件独立，$n\to\infty$ 后在 (2) 中可将 $G$ 换为 $\tanh(L u_T(x;s,r))$。这也适用两种一阶导数，先固定 $T,L$，均值及其导数的样本平均有一致上盖，都可用大数定律。

对给定两中心，$u_T$ 关于 $x$ 严格递增，趋于 $\pm1$，记唯一零点为 $x_T(s,r)$。当 $L\to\infty$，条件于两中心，尚未乘 $\sigma$ 的平均值趋于
$$
                   2\Phi\big((A(s,r)-x_T(s,r))/\lambda\big)-1 .     \tag{10}
$$
两种导数也趋于 (10) 所示函数的相应导数。具体地，先对固定 $N_0$ 求导，$q=s,r$ 任一，导数为
$$
       L\operatorname{sech}^2(L u_T)
               [\,(\partial_x u_T)\partial_q A+\partial_q u_T\,].
$$
把 $N_0$ 密度换元到 $v=u_T(x;s,r)$，得到核 $L\operatorname{sech}^2(Lv)$ 乘
$$
  \left[\partial_q A+\frac{\partial_q u_T}{\partial_x u_T}\right]
                    \lambda^{-1}\varphi((x-A)/\lambda)
$$
在 $(-1,1)$ 积分。括号中的比值是 $\partial_q Y_\omega$ 的正权平均，故一致有界，在 $v=0$ 连续并等于 $-\partial_q x_T$。核在零点集中且总质量趋二，这证明了导数收敛。

现在只看 $s=r=0$。$\max Y_\omega=M=2(B+C)$ 和 $\min Y_\omega=-M$ 分别由全正、全负唯一取到，其他值与两端有正间隙，极端概率均严格正。对任意固定 $\delta>0$，$x=\delta$ 时来自 $+M$ 的正尾最终压过全部负尾，因为标准 Gaussian 尾偏移一个固定正距后比值趋零。$x=-\delta$ 同理。故 $x_T\to0$。在 $x_T$ 处，上述比值的权是两份 Gaussian 密度之和，全部非极端项的总权相对于两枚极端项趋零。两种 $\partial_qY_\omega$ 在极端项上都为零，因为两层卫星相同而变化相反。由隐函数求导 $\partial_q x_T\to0$。

最后 $A=a(\sigma+\tau)$，$\partial_r A=a(\sigma-\tau)$，$\partial_s A=a'(\sigma-\tau)$。代入 (10)，乘第一层中心 $\sigma$ 并对两枚中心平均，得到 (8)。由于 $\Phi(2a/\lambda)-1/2\le 2a\varphi(0)/\lambda$，(8) 的比值至少为 $k/2$，得 (9)。整个证明固定 $k$ 后才把表长和两种实参数送至无穷，并不需要对极端符号概率的一致下盖。

## 限到递增奇多项式

(9) 在[主端生成族](../plane/compose.md#三个系数)的有限坐标版本上仍成立。只须在每张固定的 $n,T,L$ 表上同时逼近 (2) 的三个数。

先在 $[-1,1]$ 上用偶多项式一致逼近 $\sqrt{(\tanh(Lx))'}$，平方并从零积分得递增奇多项式。函数和导数都一致逼近所需外函数。固定这样一份外多项式以后，用同一办法在一份足够宽的中心 Gaussian 测度下，以任意指定的高阶有限范数逼近 $\sqrt{g_T'}$。偶多项式的稠密性可由对偶证明。任一湮灭全部多项式的对偶函数乘 Gaussian 测度有全纯指数矩，全部导数在零处消失，故由 Fourier 唯一性恒零；对称化即得偶版本。

更具体地，取足够大的固定 $p>2$，内函数的导数多项式逼近误差 $e$ 在 $L^p(N(0,R^2))$ 内趋零。原点起的积分误差在 $x$ 处至多
$$
       C_R\|e\|_{L^p(N(0,R^2))}
             (1+|x|)\exp(x^2/(2pR^2)),
$$
由 Hölder 即得。每枚真输入是一份有界位移的方差 $2\lambda^2$ 的 Gaussian 混合。取 $R$ 充分大，误差及其导数都在每个所需的固定输入范数内趋零，先将 $p$ 取得大于这些阶数即可。由于 $\partial_q(A+Y_\omega)$ 一致有界，Hölder 传递外多项式及两种导数。于是可按所需精度选用内外两枚递增奇多项式，仍得无界比值。若要求导数处处严格正，可在两处再加任意小的正线性项。

## 排除的推理

本例用不固定数目的叶，可理解为同一份相容抽象表的不同读数。每块的单点方差、正源的实轴磁荷比较和 (5) 的常数都一致。(7) 也有单调方向。在这种条件下，逐点独立噪声换作固定倍的同协方差噪声仍不能仅从这些代数信息推出[主端 (1)](../plane/noise.md#判据)。真实问题还具有空间局部性、欧氏伸缩、聚类、同一切线的小尺度极限以及短点对消去等额外信息。本例没有这些性质。尤其是 $K$ 在不同点之间是正常数，任意多叶均听同一个中心。

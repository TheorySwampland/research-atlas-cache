# 从一阶反对称差直接得到无漂移

此处给出[局部端点证书](rigidity.md)中的一个充分条件。沿用 [07 的解析分块](../../20261211-ising-c4-07-radial-comparison/flow/map.md)时，以下条件可以取代[形式共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)和[形式势的实现](../../20261211-ising-c4-07-radial-comparison/drift/potential.md)。前两节为独立的有限维结论。第三节给出直接对分块导数作检验的方式。未从 Ising 格点验证该检验。

## 相对反对称差

令 $f:(\mathbb R^m,0)\to(\mathbb R^m,0)$ 为实解析芽，$Df(0)=0$。设存在 $C^1$ 矩阵场 $G$，$G(0)$ 的对称部分正定，并且在零的一个邻域内

$$
       \|G(x)Df(x)-(G(x)Df(x))^{\mathsf T}\|\le C|f(x)|.          \tag{1}
$$

**结论。** 有局部 Lipschitz 实函数 $H$、$C',a>0$ 和 $0<\alpha\le1$，使在充分小的球内

$$
\begin{split}
    |H(x)|&\le C' |f(x)|^{1+\alpha},\\
    H(x+f(x)+r)-H(x)&\ge a |f(x)|^2-C'|r|^2.                    \tag{2}
\end{split}
$$

第二行假定步的两端留在该球。可以先固定 $G(0)$ 的正定下界、$\|G\|$ 与 (1) 常数等，再缩球。没有要求 $f$ 的零点孤立，没有把 $f$ 当作解析函数的梯度。

**构造。** 记 $\omega=(Gf)\cdot dx$。由于 $DG$ 局部有界，(1) 等价于 $|d\omega|\le C_1 |f|$（允许换常数）。对 $0\le s\le1$ 取 [Valette，定理 3.4.1 及注 3.4.4](https://arxiv.org/pdf/2507.23622#page=102) 的锥收缩 $r_s$，控制非负函数 $\eta(x)=|f(x)|$。缩到小闭球后它是整体次解析函数，且满足 $\eta(x)\le C|x|$。于是

$$
\begin{split}
 r_0(x)=0,\quad r_1(x)=x,\quad |r_s(x)|=s|x|,\quad
 |f(r_s(x))|\le C_2 s|f(x)|,\\
 |r_s(x)-r_s(y)|\le C_2 s|x-y|,\qquad
 |r_s(x)-r_t(x)|\le C_2 |x||s-t|.
\end{split}                                                     \tag{3}
$$

末式沿定理中的表示 $r_s(x)=P(sP^{-1}(x))$ 使用 $P$ 的 Lipschitz 性和保半径性即可。也可只用该文注 3.4.2 将 $|f|$ 的图像和水平面一起收缩。图像点 $(x,|f(x)|)$ 到 $(x,0)$ 的像距至多为 $C_2s|f(x)|$。这时只须在第一行将保半径等式改为相应上盖。

定义 $H(x)=\int_{s\mapsto r_s(x)}\omega$。零点处由 (3) 有 $H=0$。设 $x,y$ 属小球，$L=\max(|x|,|y|)$。令 $z_t=(1-t)x+ty$，对 $R(s,t)=r_s(z_t)$ 的参数方形作 Stokes，得

$$
 \left|H(y)-H(x)-\int_{[x,y]}\omega\right|
   \le C_3 L |x-y|\sup_{[x,y]}|f| .                             \tag{4}
$$

确实 $s$ 方向 Lipschitz 常数至多 $C_2 L$，$t$ 方向至多 $C_2|x-y|$。为只用光滑三角形上的公式，可将参数方形分成 $N^2$ 个小方块，再各自沿同一条对角分成两块。把每个三角形的三个顶点先送到 $R$ 的像，再以仿射映射填充。每个像三角形面积至多 $C_2^2 L|x-y|/(2N^2)$。其上 $|d\omega|$ 至多为 $C_1 C_2\sup_{[x,y]}|f|+o_N(1)$，用 (3) 和一致连续性即可。内部积分相消，外边折线积分趋于四边的曲线积分，因为每段以起点处常一形式代替的误差至多为该段长度乘此段上的振荡。得到 (4)，同时证明 $H$ 局部 Lipschitz。

由 (4) 还得对球中任意可求长路径 $\gamma$，

$$
        |H(\gamma(1))-H(\gamma(0))|
                    \le C_4\int_\gamma |f|\,ds .                 \tag{5}
$$

用弧长参数分段作弦，取上和极限即可。现在对解析实函数 $P=|f|^2$ 使用 [Łojasiewicz 梯度不等式，Feehan 定理 1](https://arxiv.org/pdf/1708.09775#page=3)，即 $|\nabla P|\ge a_0P^\theta$，$1/2\le\theta<1$。若 $f$ 恒零则取 $H=0$ 即可。否则沿负梯度流至零集时，$P$ 不增，路长至多

$$
             \frac{P(x)^{1-\theta}}{a_0(1-\theta)} .
$$

这由 $-\frac{d}{dt}P^{1-\theta}\ge a_0(1-\theta)|\nabla P|$ 积分得到。取初点充分小，路长上盖保证整个流留在原球中，有限路长给极限点，且该点 $P=0$，否则导数严格有负上盖。将 (5) 用到这条路径，得 (2) 第一行，$\alpha=2(1-\theta)$。**使用梯度不等式的对象是已知解析的 $|f|^2$**。无需验证 $H$ 的解析性或可定义性。

置 $h=f(x)+r$。由 $Df(0)=0$，$D(Gf)(0)=0$，缩小球可使二者导数范数至多为所需的 $\epsilon$。从 (4) 得

$$
 H(x+h)-H(x)
    \ge (G(x)f(x))\cdot h-\epsilon |h|^2
                         -C_3L |h|(|f(x)|+\epsilon |h|).
$$

先用 Young 不等式处理 $(G(x)f(x))\cdot r$，再使 $\epsilon,L$ 足够小，即得 (2) 第二行。

## 一步和路径长度

假设实际离散状态写作 $z=(x,y_s,y_u)$。$x$ 在上节欧氏空间中，$y_s,y_u$ 各在实 Banach 空间内，采用和范数。局部转移满足

$$
\begin{aligned}
 x'&=x+f(x)+r,\qquad |r|\le\epsilon\|y\|,\\
 y_s'&=A_s y_s+e_s,\qquad y_u'=A_u y_u+e_u,\\
 \|e_s\|+\|e_u\|&\le\epsilon(\|y\|+|f(x)|),\qquad
 \|A_s\|,\|A_u^{-1}\|\le\gamma<1.
\end{aligned}                                                     \tag{6}
$$

在 $(6)$ 中 $\epsilon$ 可由缩球取得充分小。取 $v(z)=|f(x)|+\|y\|$，

$$
           E(z)=H(x)+\|y_u\|^2-\|y_s\|^2,\qquad p=1/(1+\alpha).
$$

由 $\|y_u'\|\ge\gamma^{-1}\|y_u\|-\|e_u\|$ 和 $\|y_s'\|\le\gamma\|y_s\|+\|e_s\|$，取 $\gamma<\gamma'<1$，得双曲部分的增量至少为 $c_\gamma\|y\|^2-C_\gamma\epsilon^2v(z)^2$。在不稳定项可先用 $\|y_u\|\le\gamma(\|y_u'\|+\|e_u\|)$ 再平方。结合 (2) 得

$$
 E(z')-E(z)\ge c v(z)^2,\qquad
 \max(|E(z)|,|E(z')|)^p\le C v(z),\qquad
 \|z'-z\|\le C v(z).                                            \tag{7}
$$

中间式用 $2p\ge1$、$v(z')\le C v(z)$ 和 (2)。在邻域内的任一固定点必有 $v=0$，故 $E=0$。由[端点标量证书](rigidity.md#局部端点的标量证书)的带号幂函数不等式，凡局部离散轨道均有

$$
         \sum_{i=l}^{m-1}\|z_{i+1}-z_i\|
             \le C\big(S_p(E(z_m))-S_p(E(z_l))\big).             \tag{8}
$$

尤其两端趋到该邻域的固定点时，两端距离趋于零。若有 [07 固定编码](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)将原格的两端同图表化且固定场编码单射，这就给[局部端点 (2)](../../20261214-absolute-magnetization/work/landing.md)。

## 直接检验分块的局部互易性

给出 (1) 的一个更具体的充分条件。令 $T$ 是局部实解析分块映射，$T(0)=0$，$A=DT(0)$ 紧。记 $U$ 为 $A$ 的单位圆上全部广义本征空间在实域的合并。它有限维。若有双线性型 $B_0$ 在 $U$ 上为正定内积，且

$$
         B_0(u,Av)=B_0(v,Au),\qquad B_0(u,Au)\ge0
                        \qquad(u,v\in U),                          \tag{9}
$$

则 $A|_U$ 为恒等，因为有限维非负自伴算子的全部本征值在单位圆上。这一步不要求先把本征空间认同为某个径向谱。若 $U=0$，(6) 直接由双曲分裂给出。

以下 $U\ne0$。用 $P$ 投到 $U$，以 $i$ 表自然嵌入，令 $F=T-\mathrm{id}$。补空间上的 $DF(0)$ 可逆。由解析隐函数定理取 $z(x)=ix+\psi(x)$，满足 $P\psi=0,\ \psi(0)=D\psi(0)=0,\ (1-iP)F(z(x))=0$。故

$$
               F(z(x))=i f(x),\qquad DF(z(x))Dz(x)=iDf(x) .        \tag{10}
$$

写一般状态为 $z(x)+y_s+y_u$，得到 (6)，正如 [07 长度稿 (4)](../../20261211-ising-c4-07-radial-comparison/drift/length.md)。第二行中的小项来自 $DF$ 相对于 $DF(0)$ 的变化及 $\psi(x)-\psi(x')$。

在约化图 $z(x)$ 的每一点，取 $C^1$ 变化的有界双线性型 $B_x$，只需它在 $\operatorname{im}Dz(x)\times iU$ 上有定义，原点在 $U$ 上等于 (9) 的内积。要求对 $J=Dz(x)$ 有

$$
 \left|B_x(Ju,DF(z(x))Jv)-B_x(Jv,DF(z(x))Ju)\right|
      \le C\|F(z(x))\|\,|u||v|.                                 \tag{11}
$$

取 $G$ 由 $u^{\mathsf T}G(x)w=B_x(Ju,iw)$ 定义。(10) 立刻将 (11) 化成 (1)。当 $B_x$ 对称且在两方向间都定义时，(11) 内的 $DF$ 可直接换成 $DT$。这把全阶形式共轭输入换成了局部的两次方向测试。

**依赖边界。** (11) 要对约化图邻域成立，不能只在 $F=0$ 成立。例取 $T(x,y)=(x+y^2,y-y^3)$，单位圆方向上 $DT$ 在每个固定点都是恒等，但 $\sum y_j^2$ 沿轨道可发散。事实上 $1/y_{j+1}^2-1/y_j^2=(2-y_j^2)/(1-y_j^2)^2$。从 $y_0\downarrow0$ 启动，总可走到横坐标前进固定小距离的首次时刻。整个轨道在一个小邻域内，两端趋于不同固定点。该例的反对称差是一阶而残量是二阶，说明只用固定点自伴性不够。实际临界原格能否构造满足 (9)、(11) 的 $B_x$ 仍须证明。

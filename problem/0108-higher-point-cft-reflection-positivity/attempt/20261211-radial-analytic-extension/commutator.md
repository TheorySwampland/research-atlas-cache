# 由局域双交换子控制场的能量截断

本节给出一个不依赖能隙或态数的算子估计。它把高能问题移到固定场自身的局域交换子。关键是在线性权 \(G=(L-D)_+\) 下取最大奇异向量，并把接近极值的性质在左右奇异空间之间传递三次。即使极值落在离截断点任意近的位置，估计中也不出现该距离的倒数。

## 设置与结论

在单场的径向 Hilbert 空间中，\(D\) 是非负能量，谱按重数局部有限。\(P=P_e\) 是沿单位方向 \(e\) 的平移升算子，\(P^\dagger=K_e\)，且 \(\|P{\bf1}_{[0,H]}(D)\|\le H+1\)，见 [局域标架估计](quadratic.md#两场几何及局域标架的代价)。取维数 \(\delta>0\) 的初级场在 \(e\) 的分量 \(F\)，按径向伴随取自伴组合。未涂抹的 \(F\) 先只作有限能量矩阵处理。用 \(\omega=E_i-E_j\)，初级 Ward 关系为

\[
 [P,F]_{ij}=(\omega-\delta)F_{ij}.
 \tag{1}
\]

这是沿径向的平移导数等于伸缩导数减去权重。它对自旋场的固定笛卡尔分量同样成立。

令 \(L\ge2\)，\(g\) 为固定、实偶、光滑紧支撑、积分一的函数，\(h(z)=\int g(t)e^{itz}\,dt\)。假设 \(B\) 是在有限能量域上对称的场涂抹，每一列都在 \(D\) 的定义域中，并且有

\[
 B_{ij}=h(s\omega)F_{ij}\quad (E_i,E_j\le L+1).
 \tag{2}
\]

可把角向涂抹取成到有限球谐次数的再生核，后文给出实现。这里的 \(h\) 表示 Fourier 变换。令

\[
 q_B(x)=\langle Bx,D Bx\rangle-
              \operatorname{Re}\langle Bx,B D x\rangle,\qquad
 Q=\max\left(0,\sup_{x\in{\bf1}_{[0,L)}(D)\mathcal H,\ \|x\|=1} q_B(x)\right).
 \tag{3}
\]

\(q_B\) 是 \([B,[D,B]]/2\) 的二次型，不要求未涂抹的场能作算子乘法。

**估计。** 有常数 \(c,C>0\)，使 \(0<s\le c L^{-2}\) 时

\[
 \|B(L-D)_+^{1/2}\|^2\le C L^{16}Q,\qquad
 \|\Pi F\Pi\|^2\le C L^{16}Q,\qquad
 \Pi={\bf1}_{[0,L-1]}(D).
 \tag{4}
\]

常数只依赖 \(g\) 和 \((1+\delta)/\delta\) 的上界。因正维幺正界，对固定 \(d\) 的全部正维初级场可统一选取。幂次没有优化。该估计在 \(Q\) 本身未知时还没有给出绝对能量界。

## 最大奇异向量

记 \(G=(L-D)_+\)，\(J=(D-L)_+\)。若 \(R=\|B\sqrt G\|=0\)，第一项立即成立。否则以下先把 \(B\) 和 \(F\) 同除以 \(R\)，仍用原符号，记 \(\epsilon=Q/R^2\)，即归一化后的二次型上界。只需考虑 \(\epsilon\le1/4\)。置

\[
 T=B\sqrt G,\qquad A=T^\dagger T,\qquad C_0=TT^\dagger,\qquad
 a(v)=\|(1-A)^{1/2}v\|,\quad b(x)=\|(1-C_0)^{1/2}x\|.
\]

\(T\) 为范数一的有限秩算子，两个正算子是收缩。恒有 \(a(T^\dagger x)\le b(x)\)、\(b(Tv)\le a(v)\)。在有限能量态 \(x\) 上，\(T^\dagger x=\sqrt G Bx\)，只需对称性。

对 \(v\in{\bf1}_{[0,L)}(D)\mathcal H\)，\(x=\sqrt Gv\)，用 \(D=L-G+J\) 展开 (3) 得

\[
 q_B(x)=\operatorname{Re}\langle Gv,A v\rangle
      -\langle x,C_0 x\rangle+\|\sqrt J\,Tv\|^2 .
\]

所以

\[
 b(x)^2+\|\sqrt J\,B x\|^2
 \le\epsilon\|x\|^2+\|Gv\|a(v).
 \tag{5}
\]

取单位向量 \(v\) 满足 \(A v=v\)，则 \(x=\sqrt Gv\ne0\)。令 \(a_*=\|x\|\)，保持它在估计中，绝不对它作统一下界假设。由 (5)，

\[
 b(x)\le\sqrt\epsilon\,a_*,\qquad
 \|\sqrt J Bx\|\le\sqrt\epsilon\,a_* .
 \tag{6}
\]

下一步取 \(z=T^\dagger x\)，\(y=\sqrt G z=G Bx\)。有

\[
 \|z\|\le a_*,\quad a(z)\le\sqrt\epsilon\,a_*,\quad
 By=C_0x,\quad \|By-x\|\le\sqrt\epsilon\,a_*,
 \qquad
 \langle y,Bx\rangle=\|z\|^2\ge(1-\epsilon)a_*^2.
 \tag{7}
\]

对 \(z\) 应用 (5)，得到

\[
 b(y)+\|\sqrt J By\|
 \le C\sqrt L\,\epsilon^{1/4}a_* .
 \tag{8}
\]

又 \(T^\dagger y=\sqrt G By\)，所以

\[
 \|T^\dagger y-Gv\|\le\sqrt{L\epsilon}\,a_*,
 \qquad
 a(Gv)\le C\sqrt L\,\epsilon^{1/4}a_*.
\]

对 \(Gv\) 应用 (5)，注意 \(\|G^2v\|\le L^{3/2}a_*\)，得到

\[
 b(Gx)\le C L\,\epsilon^{1/8}a_* .
 \tag{9}
\]

这就完成了三次传递。

## 几乎静止的两个向量

由 \(B G x=T Gv\) 及 \(C_0 y=T T^\dagger y\)，(7)–(8) 给出

\[
 \|B G x-y\|\le C\sqrt L\,\epsilon^{1/4}a_*.
\]

再由 \(C_0 Gx=T\sqrt G B Gx\)，\(B G y=T\sqrt G y\)，(9) 给出

\[
 \|B G y-Gx\|
 \le\sqrt L\,\|B G x-y\|+b(Gx)
 \le C L\,\epsilon^{1/8}a_*.
\]

令 \(P_+={\bf1}_{[0,L+1]}(D)\)。对 \(w=x,y\)，

\[
 [D,B]w=B G w-G B w+J B w .
\]

在 \(P_+\) 上 \(J\le\sqrt J\)。由上式、(6)–(8) 及 \(G Bx=y\) 得

\[
 \|P_+[D,B]x\|\le C\sqrt L\,\epsilon^{1/4}a_*,
 \qquad
 \|P_+[D,B]y\|\le C L\,\epsilon^{1/8}a_* .
 \tag{10}
\]

这些是有限矩阵元估计，左乘截断始终包含升一级所需的能量。

## Ward 关系排除静止

先用 (10) 估计三种有限矩阵配对。因 \(P\) 升一级、\(P^\dagger\) 降一级，\([D,B]\) 反对称，且 \(\|y\|\le\sqrt L\,a_*\)，有

\[
 \begin{aligned}
 |\langle y,[P,[D,B]]x\rangle|+
 |\langle y,[D,[D,B]]x\rangle|
   &\le C L^2\epsilon^{1/8}a_*^2,\\
 |\langle y,[D,B]x\rangle|&\le C L\epsilon^{1/4}a_*^2 .
 \end{aligned}
 \tag{11}
\]

例如第一项只需用 \(\|P^\dagger y\|\|P_+[D,B]x\|+\|Px\|\|P_+[D,B]y\|\)。

另一方面，在输入输出能量都小于 \(L\) 的矩阵元上，(1)–(2) 给出准确的移位等式

\[
 [P,[D,B]]_{ij}
 =(\omega-1)(\omega-\delta)
      \frac{h(s(\omega-1))}{h(s\omega)}B_{ij}.
 \tag{12}
\]

因为 \(P\) 升一级，交换子的两项内的 \(B\) 都取能量差 \(\omega-1\)。取 \(c\) 足够小，分母在 \(|\omega|\le6L\) 上远离零。置

\[
 E(\omega)=(\omega-1)(\omega-\delta)
       \left(\frac{h(s(\omega-1))}{h(s\omega)}-1\right).
\]

在该复圆盘上，\(|E|\le C_g(1+\delta)s L^2=:M\)。这项必须作加权估计，直接用 \(\|Bx\|\) 有可能损失 \(a_*\) 的一幂。

令 \(u=E_i-L,\ w=E_j-L\)，故 \(\omega=u-w\)。把 \(E(u-w)\) 按 \(u,w\) 展开。与 \(w\) 无关的部分在配对中为 \(\langle y,E(D-L){\bf1}_{[0,L)}(D)Bx\rangle\)，因 \(y=G Bx\)，其模至多 \(M\|\sqrt G Bx\|^2\le M a_*^2\)。余项的 \(u^j w^k\) 系数由双圆盘 Cauchy 估计至多为 \(M(3L)^{-j-k}\)。当 \(k\ge1\) 时，

\[
 \|B G^k x\|\le L^{k-1/2} a_*,
 \qquad
 \|G^j y\|\le L^{j+1/2}a_* .
\]

因此余项总贡献至多 \(C M a_*^2\)，与能级个数和最小间距都无关。

展开 (12) 的二次多项式，代入 (7)、(11)，并约去 \(a_*^2>0\)，得到

\[
 \delta(1-\epsilon)\le C(1+\delta)L^2\epsilon^{1/8}
                          + C_g'(1+\delta)sL^2 .
\]

令最后一项至多 \(\delta/4\)，即得 \(\epsilon\ge c' L^{-16}\)，证明 (4) 第一项。对 \(\Pi F\Pi\)，在 (2) 中乘 \(1/h(s\omega)\)，用 \(|\omega|\le 6L\) 上的解析幂级数及 \(\|[D,X]\|\le2L\|X\|\) 于该截断，得 \(\|\Pi F\Pi\|\le C\|\Pi B\Pi\|\le C R\)。此步也适用于 \(R=0\)。

## 用途

(4) 将点插入问题归到 (3) 的单侧上界。与只对一个能量本征态比较上、下跃迁不同，它不要求从迹再估计最大特征值，也没有用能隙截掉近等能的跃迁。局域涂抹及 OPE 对 (3) 的约束另见 [短时估计](short-time.md)。

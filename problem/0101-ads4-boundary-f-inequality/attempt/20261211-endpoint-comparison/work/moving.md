# 缩小区域上移动参照的相对熵尾部

## 问题

[临界切](critical.md)用临界球的角振幅作起点。[一阶转递](transport.md)还需要小帽校准。一个可能的实现是在半径 $r$ 的帽上，将半径 $\ell$ 的真实流态 $\rho$ 与**同一条流在球半径 $r$ 的临界态** $\sigma_r$ 比较，两者沿整张锥对齐。当 $r\downarrow0$ 时，后一个态本身也在改变。即使每个帽上的相对熵有限，且局域态的范数差趋零，也不能直接断言相对熵趋零。

本节给出一个严格判据。它只需要移动参照在每一尺度自己的帽上的单侧变化，不要求在大区域上计算两个很小半径的参照之比。所用谱参数仅在零附近的有限实区间，且不要求正阶 Rényi 矩。最后给出只用固定共同切口进行局部检验的条件。这里没有假定所有流都有这种表示。

## 下降代数和对数谱

取 $s=\log(r_0/r)\ge0$，一族递减代数 $\mathcal A_s$，一个局部正规态 $\rho$ 和移动参照 $\sigma_s$。在 $\mathcal A_s$ 上各态取忠实正规状态，$x\le s$ 时 $\sigma_x$ 可限制到 $\mathcal A_s$。也可只要求相邻尺度间的这些相容比较。用标准表示，令 $\xi_s$ 为 $\rho$ 的代表，记

$$
 A_s(x)=-\log\Delta_{\sigma_x\mid\rho;\mathcal A_s},\qquad
 \Phi_s(x,t)=\langle\xi_s,e^{it A_s(x)}\xi_s\rangle,\qquad
 D_s=D_{\mathcal A_s}(\rho\Vert\sigma_s).
$$

这里 $A_s(x)$ 的第一个下标固定区域，括号内的变量才改变参照。$\Phi_s(x,t)$ 不依赖所选标准表示。对数谱为实概率测度，$\langle e^{-A_s(x)}\rangle=1$。对任一参数 $u$，置

$$
 J_u(A)=\langle (e^{-u}+\exp(-A))^{-1}\rangle
           -\frac1{e^{-u}+1}.
$$

则 $J_u\ge0$，且固定两态限制到更小代数时它不增。这是相对 Tomita 形式的预解变分原理，也见 [Faulkner 引理 17 的证明](https://arxiv.org/html/2611.11920v1#S4)和[局部损失](https://github.com/TheorySwampland/ads-boundary-flow/blob/b38f4039355b664e14c8ad4c2687880e6c3a895c/research/ads4-boundary-f-inequality/work/localized-entropy-deficit.md)。由对数积分公式，

$$
 D_s=\int_{-\infty}^\infty e^{-u} J_u(A_s(s))\,du .
\tag{1}
$$

即使右边无穷，以下每个有限区间上的积分仍然有限。

给定 $R<N$，令 $h(x)=\log(1+e^x)$，定义

$$
 b_{R,N}(x)=h(x-R)-h(x-N)-h(-R)+h(-N).
$$

配对得到 $\langle b_{R,N}(A)\rangle=\int_R^N e^{-u}J_u(A)\,du$。为只使用有限模时间，选偶的非负 Schwartz 概率密度 $k$，其 Fourier 变换支在 $[-1,1]$。例如取一个实偶的光滑紧支频率函数的逆变换平方再归一化，频率支集半宽先取 $1/2$。令

$$
 B_{R,N}(x)=\int k(a)b_{R+a,N+a}(x)\,da .
$$

它仍给非负、对代数包含保序的数。$N\to+\infty$ 后再 $R\to-\infty$，由非负积分恢复 (1)。这份平滑不改相对熵本身。

## 定理

假定 $D_0<\infty$，各 $s\mapsto \langle B_{R,N}(A_s(s))\rangle$ 右上半连续，即右极限上界不大于当前值。假定存在非负连续可积函数 $m(s)$，使每个 $s>0$ 和充分接近 $s$ 的 $x<s$ 满足

$$
 \frac{\Phi_s(s,t)-\Phi_s(x,t)}{s-x}
    =it\,d_{s,x}+e_{s,x}(t),
 \qquad
 |d_{s,x}|\le m(s),\quad
 |e_{s,x}(t)|\le m(s)|t|\eta(|t|),\qquad |t|\le1 ,
\tag{2}
$$

其中 $\eta\ge0$ 且 $\int_0^1\eta(t)dt/t<\infty$。例如任意正 Hölder 指数都可用。只需对一幅固定的模时间窗，缩小时间窗时相应缩小 $\widehat k$ 的支集。又假定

$$
 \|\rho|_{\mathcal A_s}-\sigma_s|_{\mathcal A_s}\|\ \longrightarrow 0 .
\tag{3}
$$

则

$$
 \boxed{\quad D_s<\infty\quad(s\ge0),\qquad
                 \lim_{s\to\infty}D_s=0.\quad}
\tag{4}
$$

更准确地，令 $F_{R,N}(s)=\langle B_{R,N}(A_s(s))\rangle$，有一个与 $R,N$ 无关的 $C<\infty$ 使对 $s\ge S\ge0$，

$$
 0\le F_{R,N}(s)\le F_{R,N}(S)+ C\int_S^s m(u)\,du .
\tag{5}
$$

### 证明

采用 $\widehat f(t)=\int e^{-itx}f(x)dx$。因 $h''=[4\cosh^2(x/2)]^{-1}$ 是概率密度，$|\widehat{h''}|\le1$。对 $t\ne0$，

$$
 \widehat B_{R,N}(t)=
 -\widehat k(t)\widehat{h''}(t)
         \frac{e^{-itR}-e^{-itN}}{t^2}.
$$

常数项在比较两个概率测度时抵消。$B_{R,N}'$ 可积且 Fourier 支集紧。由先对一阶导数作 Fourier 反演、再积分，(2) 的线性项对两个期望之差商的贡献恰为 $d_{s,x}B_{R,N}'(0)$，绝对值至多 $m(s)$。余项的绝对值不超过

$$
 \frac{2m(s)}{\pi}\int_0^1 \frac{\eta(t)}{t}\,dt .
$$

此处可先用对称频率截断 $|t|\ge\delta$。对每个固定 $R,N$，$\widehat B_{R,N}$ 在零点仅有一个 $1/t$ 主项，去掉主项后的局部余项可积。主项的对称反演由 $\int_0^1\sin(tx)dt/t$ 的一致有界性控制。因此截断可在任意概率测度下取极限，未预设两测度有一阶矩。

由保序性，

$$
 F_{R,N}(s)-F_{R,N}(x)
 \le \langle B_{R,N}(A_s(s))-B_{R,N}(A_s(x))\rangle
 \le C(s-x)m(s).
\tag{6}
$$

令 $G(s)=F_{R,N}(s)-C\int_0^s m-\delta s$，$\delta>0$。由 (6)，每个 $s>0$ 左邻域内充分近的 $x$ 都满足 $G(s)<G(x)$。若 $G$ 在某个区间超过起点值，取任意略高于起点的水平，首次超过该水平的下确界处由右上半连续性至少达到该水平，左侧严格不等式矛盾。故 $G$ 不增。令 $\delta\downarrow0$ 得 (5)。

先放开 $R,N$，(5) 给 $D_s\le D_0+C\int_0^s m<\infty$。固定 $S$，把积分只取在 $[-K,K]$ 的外侧，两侧各用一次 (5)，便有

$$
 0\le D_s-F_{-K,K}(s)\le
 D_S-F_{-K,K}(S)+2C\int_S^\infty m(u)\,du .
\tag{7}
$$

由 (3) 及自然锥向量的 Powers–Størmer 界，$\langle(1-e^{-A_s(s)/2})^2\rangle\to0$。所以每个固定有限带 $F_{-K,K}(s)\to0$，因 $B_{-K,K}$ 连续有界且在零取零。对 (7) 先令 $s\to\infty$，再令 $K\to\infty$，最后令 $S\to\infty$，即得 (4)。这一步说明了仅凭低频或态范数收敛所缺的正是 (7)。

## 可用的充分条件

### 范数与单侧连续性

若每个固定大帽上的两态在更小帽的交代数上一致，则它们在小帽上的范数差趋零。因为递减的弱星紧单位球上的连续实线性泛函之上确界趋于交上的上确界。若另有

$$
 \|\sigma_y|_{\mathcal A_y}-\sigma_x|_{\mathcal A_y}\|
      \le\int_x^y a(u)\,du,\qquad x<y,\quad a\in L^1(0,\infty),
$$

那么与任意固定 $x$ 的 $\sigma_x$ 作三角比较即得 (3)。同一局部连续性和固定谱带的预解连续性给右上半连续。固定带时也可用相对 Tomita 预解及自然锥平方根界直接检验。若有共同非平凡中心，仍需逐项确认中心概率的收敛。

### 相对模轨道上的一次响应

在有限矩阵中，或满足下述 Duhamel 公式的共同表示中，令 $H_s(x)=\partial_x A_s(x)$。取

$$
 \sup_{|t|\le1}
 \|H_s(x)e^{it A_s(x)}\xi_s\|\le a(s),\qquad
 \big\| (e^{itA_s(x)}-1)\xi_s\big\|\le C|t|^\alpha ,
\tag{8}
$$

其中 $a$ 可积，$\alpha>0$，$x$ 从左充分接近 $s$。交换两个谱参数时不需交换两个对数。确切地，

$$
 \partial_x\Phi_s(x,t)
   =i\int_0^t
  \langle e^{-i(t-u)A_s(x)}\xi_s,
              H_s(x)e^{iu A_s(x)}\xi_s\rangle\,du .
$$

从两侧各减一次静态向量，得 $it\langle H_s(x)\rangle+O(a(s)|t|^{1+\alpha})$。沿 $x$ 积分就给 (2)。第二个界在 $\sup D_{\mathcal A_s}(\rho\Vert\sigma_x)<\infty$ 时可取 $\alpha=1/2$，因为 $\langle e^{-A}\rangle=1$ 控制负部，且 $|e^{itx}-1|^2\le 2|tx|$。实际应用也可以只在端点用左导数版本。充分条件是固定 $R,N$ 的导数能与 Fourier 配对交换，并在 $x=s$ 有同一界，这就直接给 (6) 的左上导数界。

在普通矩阵标准表示中 $A_s(x)$ 为左乘 $-\log\sigma_x$ 加右乘 $\log\rho_s$。式 (8) 首个范数因此只涉及 $-\partial_x\log\sigma_x$ 在将 $\rho_s$ 按参照模流短时旋转之后的二次矩。没有直接对真实态的谱对数求导。

### 为什么仅有均值不够

一个经典例子取独立二元变量 $X_j$，$j\ge1$，在真实态中成功概率 $p_j=2^{-j-2}$。取 $\mathcal A_n$ 为 $j\ge n$ 的尾代数。移动参照只将第 $n$ 个概率换成 $q_n=p_n\exp(-1/p_n)$。每对范数差至多 $2p_n$，甚至可和，固定参照在共同尾部的限制也完全相同。可是

$$
 D_n=1+(1-p_n)\log\frac{1-p_n}{1-q_n}\longrightarrow1 .
$$

还可让参照沿 $[n,n+1]$ 把对数差从 $n$ 号事件连续移到 $n+1$ 号事件。取光滑单调 $\theta$ 从零变到一，端点附近平坦。在该段以 $p_n\exp(-(1-\theta)/p_n)$、$p_{n+1}\exp(-\theta/p_{n+1})$ 替代这两个概率，下一段开始时才删去 $n$ 号变量。成功事件对均值的总贡献始终等于一，失败事件的均值总变差为 $O(p_n+p_{n+1})$。各段参照在范数中的总变差也只有这个阶。可见仅假定 $\langle H_s\rangle$ 可积不能替代 (2)。这不是物理反例。

## 在本题的位置

在边界 Minkowski 共形图中，球面流的局部尺度可写为 $(1+x^2/(4\ell^2))^{-1}$，这里 $x^2$ 是 Lorentz 平方。任意两个球半径的尺度在 $x^2=0$ 整张光锥上一致。用小球自身的临界态作参照，尺度差在共同切口处有一阶零点。这是相对于直接比较 UV 的有利处。短时相对模响应仍须由实际理论证明，不能从这个一阶零点本身推出。

若上述态系存在并满足判据，则热参照比较中待证的小帽上界只剩光滑球量和一次能量功。还要把它们和去墙次序、端点校准相接。当前没有从题设的光滑球面假设推出 (2)，也没有把一个小帽矩阵相对熵与一个独立的代数极限直接等同。

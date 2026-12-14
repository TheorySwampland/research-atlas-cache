# 逐动量严格流动、总谱质量及正的三腿核

## 1　结论

取题定原格任一实际切线。沿用[近对稿 (1)–(6)](flowjet.md)、[矩阵场序 (2)](matrixghs.md)、[磁轴解析和质量](fielddisk.md)、[真空谱比较](criticalfredholm.md)的候选条件，以下不需周期、固定点或单重性。设 $t>0$ 为均匀磁源，$m=p_X'(t)$，$\chi=p_X''(t)$，以
$$
  s=m^2,\quad g(R)=m,\qquad
  W_s(k)=\widehat C_t(k),\qquad W_0(k)=\widehat G(k),\qquad
  d_s(k)=-\partial_s W_s(k),\quad d\bar k=(2\pi)^{-3}d^3 k .
$$
$R$ 是唯一正解，$t M(R)\asymp1$，$\chi\asymp V(R)$，其中 $V(r)=r^3 G(r)$，[均匀轴 (4)–(5)](analyticsmooth.md)。$s$ 不是尺度流的对数时间。

**纸面候选定理。** 写 $r=R\wedge |k|^{-1}$，零动量取 $r=R$。有统一常数和 $\eta>0$ 使
$$
 \boxed{\begin{aligned}
  W_s(k)&\asymp V(r),\\
  d_s(k)&\ge c\, r^3 V(r)/V(R)>0,\qquad d_s(k)\le C R^3,\\
  \int d_s(k)d\bar k&=1,\qquad
     \int_{|k|>L/R}d_s(k)d\bar k\le C L^{-\eta}\qquad(L\ge1),\\
  W_s(k)&=\int_s^\infty d_u(k)\,du,\qquad
     W_0(k)=\int_0^\infty d_u(k)\,du\quad(k\ne0).
 \end{aligned}}                                                    \tag{1}
$$
特别，**每个**非零波数都有连续严格正的磁化平方分布 $d_s(k)ds/W_0(k)$，没有消失的球面。把高动量的下界写成 $c r^6G(r)/\chi$ 更清楚。它不是只有球壳平均的下界。

与有效作用的关系是，在均匀非零平台，把逆两点记作 $\Gamma_s^{(2)}(k)$。有
$$
     \partial_s\Gamma_s^{(2)}(k)=d_s(k)/W_s(k)^2
                        \ge \frac{c}{\chi G(r)},\qquad
     \int W_s(k)^2\partial_s\Gamma_s^{(2)}(k)d\bar k=1 .             \tag{2}
$$
这里取[真实平台展开](analytictower.md)的零阶反演对象。即使只定义平移不变响应的逆乘子，(2) 也独立成立。它给出带一枚零动量磁化腿的顶角在全部硬动量上的方向及下盖。

## 2　从一个局部导数取到整个迹

把原点磁化对两个磁源的负二阶导数写成
$$
             N_t(x,y)=-\kappa_{3,t}(X(0),X(x),X(y)).
$$
作为 $x,y$ 核，它非负且半正定。这两种正性都必要。第二种由[矩阵场序 (2)](matrixghs.md)在原格固定根或对根作正平均得到。分离核的分布极限无对角原子，由[近对 (1)](flowjet.md)的 $m(G(x)+G(x-y))$ 控制。用均匀源求导，
$$
    A_t(y):=\int N_t(x,y)dx=-\partial_t C_t(y),\qquad
    \widehat A_t(k)=2m\chi\, d_s(k)=N_t[e_k,e_k],\quad e_k(x)=e^{ikx}.
                                                                    \tag{3}
$$
双槽按复内积极化。第二式用三点对称和平移，把差 $y-x$ 固定后换锚。第一式可先取两枚局部窗，在均匀场紧段上积分导数，用[磁轴复盘](fielddisk.md)的树长界去掉大盒，再收窗。具体的绝对可积性也如下。将 $R$ 换成一，$m,\chi\asymp1$。三个点直径大时，若最短边有固定下界，先各自投影到小球，按三点分组用磁轴指数混合。若最短边小，改锚到最短边，用近对稿 (1)，直接以远点到两近点的二点指数尾控制。直径有界时用同一 (1) 的可积上盖。故 $N_t$ 在六维有指数尾，$A_t$ 在三维可积，$\widehat A_t$ 连续非负。$A_t$ 在零点外连续可用上述分离收敛和局部可积小球上盖。

由近对稿 (1)、(2)，若 $b=|y|\le R/16$，
$$
       0\le 2m\chi-A_t(y)=\int D_t(x,y)dx
                   \le C m\chi (b/R)^\eta .                        \tag{4}
$$
确实在 $|x|\le16b$ 付 $C m V(b)$，其外每档付 $C m V(l)(b/l)^\gamma$，在 $R$ 外还有指数尾，取 $\eta<\min(\gamma,3-2\beta)$ 即可。因此对 $\widehat A_t$ 乘趋于一的高斯截断、在位置作逼近恒等，单调收敛给 (1) 的总质量，再用宽度 $R/L$ 的高斯给尾界。未把连续场的对角自旋平方当成常数。

实际上有一个正迹一算子
$$
              \rho_t=N_t/(2m\chi)\quad\text{在 }L^2(dx)\text{ 上},
 \qquad
 \boxed{\qquad
        \rho_t(x,x)=C_t(x)/\chi,\qquad
        \widehat\rho_t(k,k)=d_s(k).\qquad}                         \tag{5}
$$
帽表示 Fourier 共轭到 $L^2(d\bar k)$。为证位置对角，固定 $x\ne0$，把 $x,y$ 当成近对，第三点是原点，按近对稿 (1)、(2) 有 $N_t(x,y)\to2m C_t(x)$。在避开原点的紧盒上压缩到逐细方块常数，迹趋于该对角积分。正性及稠密性给紧盒上的迹公式，再增大盒并去掉小孔。正型上盖由迹给，确定全空间唯一正迹类延拓。$N_t$ 的积分核为局部可积函数，且因 $2\beta<3/2$ 局部平方可积，去孔不改变原配对。动量对角用 (3) 和连续 Fourier 核，仍可作小块压缩。于是 (5) 同时耦合了位置的真实磁化率分布和动量的磁响应。

## 3　先控制 $W_s$

先在 $|k|R$ 大时比较 $W_s$ 和 $W_0$。取 $a=1/|k|$，$B$ 大且 $Ba\ll R$。在 $|x|\le2Ba$，
$$
                 0\le G(x)-C_t(x)\le m^2
$$
分别由 GHS 和 GKS，故光滑内截的误差至多 $C (Ba)^3m^2$。外部以二幂片、沿 $k$ 分部 $j$ 次，任一核的 Fourier 尾至多 $C_j B^{3-j} V(a)$，$j>3$。这里用[任意阶差分 (3)](flowjet.md)在互离壁上付 $C_j l^{-j} G(l)$，$l\ge R$ 对 $C_t$ 改用半径 $cR$ 和指数混合，吸收多项式。真空外尾按同一光滑分片的分布意义。先固定 $B$ 再增大 $R/a$，得
$$
       W_s(k)=W_0(k)+o(V(a)),\qquad W_0(k)\asymp V(a)
                    \qquad (|k|R\to\infty)
$$
一致成立。$|k|R$ 有界时，上界是 $\chi$，充分小时二阶矩和 $1-\cos u\le u^2/2$ 给下界 $\chi/2$。其余紧段改到 $R'=c R$，取 $c$ 固定充分小，用 (3) 的非负性从大场比较回来，仍有同阶下界。这证明 $W_s$ 双边式。$R\downarrow0$ 时 $W_s\le\chi\to0$，反向端点由高动量比较给出，故 (3) 积分得到 (1) 末行。

## 4　重点是不能让某一动量完全避开耗散

单靠 (4) 和正性只能分档。为得逐点下盖，取光滑非负偶概率窗 $w$ 支于单位球，$w_b(y)=b^{-3}w(y/b)$，$b=\delta r$。$\delta$ 充分小而固定。由 (1) 的近对分解，即[近对稿 (1)](flowjet.md)，
$$
  N_t[e_k,w_b]
      =m W_s(k)(1+\widehat w(bk))-
                  \int e^{-ikx} D_t(x,y) w_b(y)\,dx\,dy .           \tag{6}
$$
末项绝对值是 $O(m V(r)\delta^\eta)$。为免误解，这里估计的是振荡积分。$|x|\le 16b$ 仍用 $C m V(b)$，$16b<|x|\le r$ 按 (4) 的档求和。当 $r=R$ 外面用指数尾。当 $r<R$，在 $r$ 外用光滑过渡和[近对导数 (2)](flowjet.md)沿 $k$ 分部四次，$l$ 档至多
$$
                C m V(l)(b/l)^\gamma(r/l)^4 ,
              \qquad r\lesssim l\le R .
$$
$R$ 外以 $R$ 作微分长度并用指数尾。所有项可和，得所称误差。于是 $|N_t[e_k,w_b]|\ge c m V(r)$。另一方面，GKS 给
$$
                 0\le N_t[w_b,w_b]\le C m G(b)\le C_\delta m G(r).
$$
正核的 Cauchy 不等式给
$$
          2m\chi\,d_s(k)\ \ge\ c\, m V(r)^2/G(r).
$$
这就是下盖。上盖用 $|\widehat A_t(k)|\le\int A_t$，换 $R=1$ 后由第 2 节一致有界。至此 (1)、(2) 全证。

第 4 节用到完整的三点核。将矩阵 GHS 先对根求和，单独保留两点谱的单调性，就失去了把一枚硬平面波同更窄磁窗作 Gram 比较的手段。

## 5　对有效作用动量曲线的附加约束

(5) 给出包含零动量梯度项的全谱估计
$$
    \boxed{\qquad
     \int |\nabla_k\sqrt{d_s(k)}|^2 d\bar k
          \le \frac{\int |x|^2 C_t(x)\,dx}{\chi}
          =12\chi Z_X(m).\qquad}                                   \tag{7}
$$
取正迹算子的单位向量谱分解，$\sqrt{d_s}$ 是加权 Fourier 向量在每点的范数，范数微分的平方至多向量梯度平方。后者经 Plancherel 和 (5) 即右侧。$Z_X$ 是[有效作用梯度项 (1)](analyticgradient.md)。这里还有严格且一致的差额。确实等号令该向量除以模后为动量常向量，因 $d_s$ 连续处处正，可在每个紧集取弱导数。这会使 $\rho_t$ 秩一。秩一时连续分离核满足 $|N_t(x,y)|=2m\sqrt{C_t(x)C_t(y)}$。固定非零 $x$ 使 $C_t(x)>0$，送 $y\to0$，左边由 (1) 的近对上盖有界，右边发散。

说明一致差额。尺度规到 $R=1$。若差额趋零，取紧性子列。$t$ 在正紧段，分离核随切线和剂量收敛，由磁窗收敛、实场赔率截断和第 2 节的可积上盖，$\widehat\rho_t$ 的核及任意固定阶动量导数在紧集一致收敛。对每个动量紧球，差额密度
$$
  \left.\nabla_k\cdot\nabla_l\widehat\rho_t(k,l)\right|_{l=k}
                              -|\nabla_k\sqrt{d_s(k)}|^2
$$
非负且一致收敛。第一项用 (5) 对坐标乘法后的正算子取动量迹，或直接作局部 Fourier 向量微分。极限每个球的差额均为零，违反刚证的严格性。因此 (7) 右侧可以再乘一个统一的 $1-c$。该差额在固定点也存在，不能认作应力迹的平方。

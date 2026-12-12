# 旋量圆盘的临界阶与紧性

Lacia。沿用[真实磁测试 (1)–(5)](spinor.md)、[单轴存留 (1)–(3)](survival.md)、[标量纤维 (1)–(5)](scalar.md)及各自候选输入，另用 t16x [推进极限 (4)][ray]，t16y [逐向传播 (1)–(5)][tube]。以下仍在题定实际切线族、最小指数的二点逆权直积分中。$P$ 是全方向共同上谱，$Q=b(Y^2+\Lambda^2)$ 是一根光轴的荷，$\delta=d-1/2$。$T G=pV(G)$，$p$ 只取 $P\le1$ 内的先积分系数。灵感来自 02 [固定角的单轴逼近][axis]。这里输入和角度可同时变化。

## 判据

对任意 $0<r<1$，记 $\mathcal D_r^\delta$ 为 $C_c^\infty(D_r)$ 中翻号偶的函数在 $H^\delta(\mathbb R^2)$ 内的闭包。则
$$
 \boxed{\begin{aligned}
     &T:\mathcal D_r^\delta\longrightarrow p\mathcal L
                          \quad\text{有界},\\
     &T\text{ 紧}\quad\Longleftrightarrow\quad
          p_Q=0\quad\Longleftrightarrow\quad B=\infty .
 \end{aligned}}                                                       \tag{1}
$$
因此只要**一枚**固定内圆盘上的临界映射不紧，即可在该紧不变集上排除无穷多个固定阶的极点系数恒一。尚未证明这个不紧性。半径必须有余量，常数可依赖 $r$。有界性不用先知道 $B$ 有限，也不要求磁幂精确成立。$B<\infty$ 的方向已由[单轴下盖 (3)](spinor.md)给出。

## 一枚频格与两方向的半径

先看一根旋量频率轴。第一坐标为 $u$，垂直坐标为 $v$，零质量锥上 $b=u^2,a=v^2,k=2uv$。固定
$$
        r_1,r_2>0,\qquad r_1^2+r_2^2<1 .
$$
固定 $\alpha,\beta_0$ 光滑紧支于 $(-r_1,r_1),(-r_2,r_2)$，记其一维酉变换为 $\chi,\psi$，核为 $\pi^{-1/2}e^{-2iux}$。目标是有两枚频率中心的偶测试 $G_N$，
$$
            \widehat G_N(u,v)
        =\chi(u-N)\psi(v)+\chi(-u-N)\psi(-v),\qquad N\ge1 .
$$
取 $r_2<c<c'<1$，$r_1^2+(c')^2<1$。有一枚固定的偶测试 $G_*$ 支于 $D_c$，使
$\widehat G_*(1,v)=\psi(v)$。例如取足够窄的横窗 $\eta$，一维酉变换满足 $\widehat\eta(1)=1,\widehat\eta(-1)=0$，用 $\eta\otimes\beta_0$ 及其同时翻号之和。两枚评价在任一开段上线性无关。写
$$
 \begin{aligned}
      \Gamma&=V(G_*),\qquad W_t=\mathscr U_t U_t,\qquad t=\log N,\\
      D_N(b)&=\chi(\sqrt b-N)+\chi(-\sqrt b-N),\\
      Z_N(\xi)&=N^d D_N(b) W_t^* \xi .
 \end{aligned}
$$
这里 $\xi$ 是物理向量。若 $\xi$ 在共同有限带内且 $\sqrt Q\le c'$，则对所有充分大 $N$，$Z_N(\xi)$ 在 $P_1$。若 $\xi$ 的全部先积分系数为零，还有 $p Z_N(\xi)=0$。

确实 $W_t^*$ 保持 $Q$，把反向荷的平方根支撑上端降为 $1/N$ 倍。$D_N$ 是 $\sqrt b$ 的偶 Schwartz 乘子，Fourier 原像支于 $[-2r_1,2r_1]$。按逐向传播，$Q$ 上端不变，反向荷的平方根上端至多增加 $r_1$。由[两向预算][ray]的 (4) 取推进参数零，
$$
      P\ \le\ (c')^2+(r_1+C_\xi/N)^2<1
                    \quad\text{在所得支撑上}.                       \tag{2}
$$
$C_\xi$ 可用原共同带的平方根上端。逐个 Taylor 次数只需有限项，故全零性质保持。对 $\Gamma$，锥上 $W_t^*$ 的代入是 $(u,v)\mapsto(u/N,v)$，另乘 $N^{-d}$，见[欧拉式](survival.md#零质量锥上的欧拉式)。于是
$$
 \boxed{\begin{aligned}
    T G_N&=pZ_N(\Gamma)+T E_N,\\
    \widehat E_N(u,v)&=\chi(u-N)\big(\psi(v)-\widehat G_*(u/N,v)\big)\\
       &\quad+\chi(-u-N)\big(\psi(-v)-\widehat G_*(-u/N,-v)\big).
 \end{aligned}}                                                      \tag{3}
$$
第一行是同一 $P_1$ 内比全部系数。$E_N$ 的原像支于 $|x_1|\le r_1+c/N,\ |x_2|\le c$，对充分大 $N$ 在一枚固定内圆盘。对所有 $A<\infty$ 有
$$
       |\widehat E_N(u,v)|\le C_A N^{-1}
          \sum_{\pm}(1+|u\pm N|+|v|)^{-A}.
                                                                    \tag{4}
$$
用 $\widehat G_*(1,v)=\psi(v)$、横导数关于 $v$ 一致快降及中值定理。

## 允许所有中心的平方和

将上式作旋转，使第一轴沿任意方向 $e$。在物理空间用对应的二倍角转动，$\Gamma$ 和下文的逼近向量都一起转动。取一份固定正间距平面格子，$\ell=Ne$ 为非零格点，$N=|\ell|$。在以下和式里只取 $N\ge1$，允许任意子集和有限复系数 $a_\ell$，各窗口固定。用下标 $\ell$ 表示转到此方向后的量。

记 $\xi$ 的外表示为 $\xi(b,k)$，范数按 $db\,dk/b$，内部含逆权直积分。令
$$
 \mathcal A(\xi)=
     \|(1+a)^2\xi\|
        +\sup_{1/2\le b\le 2}
               \|(1+a)^2\xi(b,\cdot)\|_{L^2(dk;\mathcal K)},
                 \qquad a=(k^2+M^2)/(4b).
$$
上确界按本质上确界。则
$$
 \boxed{\begin{aligned}
   \left\|\sum_\ell a_\ell Z_\ell(\xi)\right\|^2
                  &\le C\mathcal A(\xi)^2\sum_\ell N^{2\delta}|a_\ell|^2,\\
   \left\|\sum_\ell a_\ell T E_\ell\right\|^2
                  &\le C\sum_\ell N^{4\delta_+-2}|a_\ell|^2 .
 \end{aligned}}                                                      \tag{5}
$$
第二行只取 (3) 合法的尾段。这里 $\delta_+=\beta-1/2<1/4$。第一行不要求投影后的各项再有物理频率定位，先作和再投影即可。

为证首行，在物理能量动量谱上给每一点选无号平面向量 $\zeta$，其长为 $\sqrt E$，角为物理动量角的一半，动量零时任取。以 $\operatorname{dist}_\pm$ 表同时允许正负的距离。在格点所用标架内，
$$
      \operatorname{dist}_\pm(\zeta,\ell)
          \le C\big(\sqrt a+|\sqrt b-N|\big).
$$
确实若 $\vartheta$ 为物理动量与选定轴夹角，$E\sin^2(\vartheta/2)\le 2a$，且 $|\sqrt E-\sqrt b|\le\sqrt a$。第一式即由 $a=(E-|\mathbf p|\cos\vartheta)/2$ 分 $\cos\vartheta$ 两号得到。先在每点用权 $(1+\operatorname{dist}_\pm)^4$ 作 Cauchy，倒权格和一致有界。只须估计单项的带权范数平方。

把 $W_t^*$ 撤回，输出 $a$ 与原 $a$ 相同，输出 $b$ 为原 $b$ 的 $N^2$ 倍。这一步用物理直积分的酉，不要求逐条切线对伸缩固定。单项平方至多为
$$
       C N^{2d}\int_0^\infty
          \frac{\|(1+a)^2\xi(b,\cdot)\|^2}
                         {(1+N|\sqrt b-1|)^6}\,\frac{db}{b} .
$$
在 $[1/2,2]$ 用 $\mathcal A$ 的第二项得 $O(N^{2d-1})$，其余用第一项得 $O(N^{2d-6})$。即得所需的 $2\delta=2d-1$。次行在旋量平面上对 (4) 用同一加权 Cauchy，随后应用[粗界 (2)](spinor.md)。它给从 $\ell^2(N^{2\delta})$ 到目标的紧误差。

## 先逼近再作整列升频

$\mathcal A(\Gamma)<\infty$ 由[提升 (2) 后](spinor.md)。当 $B=\infty$，任给 $\epsilon>0$，存在共同有限带中的 $\Gamma_0$，有
$$
 \boxed{\quad
       c_{j,m}(\Gamma_0)=0\quad(\text{全部 }j,m),\qquad
       \sqrt Q\le c',\qquad
                    \mathcal A(\Gamma-\Gamma_0)<\epsilon .
      \quad}                                                        \tag{6}
$$
确实此时每个单轴门槛的存留投影均为零，由[标量 (1)](scalar.md)和换单位。取介于 $c,c'$ 的门槛，$\Gamma$ 可在普通范数由相同门槛内的共同有限带全零波逼近，见[存留 (1)](survival.md)。为了取迹，先固定一枚很小支撑的纵推进卷积，再乘 $h(\gamma\sqrt E)$，$h$ 为 Fourier 原像光滑紧支的偶 Schwartz 窗且 $h(0)=1$。两步都保持全零与共同有限带，单轴上端的增量可小于所留余量。固定这两次磨光后，普通范数误差到 $\mathcal A$ 连续。第一项用能量窗，第二项用适配标架中纵推进为 $\log b$ 平移和一维 Cauchy，能量窗吸收 $a$ 的权。对 $\Gamma$ 本身，推进卷积可按任意有限能量图及一个推进导数撤去，因该图强连续；在固定 $b$ 紧段由 Sobolev 取迹。再撤能量窗的误差可用更高能量图。故先选磨光再选普通逼近即证 (6)。

将 (6) 用在 (3)，在某个依赖 $\epsilon$ 的公共尾段上 $pZ_\ell(\Gamma_0)=0$，与角无关。由 (5)，从 $\ell^2(N^{2\delta})$ 到 $p\mathcal L$ 的合成算子去掉有限项后，范数上极限至多 $C\epsilon$。这给紧性。任意 $B$ 下直接用 $\Gamma$ 即有有界性。

## 覆盖内圆盘

最后说明上述固定横纵窗的结论足够。取包含 $\overline{D_r}$ 的较大正方形，把 $G$ 在其内展开 Fourier 级数，原点附近的低频只给有限秩。高频写成 $a_\ell e^{2i\ell\cdot x}$，系数的 $\ell^2((1+N)^{2\delta})$ 范数由整平面 $H^\delta$ 范数控制，因为支撑与边界有固定正距。可用等于一的紧支截窗乘 $G$，其 Fourier 给快降卷积，再对频格作 Cauchy。取一枚转动不变的光滑紧支截窗 $\varphi$，在 $\overline{D_r}$ 上为一，支在单位圆盘内。将各项乘 $\varphi$ 后取同时翻号偶部，和不变。在每个格点自己的旋转标架内，$\varphi$ 都是同一函数。

$\operatorname{supp}\varphi$ 可用有限个 $(-r_1,r_1)\times(-r_2,r_2)$ 覆盖，每对 $r_1^2+r_2^2<1$。分割后在各矩形内用乘积 Fourier 级数，外乘两枚固定截窗，得 $\alpha\otimes\beta_0$ 的可数和，系数快于任意幂衰减，各窗固定阶半范数至多按指标多项式增长。上面有界性所用常数与起始门槛只涉及矩形的余量及固定阶半范数，因而给算子范数收敛。紧性时先取有限项再用 (6)，不要求 (6) 的门槛对可数族一致。这证得 (1)。

[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md

# 一枚磁导数点波的上半连续分数矩

ising-03，Lacia。版本 1，2026-12-12 UTC。使用本端[联合谱条带](rapidity.md)、[标准部分](current.md#磁质量的标准部分)、[时间轴实图](outer.md)及其候选输入，另用 t13v [实时间磁网 (5)](../../20261211-ising-kac-fold/modular/energy.md)和 t16w [实际切线的紧性和连续性](../../20261211-conformal-locality/trace/compact.md#连续性)，后两稿的 Git blob 为 `6df29cc14`, `bd57fdcca`。只取磁场自身的网。本页构造[统一下盖](uniform.md)所需的低阶读数。

## 定义与结论

单枚切线的平移能量为 $E$，空间动量为 $\mathbf P$，正质量 $m=\sqrt{E^2-|\mathbf P|^2}$。用两次导数后的磁点波

$$
 \begin{aligned}
      v_r&=m^2\psi_r,\qquad \psi_r=\phi_X(ir e_0)\Omega,\\
      G_4(r)&=\frac{2\pi}r\int m^4 e^{-r m}\,d\rho_X(m),
                    \qquad \|v_r\|^2=G_4(2r),\\
      M_4(X)&=\left\langle v_{1/\sqrt2},
             \left(\frac{1-R_X}{R_X}\right)^{1/4}
                                            v_{1/\sqrt2}\right\rangle .
 \end{aligned}
$$

$R_X$ 是整个未来锥真空图投影第一块，谱积分含义沿用外函数稿。下标四指质量四次权。$M_4$ 有共同有限上盖，且对实际切线拓扑**上半连续**。对 $\gamma\in I=[2\delta_-,2\delta_+]$，定义

$$
   T_\gamma(X)=\sup_{1\le r\le2}
        \big|G_4(r)-r^{-5-\gamma}G_4(1)\big|
                              +\big(G_4(1)-M_4(X)\big)_+ .
$$

则 $T_\gamma(X)$ 联合下半连续。若它为零，则 $X$ 的整场以 $(1+\gamma)/2$ 伸缩协变。未证明任何一枚实际切线的 $T_\gamma$ 为零。

## 分数矩的一致上盖

设 $\omega(x)dx$ 是磁场自身网标准部分的对数质量谱。按[法向导数稿的标准部分](current.md#磁质量的标准部分)，若它非零，则可用[联合谱条带 (2)–(4)](rapidity.md)及[内函数 (1)](inner.md)。取 $B(p)=(1-iE)m^2 e^{-rE}$。因 $m\le E$，这是任一 $0\le\Im z\le\theta<\pi/2$ 内按 $p\mapsto e^z p$ 延拓的有界解析乘子。$R_X=1$ 的多值部分对正分数矩贡献为零。按[联合谱稿 (5)](rapidity.md#换测试的公式)乘质量四次权，并积去外部动量，得

$$
  \left\langle v_r,
             \left(\frac{1-R_X}{R_X}\right)^{\theta/\pi}v_r\right\rangle
   =\frac{2\pi}{2r\cos\theta}\int_{\mathbb R}
     e^{4x-2r e^x\cos\theta}
        \exp(P_\theta*\log\omega)(x)
                          \|n(x+i\theta)\|^2dx .                    \tag{1}
$$

这里 $n$ 是对应磁场网的质量内函数。积分换算按每个固定质量的 $d^2\mathbf p/E$ 权，径向部分即 $2\pi dE$，$E\ge e^x$。若 $\omega=0$ 几乎处处，则整个左边为零。以上读数同样适用于增广网，使用各自的 $\omega,n,R_X$。

右边的后两因子乘积至多为 $P_\theta*\omega$，由 $P_\theta(t)\le C_\theta e^{-|t|}$ 得其在 $x$ 处至多 $C_\theta e^{|x|}$。确实 $\omega(x)dx\le d\lambda_X(x)$，$\int e^{-|x|}d\lambda_X$ 由[质量累计量 (2)](outer.md#质量累计量)一致控制。由此对固定的 $\theta,r$ 得一致上盖。以下还用 $\theta=3\pi/8$。

## 变动切线上的图测试

对固定 $\lambda>0$、$v=v_{1/\sqrt2}$，有

$$
    \langle v,f_\lambda(R_X)v\rangle
      =\sup_{A\in M_X}\frac{|\langle v,A\Omega\rangle|^2}
                     {\lambda\|A\Omega\|^2+\|A^*\Omega\|^2},
               \qquad f_\lambda(p)=\frac p{1+(\lambda-1)p}.
                                                                    \tag{2}
$$

$M_X$ 此处表示磁网未来锥代数，零分母取零。若 $T$ 从全图到第一槽，则 $R_X=TT^*$，图上新内积由 $1+(\lambda-1)T^*T$ 给出，故右边为对应的对偶范数平方。此计算也适用于多值图。上确界可仅取固定实时间平移、固定实空间窗的面磁指数酉在未来锥内的有限乘积和复线性组合。由 t13v 生成式 (5) 与有界强星逼近即得。

逐说明每个固定测试的连续性。给定 $X_n\to X$，在零时面二次空间中，以固定面磁指数的有限线性组合作共同稠密向量。任意两份的内积，以及两份夹固定正时间 Markov 半群的配对均收敛。确实对应欧氏的一张或两张面，可先作窄的法向平均，由磁场律连续性处理。近空间对角用 $C|x-y|^{-2\beta}$ 一致可积上盖，远离对角二点光滑核随切线在紧段连续，两项给去平均的二次误差一致趋零。指数读数误差由自变量差控制。

称向量沿此列强收敛，若可用同一份稠密测试同时在极限和序列的上极限范数任意逼近。固定 $e^{-sE}$ 保持此收敛，因为与稠密向量的配对及用双倍时间得到的平方范数均收敛。由多项式逼近，$e^{-E}$ 的任意连续函数同理。$e^{itE}$ 也保持收敛，在 $e^{-E}$ 靠零端先作连续截断，用极限谱在该端无原子控制误差即可。固定空间平移、面磁指数乘法均把稠密测试送回稠密测试，且是酉。因此每个指定 $A\Omega,A^*\Omega$ 都强收敛。

$v_r$ 也强收敛。取空间概率窗 $h_\epsilon$ 趋于点，先用
$(E^2-|\mathbf P|^2)e^{-rE}X_0(h_\epsilon)\Omega$
逼近。误差一致趋零，因为 $|\mathbf P|\le E$，窗变换误差至多 $C\epsilon E$，正虚时间支付能量幂。固定面磁线性向量由指数差商逼近，四阶矩一致有界由磁矩上盖给出。所乘函数在闭未来锥连续且无穷处趋零，可用光滑紧支函数一致逼近，再用 Fourier 可积表示和物理平移的强收敛即可。由此 (2) 右边逐固定测试下半连续，包括零分母时，故上确界亦然。

## 上半连续性

用[外函数稿末节](outer.md#分数次幂)的积分公式，

$$
       M_4(X)=\frac{\sin(\pi/4)}{\pi}
        \int_0^\infty\lambda^{-3/4}
          \left(\|v\|^2-\lambda\langle v,f_\lambda(R_X)v\rangle
          \right)d\lambda .
$$

括号非负、上半连续，近零由 $\|v\|^2$ 一致控制。大端按谱点 $z=(1-p)/p$ 有 $1-\lambda f_\lambda(p)=z/(\lambda+z)\le(z/\lambda)^{3/8}$，由 (1) 的 $3\pi/8$ 上盖得到可积支配。反向 Fatou 即给上半连续性。$G_4(r)$ 由质量 Laplace 表示在所需紧段联合连续，故 $T_\gamma$ 联合下半连续。

## 零读数

若 $T_\gamma(X)=0$，由解析唯一性 $G_4(r)=r^{-5-\gamma}G_4(1)$ 在整个正轴成立。按 Laplace 唯一性，$d\rho_X(m)$ 是常数乘 $m^{\gamma-1}dm$，没有零点质量。$d=(1+\gamma)/2$，故磁二点 $G_X(r)=r^{-2d}$。

使用 02 [轴图 (2)–(3)](../../20261211-ising-c4-02-entropy/axis.md#时间轴的比较图)的证明，取时间轴测试对应 $m^2$ 乘磁波，即局部的 $-\Box\phi_X$ 波。时间轴涂抹可先用时空紧支窗逼近，新增多项式权由时间测试的 Fourier 快降支付。参考时间轴谱现在是常数乘 $E^{2(d+2)-1}dE$，参考伸缩为

$$
          v_r\longmapsto e^{(d+2)t}v_{e^t r}.
$$

由图包含，分数矩 $M_4$ 至多为 $G_4(1)$，因为 $2r\cos(\pi/4)=1$。假设给等号，故对 $v_{1/\sqrt2}$，全部正预解在全图与参考图上相同。按[单点循环性](axis.md#循环性)，这个单点对参考模群循环。也可直接看对数能量上 $e^{(d+2)x-e^x/\sqrt2}$ 的 Fourier 变换在一条带内解析且不恒为零。于是全图在这些波上约化，且整锥标准部分的模酉满足上式。

最后在该部分用 Borchers 平移关系，模酉把质量算子乘 $e^t$。由正质量谱演算，$m^{-2}v_r=\psi_r$ 也在标准部分。先在离零质量带计算再取极限，得到 $e^{itD_+}\psi_r=e^{dt}\psi_{e^t r}$。02 [真空分离和从真空波到算子](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)的候选证明即给整场尺度律。

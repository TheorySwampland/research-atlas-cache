# 圆心一枚自旋的熵差与所有交替谱矩

ising-03，Lacia，2026-12-12 UTC。沿用[原格环带 (3)–(8)](ring.md)、02 [中心 (1)](../20261211-ising-c4-02-entropy/front/center.md)、[远点 (1)–(5)](../20261211-ising-c4-02-entropy/front/remote.md)的模型与候选前提。引入偏置实参数及相应权来自 12 [一枚量子标签 (1)–(2)](../20261212-ising-12-scale-flow/label.md)。本页给其积分的正项展开和单自旋的应用。仅需有限秩线性代数。

## 格上单盘

取真实零层盘 $I_R$，内密度 $s=TT^*$，$T$ 是[环带稿](ring.md)的真空平方根按内外记录分行列。外部密度是 $m=T^*T$。令 $M$ 为内盘中心自旋的对角乘法，$S$ 为用自然对数的 von Neumann 熵，$H(p)=-p\log p-(1-p)\log(1-p)$。定义
$$
  L_R=\frac1{\pi^2}\int_0^1
     \frac{H(p)+S(s)-S(ps+(1-p)MsM)}
                         {[p(1-p)]^{3/2}}\,dp .
$$
则有 $\eta>0$，在原格上
$$
  \boxed{\begin{aligned}
       0&\le L_R-\operatorname{tr}(\sqrt{s}\,M\sqrt{s}\,M)
                                      \le C G(Re_0) R^{-\eta},\\
       \text{完整 C}\quad&\Longleftrightarrow\quad
                          \liminf_{R\to\infty} L_R/G(Re_0)\ge1 .
  \end{aligned}}                                                     \tag{1}
$$
第二行依赖 02 中心稿完整上游，第一行不取连续极限。$L_R$ 中的三个熵只合在一起积分。每个 $0<p<1$，分子恰为中心自旋携带的单量子比特与盘外的互信息。确实，给真实零层真空向量加一枚比特，在内盘图样 $a$ 上写入
$\sqrt p\,|0\rangle+a_0\sqrt{1-p}\,|1\rangle$。中心自旋公平，比特边际为 $(p,1-p)$。外端边际不变，内端边际变成 $ps+(1-p)MsM$。用纯态的两侧非零谱相同即得。联合态等价于给中心自旋两种取值，分别把其条件外态 $m\pm T^*MT$ 配上两枚相应的纯比特后等权混合。

## 任意两态的正级数

在有限维中设 $m$ 是态密度，$D=D^*$，$\operatorname{tr}D=0$，$-m\le D\le m$。限在 $m$ 的支撑上。令
$$
   U=m^{-1/2} Dm^{-1/2},\qquad f_a=m(m+a)^{-1},
       \qquad B_{ab}=\sqrt{f_a}\,U\sqrt{f_b},\qquad
   N_j=\frac1{\pi^2}\int_0^\infty\int_0^\infty
              \operatorname{tr}(B_{ab}B_{ab}^*)^j
                           \frac{da\,db}{\sqrt{ab}} .
$$
取 $p'=1-p,\ w=\sqrt{pp'}$，
$$
       P=\begin{pmatrix}p m&0\\0&p'm\end{pmatrix},\qquad
       Q=\begin{pmatrix}p m&wD\\ wD&p'm\end{pmatrix}.
$$
有
$$
 \boxed{\begin{aligned}
   \frac1{\pi^2}\int_0^1
         [S(P)-S(Q)]\,\frac{dp}{[pp']^{3/2}}
      &=\sum_{j\ge1}\frac{N_j}j,\qquad
     N_1=\operatorname{tr}(D m^{-1/2}D m^{-1/2}),\\
      N_j&\le\min\{N_2,d_{j-1} N_1\}\quad(j\ge2),\qquad
     d_n=4^{-n}\binom{2n}n .
 \end{aligned}}                                                     \tag{2}
$$
这是 12 标签积分 $\mathcal J(m+D,m-D)$ 的四分之一。对中心自旋 $D=T^*MT$，$U$ 在 Schmidt 支撑上是 $M$ 的压缩，故 $N_1=G(Re_0)\Gamma_R$。

为证 (2)，因两个矩阵迹相同，标量原函数给
$$
 S(P)-S(Q)=\int_0^\infty\log\frac{\det(P+t)}{\det(Q+t)}\,dt
     =\int_0^\infty -\log\det(1-B_{t/p,t/p'}B_{t/p,t/p'}^*)\,dt .
$$
末步取块行列式，$t>0$ 时 $B$ 范数严格小于一。置 $a=t/p,\ b=t/p'$，逆为 $p=b/(a+b),\ t=ab/(a+b)$，有
$dt\,dp/[pp']^{3/2}=da\,db/\sqrt{ab}$。展开正级数后可按 Tonelli 积分。用
$$
             \int_0^\infty f_a^j\,\frac{da}{\pi\sqrt a}
                            = d_{j-1}\sqrt m
$$
得到第一项。此式在单个本征值上以正切平方换元或一次分部递推即可。

注意 $B_{ab}^*B_{ab}=C^* f_a C$，其中 $C=U\sqrt{f_b}$ 是收缩。对 $C^*f_a C$ 的每个单位本征向量，以 $f_a$ 的谱分布在向量 $C v$ 上取 Jensen，缺少的概率补在零点。求和给
$$
           \operatorname{tr}(B_{ab}^* B_{ab})^j
                         \le\operatorname{tr}(C^* f_a^j C).
$$
先在 $a$ 上积分便得 $d_{j-1}N_1$，无须两个正矩阵对易。又 $N_j\le N_2$ 对 $j\ge2$，故
$$
         0\le \sum_{j\ge2}N_j/j
            \le C N_2\big(1+\log(N_1/N_2)\big).                    \tag{3}
$$
$N_2=0$ 时约定为零。只需在 $j=(N_1/N_2)^2$ 附近分段，因 $d_n\le C/\sqrt{n+1}$。特别积分确实有限。

## 只控一次四次项

设 $D=D_0+D_1$，写 $U_i=m^{-1/2} D_i m^{-1/2}$。由 Schatten 四范数的三角不等式和 $N_1(D_i)\le\|U_i\|\|D_i\|_1$，
$$
 \boxed{\qquad
        N_2(D)\le8\sum_{i=0,1}
                   \|U_i\|^2 N_1(D_i)
             \le8\sum_{i=0,1}\|U_i\|^3\|D_i\|_1 .
       \qquad}                                                       \tag{4}
$$
取 $r=\lfloor R^\lambda\rfloor$，其中 $0<\lambda<1$ 固定。令 $Y$ 是给定 $I_R\setminus I_r$ 真实记录的中心自旋预测，取 $D_0=T^*YT$。则 $\|U_0\|\le\|Y\|_\infty\le Cg_r$，$\|U_1\|\le2$。按[缩孔估计 (8)](ring.md#两端望远镜)，对 $\omega=(1-\beta)/2$，
$$
            N_1(D_1)\le C g_R^2 (r/R)^{2\omega}.
$$
又 $N_1(D)\le C g_R^2$，故 $N_1(D_0)\le C g_R^2$。由 (4) 首项，
$$
             N_2(D)\le C g_R^2 [g_r^2+(r/R)^{1-\beta}] .
$$
取 $\lambda=(1-\beta)/(2\alpha+1-\beta)$，可在 (1) 用任一
$0<\eta<2\alpha(1-\beta)/(2\alpha+1-\beta)$，用 (3) 吸收对数。此处 $\alpha,\beta$ 是磁滑动幂，未用 $\|m^{-1}\|$ 的上盖，也没有把真实非对角元当成非负矩阵元。

## 只取一个偏置

对固定 $p$，上面 $t$ 积分不作偏置平均，仍给出下盖，且误差可对全部偏置作积分。令 $\nu_R$ 为[原格环带](ring.md)中中心向量的对数模谱。对每个固定 $0<p<1$，
$$
    \frac{H(p)+S(s)-S(ps+(1-p)MsM)}{g_R^2}
        = w\int k(\log(p/p')+x)d\nu_R(x)+O_p(R^{-\eta}).
                                                                    \tag{5}
$$
这里允许减小 $\eta>0$。首项由对角化 $m$ 后对
$\operatorname{tr}(B_{t/p,t/p'}B_{t/p,t/p'}^*)$
积分得到，或由 12 标签 (4)。为核对误差，沿 $u=\log(p/p')$ 任一单位区间，$p,p'$ 的相对倍数都不超过 $e$。在两份参数中把 $t$ 同时缩小 $e$ 倍，两个 $f$ 均变大，$B^*B$ 的各本征值非减。确实可先固定一份 $f$ 改变另一份，再交换 $B^*B,BB^*$。因此每个固定偏置的高阶和被相邻单位区间上高阶和的积分乘 $e$ 支配。换元 $dp/(pp')^{3/2}=du/w$ 即可使用 (1) 的误差。特别 $p=1/2$ 时 (5) 左侧是直接测中心自旋的公平经典比特同量子盘外的互信息除以 $G(Re_0)$。

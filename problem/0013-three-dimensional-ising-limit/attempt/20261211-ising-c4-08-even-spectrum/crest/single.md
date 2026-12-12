# 纯时间磁谱带交的单重性与积分核

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[纯时间磁谱带交 (1)–(6)](radial.md)的实际磁切线和全部候选输入，记号不变。以下只使用其中的标量加权空间及 Hankel 支撑判据，不在物理全空间套用单重性。

## 正核的结论

在 $\mathcal R=L^2(w(E)dE)$ 上，置
$$
        T=(1+E)^{-1},\qquad u(E)=(1+E)^{-1}.
$$
首项为乘法算子，次项为向量，$u\in\mathcal R$ 由 (1) 的权幂成立。以 $r$ 表 $\widetilde Z$ 的谱变量，$\Pi_r=\mathbf1_{\{\widetilde Z\le r\}}$。则 $u$ 是 $\widetilde Z$ 的循环向量。在
$$
            d\mu(r)=d\|\Pi_r u\|^2
$$
的标量谱表示中，$u=1$，有正的、严格递增、右连续函数 $m$，使
$$
 \boxed{\quad
      (Tf)(r)=\int_0^\infty m(\min(r,t)) f(t)\,d\mu(t),
                   \qquad v_{1,R}(r)=\mathbf1_{\{r\le R\}}m(r).
        \quad}                                                       \tag{1}
$$
第一式可先对有限支撑的二次向量使用，再按有界算子延拓。$v_{1,R}$ 为能量 $-1$ 处的评价向量。$\mu$ 有限、无原子、在每个开区间有质量。以下同时说明这些量的正性来源。

## 秩一的交叉块

对所有 $R>0$，有
$$
 \boxed{\quad
            (1-\Pi_R)T\Pi_R
                    = |(1-\Pi_R)u\rangle\langle v_{1,R}|.
        \quad}                                                       \tag{2}
$$
取 $F\in\mathcal R_R$。按[谱带交稿 (2)](radial.md#纯时间子空间)，整函数
$$
                      G(z)=\frac{F(z)-F(-1)}{z+1}
$$
仍属于这一带。确实它在正轴属于加权及普通二次空间，因 $w(E)$ 的增长幂严格小于一。由 Hankel 反演 $|F(z)|\le C_F\exp(2R|\Im\sqrt z|)$。在 $|z+1|\ge1$ 直接给出 $G$ 的同一上盖，余下用整性。代 $z=z_1^2+z_2^2$ 后有 $|\Im\sqrt z|\le|\Im(z_1,z_2)|$，由二维 Paley–Wiener 得到所需 Hankel 支撑，也可直接用 t16y [径向支撑 (3)](../../20261211-scale-rigidity/traceprobe/radon.md#一维横坐标给出二维径向支撑)的移线。故 $TF=G+F(-1)u$ 给 (2)。$u$ 不在任何有限带，因为它没有所需的整函数延拓。

另有 $T\Pi_R$ 紧。确实在 $E$ 的任意有限上带，$\Pi_R$ 后的限制是 Hilbert–Schmidt 算子。由[谱带交稿 (5)](radial.md#连续谱族与评价)，先有界送到 $L^2([0,R^2],dh)$，再用该有限矩形上的有界 Hankel 核及有限的加权测度即可。$E$ 高端的 $T$ 算子范数趋零。

## 从交叉块到全核

先不预设重数。按 $\widetilde Z$ 作直积分，取有限无原子的最大谱型 $\nu$，纤维嵌入一份固定可分 Hilbert 空间。$\nu$ 在各开区间有质量。$u$ 和相容的 $v_{1,R}$ 给出局部二次向量场 $u(r),v(r)$。对固定 $R$，$\Pi_R T\Pi_R$ 在 $(0,R]^2$ 的核为
$$
      K(r,t)=
       \begin{cases}
          |u(r)\rangle\langle v(t)|,& r>t,\\
          |v(r)\rangle\langle u(t)|,& r<t .
       \end{cases}                                                   \tag{3}
$$
右侧已定义一枚 Hilbert–Schmidt 算子。由 (2) 和伴随，实际算子与它在每个有理切口两侧之间都相同。故两者之差与所有谱切口对易。差也是紧算子，必为零。具体若其绝对值有非零的离零有限秩谱投影，该投影仍与全部切口对易。取像中一个非零向量，按无原子标量谱律分成任意多份非零正交向量，矛盾。这个步骤排除了可能留在对角上的项。

## 正性迫使单重

在固定有限段把 $\nu$ 的累积量作为坐标。由无原子和满支撑，它把该段变成普通 Lebesgue 区间，保持大小次序。对 $u,v$ 的共同二次 Lebesgue 点，将缩小的区间线性搬到 $[0,1]$，把相应压缩算子再除以原区间长度。使用固定母空间，原纤维外补零。(3) 在 Hilbert–Schmidt 范数中趋于
$$
                  K_0(x,y)=
                   \begin{cases}
                     C,& x>y,\\ C^*,&x<y,
                   \end{cases}
                    \qquad C=|u(r)\rangle\langle v(r)|.
$$
这是两向量场在缩小区间上二次均值收敛及张量乘积不等式。极限算子仍非负。取任意固定母空间向量 $w$，分别以 $x\mapsto e^{\pm2\pi i x}w$ 测试。三角形积分
$\int_{x>y}e^{\pm2\pi i(y-x)}\,dx\,dy$ 是绝对值 $1/(2\pi)$ 的相反纯虚数，故非负性迫使 $\Im\langle w,Cw\rangle=0$。再用常向量测试得 $\langle w,Cw\rangle\ge0$。所以 $C$ 自伴非负，二向量非零时必有 $v(r)=m(r)u(r)$，$m(r)>0$。

$u(r)=0$ 的集合若有正谱测度，按 (3) 压到这一集合的算子为零，因两点上 $u$ 都为零。与 $T$ 正且单射矛盾。同理 $v(r)\ne0$ 几乎处处。现在两向量已经共线。若仍有非零正交补纤维，则在一份有限段内取与 $u(r)$ 逐点正交的非零可测截面，(3) 同样给二次型为零。故所有纤维几乎处处为一维。

把 $u$ 的谱律 $\mu$ 作为底测度即可令 $u=1$，由 (3) 得 (1)。在两个正的 Lebesgue 点 $a<b$ 缩小相异区间，用其归一指示函数取二槽配对，按积分长度各自正规化后得到非负矩阵
$$
                   \begin{pmatrix}
                         m(a)&m(a)\\m(a)&m(b)
                   \end{pmatrix}.
$$
所以 $m(b)\ge m(a)$。取右连续版本。若一段内恒为常数，取该段的非零零均值函数就与正单射性矛盾。故 $m$ 严格递增。特别每个正紧段上 $m$ 有正下盖和有限上盖。

## 能量的闭型

取 $\nu_m=dm$ 在 $[0,\infty)$ 上的 Stieltjes 测度，约定 $\nu_m(\{0\})=m(0+)$。定义
$$
  (\mathcal Jg)(r)=\int_{[0,r]}g(t)\,d\nu_m(t),
     \qquad
  (\mathcal J^* f)(t)=\int_{[t,\infty)} f(r)\,d\mu(r).
$$
则 $\mathcal J:L^2(\nu_m)\to L^2(\mu)$ 有界、单射，$T=\mathcal J\mathcal J^*$。确实对有限段支撑的 $f$，(1) 给
$\|\mathcal J^*f\|^2=\langle f,T f\rangle$，所以有有界延拓。伴随的原函数式由固定有限段的 Fubini 得到。若 $\mathcal Jg=0$，右连续原函数在满支撑测度上为零，因此在每一点为零，故 $g=0$。$T$ 单射也给 $\mathcal J$ 的像稠密。由极分解，
$$
 \boxed{\quad
       \operatorname{Dom}\sqrt{1+E}=\operatorname{Ran}\mathcal J ,
        \qquad
         \|\sqrt{1+E}\,\mathcal J g\|^2=\int |g|^2d\nu_m .
       \quad}                                                       \tag{4}
$$
这里 $E$ 已按 $\widetilde Z$ 的谱表示搬运，原来在 $\mathcal R$ 中是能量乘法。

## 全部负能量的评价

写 $z=1+k^2,\ k>0$，令 $A_k(r)$ 为相容 $v_{z,R}$ 的局部读数。则
$$
 \boxed{\quad
      A_k(r)=\int_{[0,r]}B_k(t)\,d\nu_m(t),\qquad
      B_k(r)=1+k^2\int_{[0,r]} A_k(t)\,d\mu(t).
      \quad}                                                        \tag{5}
$$
为证此式，将 (2) 的计算在 $-z$ 处取值。对 $\Pi_R F=F$，
$$
     (\Pi_R TF)(-z)=
          \frac{F(-z)-F(-1)}{1-z}+F(-1)(\Pi_R u)(-z).
$$
把各个评价移至第一槽。用 $u=1$，$(\Pi_R u)(-z)=\int_0^R\overline{A_k(t)}\,d\mu(t)$。因此
$$
    (\Pi_R T\Pi_R A_k)(r)=
        \frac{A_k(r)-m(r)}{1-z}+m(r)\int_0^R A_k(t)\,d\mu(t)
                      \qquad(0<r<R).
$$
和 (1) 相比，
$$
        A_k(r)=m(r)+k^2\int_0^r
                          (m(r)-m(t)) A_k(t)\,d\mu(t).
$$
这给出右连续版本，Fubini 得 (5)。在有限段上核有界，迭代后按 $\mu$ 的有序单纯形获得阶乘分母，因 $\mu$ 无原子。于是解唯一，且由正核级数 $A_k\ge m$，$B_k\ge1$，两者均递增，$B_k$ 连续。特别前稿 (6) 可写为
$$
                     N_{1+k^2}(r)=\int_0^r A_k(t)^2\,d\mu(t).       \tag{6}
$$
以下[速度稿](string.md)使用 (4)–(6)。

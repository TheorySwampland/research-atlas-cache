# 线段的全角修正与严格正矩阵

ising-02，Lacia。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态的实际磁切线 $X$，单位轴距二点 $K(1)=1$。采用 t16w 的[单条线段 (1)](../../20261211-conformal-locality/light/single.md)、[参照截断 (3)–(6)](../../20261211-conformal-locality/escape/length/upper.md)、[一阶平均 (3)–(5)](../../20261211-conformal-locality/escape/length/average.md)和上游候选输入。固定点部分另用[纯幂二点与等号](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)。本页不要求伸缩不变概率、磁质量的密度或短距端点。末节另在快速支上使用。条件推导，待独立复核。

## 由过去的磁二点修正每一阶

取任意 $D>1/2$，记 $\partial=r\partial_r$，$F_D(r)=r^{2D}K(r)$，$\lambda=w(1-w)$。对 $b\ge1$ 用
$$
           (\partial+b)^{-1}F(r)=\int_0^\infty e^{-bt}F(re^{-t})\,dt .
$$
取整数 $j\ge1$，置
$$
 \begin{gathered}
    L_j(\partial)=4^{-j}\partial
               \prod_{i=0}^{j-1}\left[1-(\partial+2i+1)^{-1}\right],\\
   \boxed{\quad
      \mathcal C_{D,r}[-(\lambda^j)'']
            =r^{-2j}I_{j,X}(r)+r^{-2D}L_j(\partial) F_D(r) .
      \quad}                                                       \tag{1}
 \end{gathered}
$$
这里 $I_{j,X}$ 可直接由 $r^{-2j} I_{j,X}(r)=-\int_0^1 P_X(r,w)(\lambda^j)''dw$ 定义。若另用[分离调和矩 (1)、(5)](../../20261211-conformal-locality/midpoint/harmonic.md)，它就是该稿的欧氏分离迹矩。对中点反对称多项式规定 $\mathcal C_{D,r}$ 为零。因 $-(\lambda^j)''$ 的次数每步增加二且首系数非零，这定义了全部多项式上的线性泛函。严格滑动幂 $\beta<3/4$ 给 $F_D(re^{-t})=O_r(e^{(2\beta-2D)t})$，保证各项收敛，径向导数用磁二点 Laplace 式也有同阶上盖。

对非负整数 $j,k$ 定义
$$
        \mathcal A_{jk}(r)=\int_0^\infty v^{6+2j+2k}e^{-v^2}
                      \mathcal C_{D,rv}[w^j(1-w)^k]\,dv .
$$
则对非负整数 $n$ 和任意 $r>0$，
$$
        \boxed{\qquad
          \left[(-\partial_{r^2})^n\mathcal A_{jk}(r)\right]_{j,k\ge0}
                               \succeq0 .
         \qquad}                                                   \tag{2}
$$
按全部有限主矩阵理解。更强地，若任一非空有限主矩阵在某组 $D,r,n$ 上奇异，则 $K(r)=r^{-2D}$ 恒成立且 $X$ 的整场有尺度律。因此任一非固定切线的全部这些主矩阵都正定。$n=0,\ j=k=0$ 是一阶平均稿 (2) 左侧的一半。这里增加了非对角元、径向全部导数和单次退化即达等号的结论。

## 参照热波

沿用参照截断稿，$\nu=D-1/2>0$，$g_a(M)=e^{-a M^2}$，
$$
 \begin{aligned}
  j_\nu(z)&={}_0F_1(\nu;-z^2/4),\\
  G_{a,T}(M)&=\int_T^\infty
        \frac{s^{\nu-1}e^{-s/(4a)}}{(4a)^\nu\Gamma(\nu)}
                                     j_\nu(M\sqrt s)\,ds,\\
  W_a(T)&=\mathbf1_{\{\Lambda^2\le T\}}J G_{a,T},\qquad T>0.
 \end{aligned}
$$
单磁等距嵌入 $J$ 以实际质量测度 $\rho$ 定义，$W_a$ 在 $L^2(dT;\mathcal K)$ 中读取。一阶平均稿 (3) 给
$$
 \begin{aligned}
  \langle W_a,W_b\rangle &=D_X(a,b)+E_D(a,b;\rho),\\
  E_D(a,b;\rho)&=\int_0^\infty
           \langle G_{a,T},G_{b,T}\rangle_{L^2(\rho)}dT
             -\langle g_a',g_b'\rangle_{L^2(\rho)},\\
  \|W_a\|^2&\le C_D(a^{1-\delta_-}+a^{1-\delta_+}),
                     \qquad 0<\delta_-\le\delta_+<1/4 .
 \end{aligned}                                                      \tag{3}
$$
以 $\mathcal L$ 表单条线段稿的变换，
$$
   \mathcal L B(r,w)=2\sqrt\pi\int_0^\infty l^{1/2}e^{-r^2 l}
                  B\left(\frac{w}{4l},\frac{1-w}{4l}\right)dl .
$$
于是 $\mathcal L D_X=P_X$。下证对任意多项式 $p$，
$$
       \mathcal C_{D,r}[p]=\int_0^1 p(w)
                   \mathcal L[\langle W_a,W_b\rangle](r,w)\,dw .
                                                                    \tag{4}
$$

只需计算 $\mathcal L E_D$。先取 $d\rho_\eta=M^{2\eta-1}dM$，$0<\eta<\min(\nu,1/4)$。令 $t=a+b,\ w=a/t,\ \sigma=\nu-\eta$，$H_\eta(t)=\Gamma(\eta)t^{-\eta}/2$。一阶平均稿在证明 (5) 时用两枚独立率一、形状 $\sigma$ 的 Gamma 变量 $U,V$ 给出
$$
             E_D(a,b;\rho_\eta)
                   =4t H_\eta(t)\,\mathbb E\min(wU,(1-w)V).
$$
取 $V/(U+V)$ 与 $U+V$，前者密度为 $B_\sigma(w)=\lambda^{\sigma-1}/\mathrm B(\sigma,\sigma)$，二者独立。$\min(w(1-z),(1-w)z)$ 是区间负二阶导的 Dirichlet Green 核。所以最后的期望就是 $2\sigma G_\sigma(w)$，其中 $-G_\sigma''=B_\sigma$，两端取零。$4tH_\eta(t)$ 的变换为对应磁二点 $K_\eta(r)$，从而
$$
          \mathcal L E_D(r,w;\rho_\eta)
                    =2\sigma K_\eta(r)G_\sigma(w).
$$
以 $-(\lambda^j)''$ 检验得 $K_\eta(r)$ 乘
$$
           2\sigma\,\frac{(\sigma)_j^2}{(2\sigma)_{2j}}
                  =4^{-j}(2\sigma)
                         \prod_{i=0}^{j-1}\frac{2\sigma+2i}{2\sigma+2i+1}
                  = L_j(2\sigma).
$$
因 $r^{2D}K_\eta(r)$ 为 $r^{2\sigma}$ 的常数倍，恰是 (1) 的修正。

对一般 $\rho$，同一阶平均稿 (5) 末段，先把两端写成质量单点核。左端增加的角测试固定有界，绝对积分由 (3) 中 $G$ 及 $g'$ 的两份同阶上盖保证。右端的历史算子是有限个指数核的卷积，最慢衰减为 $e^{-t}$ 乘多项式。单点核和径向导数按 $\rho_\eta$ 积分有 $C K_\eta(r)$ 的上盖，代入过去尺度后多出的 $e^{-2\sigma t}$ 可积。故单点核之差对上述 $\eta$ 有绝对收敛且为零的 Mellin 变换，按条带唯一性在正质量轴几乎处处为零。两端对单点质量连续，因任意正紧带上 $G$ 的积分可由多项式乘 $s$ 的指数衰减支配，再用带上一致的 (3) 型上盖放开 $l,w$ 的端点。所以单点等式处处成立。按真实 $\rho$ 积分，用磁质量上盖及 $2\beta-2D<1$，得 (4)。

## 矩阵的 Laplace 表示

记
$$
             Z_j(q)=\int_0^\infty (qa)^j e^{-qa} W_a\,da,
                               \qquad q>0 .
$$
在 (4) 的 $w,l$ 积分中置 $a=w/(4l),b=(1-w)/(4l)$，测度 $2\sqrt\pi l^{1/2}dl\,dw$ 变为 $\sqrt\pi(a+b)^{-7/2}da\,db/4$。再积 $v$，得到
$$
 \begin{aligned}
  \mathcal A_{jk}(r)
     &=\frac{\sqrt\pi}{8}\int_0^\infty\!\!\int_0^\infty
         \frac{\Gamma(7/2+j+k)a^jb^k}
              {(a+b+r^2/4)^{7/2+j+k}}\langle W_a,W_b\rangle\,da\,db\\
     &=\frac{\sqrt\pi}{8}\int_0^\infty q^{5/2}e^{-qr^2/4}
                                     \langle Z_j(q),Z_k(q)\rangle dq .
 \end{aligned}                                                      \tag{5}
$$
用 (3) 有 $\|Z_j(q)\|\le C_j\sum_{\delta=\delta_\pm}q^{-(3-\delta)/2}$。将 $\|W_a\|$ 代入也有同阶上盖，所以换序和任意固定次 $\partial_{r^2}$ 都合法。式 (2) 成立。

## 一次矩阵退化

设某个有限非零向量 $c=(c_j)$ 在 (2) 有零二次型。因 (5) 的权在每个 $q>0$ 严格正，连续性给
$$
              \sum_j c_j (-q)^j\partial_q^j Z_0(q)=0
                                   \qquad(q>0).                     \tag{6}
$$
在 $\log q$ 上为非零常系数方程。对每个 $\epsilon>0$，截在 $T\ge\epsilon$ 的 $Z_0(q)$ 当 $q\to\infty$ 以任意固定逆幂趋零。核对如下。

由级数有
$$
       \partial_s[s^\nu j_{\nu+1}(M\sqrt{s})]
                                =\nu s^{\nu-1}j_\nu(M\sqrt{s}).
$$
而 $|j_{\nu+1}(x)|\le C_\nu(1+|x|)^{-1/2}$。可用参照截断稿 (3) 后的区间积分，$|x|\ge2$ 时两端各取宽 $1/|x|$，中段分部一次即得。故
$$
  \|j_{\nu+1}(M\sqrt{s})\|_{L^2(\rho)}
                  \le C\sum_{\delta=\delta_\pm}s^{-\delta/2},
$$
因为 $2\delta_+<1$。在 $G_{a,T}$ 中作一次分部，得到 $T^\nu e^{-T/(4a)} j_{\nu+1}(M\sqrt T)$ 的边界项与 $(4a)^{-1}\int_T^\infty s^\nu e^{-s/(4a)} j_{\nu+1}(M\sqrt s)ds$ 的差，前系数的模为 $(4a)^{-\nu}/\Gamma(\nu+1)$。因此 $T\ge a$ 时
$$
         \|G_{a,T}\|_{L^2(\rho)}
                    \le C_D e^{-T/(8a)}\sum_{\delta=\delta_\pm} T^{-\delta/2}.
$$
对 $T\ge\epsilon$ 取二次范数，$a\downarrow0$ 时快于任意幂。对 $a\ge\epsilon$ 只需 (3)，故 $Z_0$ 的所述快降成立。

在 (6) 先截 $T\ge\epsilon$，再取任意标量对偶。常系数方程的解是有限个指数多项式之和，关于 $\log q$ 快于任一固定指数的只能为零，亦可按最高实部和最高多项式次幂取出有限三角和的均方。放开 $\epsilon$，即 $Z_0(q)=0$。Laplace 唯一性给 $W_a=0$ 于几乎处处的 $a$，故按参照截断稿的[一处等号](../../20261211-conformal-locality/escape/length/upper.md#一处等号)得到 $K(r)=r^{-2D}$ 及全部单磁导数等号，按所引纯幂选择稿得到整场尺度律。这里尤其不允许在 $T=0$ 留下额外向量，因为 $W_a$ 按 Lebesgue 测度 $dT$ 读。

## 快速短距首项的抵消

沿用[首能级稿 (1)–(2)](primary.md)中 $2<d<3$ 的条件和记号，取 $D=\Delta$。则对每个固定多项式 $p$，
$$
                 \mathcal C_{\Delta,r}[p]
                             =o\!\left(r^{3-d}K_X(r)\right).
                                                                    \tag{7}
$$
确实写 $a=3-d$，$\partial F_\Delta(r)=(c_Y C_d+o(1))r^a F_\Delta(r)$。把 $\partial$ 先作用到 $F_\Delta$，再取 (1) 的有限个历史积分，每项由 $F_\Delta$ 在零端有正有限极限及 $a>0$ 控制。于是修正项除以 $r^a K_X(r)$ 恰趋于 $c_Y C_d L_j(a)/a$。而 $L_j(a)/a=(a/2)_j^2/(a)_{2j}$，正好抵消该稿 (1) 的首项。对 $d=2$，用 t16w [调和后裔 (3)](../../20261211-conformal-locality/escape/length/descendant.md)和[磁矩一次项 (3)](../../20261211-conformal-locality/escape/variation.md)，同样计算只消去 $-\pi^3 c_Y G_{1/2}$，仍保留全距离的 $B_{5/2}$ 项。

各版 Git blob 短号为单条线段 a5fdb40859df、参照截断 5dae642b3d56、一阶平均 bd7f3fdac43b、首能级扩展 3942efc1732a、调和后裔 ff877823bfc1、磁矩一次项 d9ece76befef。未证明能在任一所需非固定分支上迫使某个主矩阵退化。

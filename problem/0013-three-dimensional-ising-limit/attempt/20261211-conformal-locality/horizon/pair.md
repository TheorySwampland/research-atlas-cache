# 两枚磁波的振子测试

沿用[正负权振子 (1)–(5)](confined.md)，取本端[线段 (1)][single]、[纯幂二点的全场判别及选择][selection]、02 [原格回归 (1)、(6)–(7)][return]及其候选前提。只用翻号奇部分。记
$$
 \begin{gathered}
    x=(4s^2)^{-1},\qquad L_x=J[e^{-xm^2}]=U_s,\qquad
    W_s=e^{s^2\kappa/2}L_x,\qquad V_{s,y}=e^{-s^2\kappa/2}L_y,\\
    F(z)=\int e^{-zm^2}\,d\rho_X(m),\quad
    C(x,y)=\langle\Lambda L_x,\Lambda L_y\rangle,\quad
    d(x)=-2x F'(2x)/F(2x)=\partial_{\log s}\log\|U_s\| .
 \end{gathered}
$$
$d$ 是热时的对数导数，在尺度固定点上等于磁维数减 $1/2$。$h_s$ 是实际内部振子 $\frac12(M^2/s^2+s^2\kappa)$ 的型，以下也写 $h_s(v,w)$。所有 $x,y$ 均严格正。$F,C$ 暂省略 $X$，$C$ 是实对称核，由楔反酉即得。

## 一个充分条件

固定 $I\Subset(0,\infty)$ 为任一有内点的闭区间。在每枚实际切线上，若每个 $y/x\in I$ 均有
$$
   \boxed{\quad
      h_s(v)\ge d(x)\|v\|^2
          \qquad\big(v\in\operatorname{span}\{W_s,V_{s,y}\}\big)
         \quad}                                                      \tag{1}
$$
则得完整 Comparator C。只用 $s=1$，其余由换单位得到。每次只需二维型。不要求测试所有 $V_{s,y}$ 的张成，也不需要振子全空间有谱隙。更一般地，若只有下式中右端的余项判据也足够，
$$
 \begin{aligned}
      l_X(s)&=\frac{h_s(W_s)}{\|W_s\|^2}-d(x)\ge0,\\
      l_X(s)=0&\quad\Longrightarrow\quad
             A_X(x,y)=0\quad(y/x\in I),\\
      A_X(x,y)&=\frac{h_s(W_s,V_{s,y})}{F(x+y)}-d(x).
 \end{aligned}                                                       \tag{2}
$$
首行改成处处非正亦可，仍用第二行。两种符号均未证明。若 (1) 成立，对于 $y/x\in I$ 还有 $|A_X(x,y)|^2\le C_I l_X(s)$。确实 $\langle W_s,V_{s,y}\rangle=F(x+y)$，对 (1) 的非负型作 Cauchy 即可。换成 $s=1$ 后 $F(x+y)$ 有共同正下界，而 $\|W_s\|,\|V_{s,y}\|,h_s(V_{s,y})$ 有共同上盖，由[磁质量与长度窗 (3)–(4)](confined.md#长度截断)看到。

## 交叉项只用长度的一次型

有
$$
 \boxed{\begin{aligned}
     h_s(W_s,V_{s,y})
       &=-2x F'(x+y)+\tfrac14(\partial_x-\partial_y)C(x,y),\\
     A_X(x,y)
       &=d((x+y)/2)-d(x)-
        \frac{(\partial_x-\partial_y)\mathfrak d_X(f_x,f_y)}
                                                  {4F(x+y)} .
 \end{aligned}}                                                     \tag{3}
$$
$f_x(m)=e^{-xm^2}$，$\mathfrak d_X$ 是[线段稿][single]的磁质量导数型减真实长度型。证明时令 $H=M^2$。对实 $a$，按二重对易子，
$$
       e^{-ia\kappa}H e^{ia\kappa}
                   =H+ia[H,\kappa]+4a^2\kappa .
$$
在 $L_x,L_y$ 上，对应配对可延拓到 $ia=s^2/2$。具体地，先看
$\langle M e^{z\kappa}L_x,M e^{-\bar z\kappa}L_y\rangle$，取 $z=ia$ 时上式交叉作用在第一端。该配对反全纯，正负权的[单位长度分片](confined.md#长度截断)分别保证在 $-1/(4y)<\Re z<1/(4x)$ 的开带局部一致。可先用有限长度窗取得全纯向量，再对截断之差用长度平方梯度公式，和该稿相同，故也在质量图局部一致。取 $z=s^2/2$ 后 $-s^4\kappa$ 与振子势项精确抵消。所得一次项为
$$
 \frac14\big(\langle\kappa L_x,H L_y\rangle
                         -\langle H L_x,\kappa L_y\rangle\big),
$$
就是第一行偏导差。用 $C(x,y)=-4xy F'(x+y)-\mathfrak d_X(f_x,f_y)$ 得第二行。这里 $A_X$ 对 $x,y$ 实解析，取 $y=x$ 恒为零。

## 磁测试的等号情形

若对一条切线有 $A_X(x,y)=0$ 于一个非空开集，由 (3) 的实解析性知它在全部正象限为零。相加两个次序得
$$
       d(x)+d(y)=2d((x+y)/2).
$$
故 $d$ 是仿射函数。由[磁谱累计 (4)](confined.md#长度截断)和换单位，$d$ 一致有界，因而恒为某个 $\delta$。于是 $F(z)=c z^{-\delta}$ 且 $\delta\in[\delta_-,\delta_+]$。由 Laplace 唯一性及磁二点归一，$K_X(r)=r^{-1-2\delta}$。现在 (3) 给 $(\partial_x-\partial_y)\mathfrak d_X(f_x,f_y)=0$。固定 $x+y$，令 $y\downarrow0$，由[磁腿长度及导数界][scalar]和 $\delta_+<1$，$\mathfrak d_X(f_x,f_y)\to0$。于是
$$
              C(x,y)=4\delta\frac{xy}{x+y}F(x+y).
$$
由[单条线段的可逆性][single]及[纯幂切线的选择第一步][selection]，$X$ 已是整场尺度固定点。反向在固定点，[固定点的双向长度交织][fixed]和纯幂二点直接给 $A_X=0$。因此 (3) 的两参数检验在这些候选前提下逐切线刻画固定点。

## 一个有界的原函数

令
$$
            R(X)=\log\big(\|W_1\|/\|U_1\|\big).
$$
由[正权导数 (1)](confined.md#两种权)及换元有
$$
 \boxed{\quad
      0\le R(X)\le C,\qquad
      \partial_{\log s}R(X^{[s]})=l_X(s).
       \quad}                                                        \tag{4}
$$
说明 $R$ 的跨切线连续性。另用 02 [有界剖面强连续性 (1)][operator]、06 [磁远尾 (2)][far]。在单磁内部质量向量上，先乘一枚相同的外部光滑正紧 $b,k$ 单位波。固定 Schwartz 单磁测试为强连续列，按[外部磁波的换元][escape]可先截质量在有限段，把测试实现为普通时空磁测试。对每个固定 $z>0$，$L^0_z=J[(z^2+m^2)^{-1}]$ 同样强连续，由磁质量累计上盖去截断。

取有界连续 $f_R$ 在 $[-R,R]$ 为平方函数，且 $0\le f_R(y)\le y^2$。对每个固定实数 $\tau$，
$$
    \|(e^{i\tau\kappa}-e^{i\tau\mu(f_R)})L^0_z\|^2
             \le 2|\tau|\int_{|y|>R}y^2
                        \langle L^0_z,\mu(dy)L^0_z\rangle
                        \longrightarrow0
$$
一致于切线，因 06 的位置尾可取严格大于二的指数。右端有界乘子取指数由 02 的强连续性传递。于是 $e^{i\tau\kappa}L^0_z$ 也强连续。对固定 $x>0$，$L_x$ 可由有限多个 $L^0_z$ 线性组合一致逼近。具体地在 $u=(1+m^2)^{-1}\in[0,1]$ 上用多项式逼近连续延拓的 $e^{-xm^2}/u$，再对 $z^2$ 在一处用有限差分逼近各次幂，误差为 $o(1)u$。故 $e^{i\tau\kappa}L_x$ 也强连续，$\kappa$ 在该波上的测度弱连续。最后用正权稿严格大于所用指数的统一指数矩，得 $\|W_1\|$ 连续。此论证只在单磁波上用了无界二次剖面。由负权式和同一逼近，(3) 的配对也连续。

## 原格回归

若有非固定切线，在非固定部分取 02 [平衡测度 (1)、(7)][return] 的非零 $m$，可为无穷测度。$X^{[s]}$ 对应其记号 $\sigma_{-\log s}X$。假设 (2)，由 (4) 的连续原函数及一致有界的轨道导数，$l_X(1)$ 属于该稿 $\mathcal B_F$，其负部为零。由 (7) 得
$$
                         \int l_X(1)\,dm(X)=0 .
$$
首行用非正号时改用 $-l_X(1)$。由不变性及 Fubini，在 $m$ 几乎每条切线上 $l_X(s)=0$ 对几乎所有 $s>0$ 成立，按轨道连续性即对全部 $s$ 成立。用 (2) 后半及等号情形，该切线为固定点，与 $m$ 支在非固定部分矛盾。然后按[全场选择末步][selection]得到完整 Comparator C。整个条件也可只在上述回归测度几乎处处成立，沿轨道仍用 Fubini。这里没有要求所有非固定轨道都有正的单点质量。

**边界。** (3) 中两参数均可变化，尚未从一个固定比的交叉式推出等号。判据 (1) 的两个方向都有实际质量型及长度型。只查 $W_s$ 的 Rayleigh 商会遗漏 (2) 第二行的检验，尚不足以使用本证明。

[single]: ../light/single.md#可逆性
[scalar]: ../light/scalar.md#Gaussian-的图上盖
[selection]: ../light/selection.md
[fixed]: ../light/fixed.md#双向长度交织
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[far]: ../../20261211-c4-06-exterior-response/recovery/far.md
[escape]: ../marginal/escape.md#一份固定内部向量

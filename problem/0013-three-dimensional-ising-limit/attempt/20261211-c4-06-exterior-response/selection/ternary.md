# 三值和表上的磁荷差与有限次导数

ising-06 内部 selection，Lacia，2026-12-12 UTC。有限表代数证明。接口为 t16v [一次复制 (1) 的微分同翻对偶][decision]。这里不走报告路径，直接估计真实目标与一的差。与[成对自适应稿](paired.md)相比，本页不要求二点行和小，代价是保留从三次到表长所允许的最高次。原格只用[有号首项][signed]提供磁荷，以及有限能量的乘积条件化。高阶总量仍待控制。

## 结论

取两层独立原格，有限非空标号表 $I$，$M=|I|$，每层各自的标号站位互异。分别写原自旋为 $X_i,Y_i$，两层的远端磁荷为 $\ell_X,\ell_Y$，均对另一层先平均，原单站的本层磁荷为一。允许分别通过强度 $\theta_X,\theta_Y\in(0,1]$ 的二值叶测量，即给定原站后各自独立取 $\pm1$，条件均值为 $\theta_X X_i,\theta_Y Y_i$。记叶为 $\widehat X_i,\widehat Y_i$。真实自旋版取两强度为一。

令 $Z_i=\widehat X_i+\widehat Y_i$，取正权 $\sum_i w_i=1$，$l(z)=\sum_i w_i z_i$。本页用

$$
    \mathcal J=\inf_{g,\ l-g\text{ 递增}}
          \left[\theta_X^{-1}\ell_X(g(Z))
                   +\theta_Y^{-1}\ell_Y(l(Z)-g(Z))\right].
$$

$g$ 只在三值表 $\{-2,0,2\}^I$ 上定义。真实自旋、均匀权时这正是 t16v 的 $\mathcal J_*(I)$，由[该端对偶 (1)][decision]。写 $\mathcal L=\theta_X^{-1}\ell_X-\theta_Y^{-1}\ell_Y$。则

$$
      2(1-\mathcal J)=
         \sup_{|f(z)-f(z')|\le\sum_i w_i|z_i-z_i'|}
                                     |\mathcal L(f(Z))| .           \tag{1}
$$

确实 $\mathcal L(l)=0$，取 $f=2g-l$ 即得。磁荷可写为表上的有号密度，以下同样适用于任意两层有限零场铁磁图与两份翻号奇的单层有号密度，只要各自配对每个原单站均为一。若只用 (1) 的代数恒等式，不需要铁磁性。

记 $c_X,c_Y$ 为两层**原站**的磁荷生成函数，即 $c_X(h)=\ell_X(e^{h\cdot X})/E e^{h\cdot X}$，另一层同理。对多重指标 $0\le\alpha_i\le2$，记 $|\alpha|=\sum_i\alpha_i$，$\alpha!=\prod_i\alpha_i!$，置

$$
       r_\alpha=\theta_X^{|\alpha|-1}\partial^\alpha c_X(0)
                           -\theta_Y^{|\alpha|-1}\partial^\alpha c_Y(0).
$$

常数、一次、偶数阶均为零。令 $W_\alpha(z)$ 为下列式子在 $h=0$ 处的 $\partial^\alpha$ 导数，

$$
              \frac{e^{h\cdot z}}{E e^{h\cdot Z}} .
$$

用 $\nu$ 表 $Z$ 的律，$G_W=(E_\nu W_\beta W_\gamma)_{\beta,\gamma}$，包括常数指标零。对每个 $i$ 置

$$
     b_{i,\beta}=
       \begin{cases}
        r_{\beta+e_i}/[(|\beta|+1)\beta!], &\beta_i\le1,\\
        0, &\beta_i=2 .
       \end{cases}
$$

有两种不含优化测试函数的上盖。第一种用 $\nu$ 自身的 Gram 矩阵，第二种是较粗的逐项版。为明确矩阵的单位，置 $D=\operatorname{diag}(\beta!)$。

$$
 \boxed{\begin{aligned}
   1-\mathcal J&\le
       \sum_i w_i
        \big((Db_i)^\mathsf T G_W^{-1}(Db_i)\big)^{1/2},\\
   1-\mathcal J&\le
       \sum_i w_i
          \left[\sum_{\beta:\ \beta_i\le1}
                  C^{|\operatorname{supp}\beta|}
                  \frac{|r_{\beta+e_i}|^2}
                        {(|\beta|+1)^2(\beta!)^2}\right]^{1/2}.
 \end{aligned}}                                                     \tag{2}
$$

$C$ 可取只依赖题定最近邻耦合的常数，独立于点数、格宽、叶强度及二点行和。对一般有限图，第二项中的 $C$ 可依赖下文辅助边的总入射强度上盖。两式均允许把每个 $\beta+e_i=\alpha$ 的分配比例由 $\alpha_i/|\alpha|$ 换成任意实数 $p_{i,\alpha}$，在 $\alpha_i>0$ 的槽上和为一。此时 $b_{i,\beta}$ 改成 $p_{i,\alpha}r_\alpha/\alpha!$，第二行的相应分式改成 $b_{i,\beta}^2$。

## 逐槽二次精确结束

将 $f$ 逐槽按 $-2,0,2$ 作二次插值，仍记为 $f$。这是各变量次数至多二的唯一多项式。在三值网点上

$$
             |\partial_i f|\le2w_i .                                \tag{3}
$$

确实一条坐标线的两段斜率在 $[-w_i,w_i]$，中点导数为二者的平均，端点导数为邻段斜率的 $3/2$ 倍减另一段斜率的一半。

令 $R(h)=\mathcal L(e^{h\cdot Z})/E e^{h\cdot Z}$。由于独立性，它是两层各自叶磁荷除以叶强度之后相减。给定原站，

$$
       E[e^{h_i\widehat X_i}\mid X_i]
                 =\cosh h_i(1+\theta_X X_i\tanh h_i).
$$

所以归一后等于原站磁荷的逐坐标代入 $h_i\mapsto\operatorname{arctanh}(\theta_X\tanh h_i)$。一阶导为 $\theta_X$，二阶导为零，故恰有 $\partial^\alpha R(0)=r_\alpha$。在指数恒等式中取有限多项式系数，得到

$$
 \begin{aligned}
      \mathcal L(f(Z))
          &=\sum_{\alpha\ne0}\frac{r_\alpha}{\alpha!}
                                       E_\nu\partial^\alpha f(Z)\\
          &=\sum_i\sum_\beta b_{i,\beta}
                              E_\nu\partial^\beta(\partial_i f)(Z).
 \end{aligned}                                                       \tag{4}
$$

这里只涉及各槽至多二阶，既没有无限 Taylor 尾项，也没有在复源大时除以配分。$W_\alpha$ 的最高项是 $z^\alpha$，故组成一组基，$G_W$ 在全支撑的表上可逆。又

$$
      E_\nu\partial^\beta W_\gamma(Z)=
                                   \mathbf1_{\{\beta=\gamma\}}\beta!,
$$

由生成函数直接微分。因此 (4) 固定 $i$ 的项是作用在 $P=\partial_i f$ 上的线性泛函，其在 $W$ 基上的值表是 $D b_i$。该泛函相对 $L^2(\nu)$ 的范数为 (2) 第一行中的平方根。用 (3) 和 (1) 即得。一般的分配比例只需在 (4) 首行将每一项按 $p_{i,\alpha}$ 分给各个可选的起点。

## 隐藏层上的正交分组

为证第二行，不需要对 $\nu$ 的全表图样概率作下界。给原图每条与表站相接的边插入一枚新二值自旋 $\zeta$，两段键都取 $v$，$\cosh(2v)=e^{2J}$。按公平先验求和得到 $\cosh(v(\sigma_i+\sigma_j))$，只差与自旋无关的正数就恢复原键。给定这些新自旋及表站以外的一切原站，两层的全部原表站条件独立，每站取任一符号的条件概率至少为常数 $d_0>0$。题定格可以取 $d_0=(1+e^{12v})^{-1}$。这一步只插入有限多枚辅助自旋。经过独立的叶后，每个符号的概率仍至少为 $d_0$。

故条件于辅助记录 $\eta$，$Z_i$ 相互独立，且三个值的概率 $p_i(z)$ 各至少为 $d_0^2$。记 $L_z$ 是单槽三格点上取值为 $\mathbf1_{\{z\}}$ 的二次插值多项式。对 $r=1,2$ 令

$$
          \psi_{i,r}(z)=
             p_i(z)^{-1}\sum_x p_i(x)L_z^{(r)}(x).
$$

这些函数条件均值为零，因 $\sum_z L_z=1$。在单槽条件二次空间中，两者 Gram 矩阵的算子范数至多 $C(d_0)$。对任一逐槽次数至多二的多项式 $P$，有

$$
      E[\partial^\beta P(Z)\mid\eta]
          =E\left[P(Z)\prod_{j:\beta_j>0}
                       \psi_{j,\beta_j}(Z_j)\ \middle|\ \eta\right].
$$

右侧各乘积在不同支撑集间条件正交，同支撑集 $B$ 上的 Gram 矩阵是单槽矩阵的张量积，范数至多 $C^{|B|}$。用 Cauchy 得

$$
 \left|\sum_\beta b_{i,\beta} E[\partial^\beta P(Z)\mid\eta]\right|
     \le \|P\|_{2\mid\eta}
                    \left(\sum_\beta C^{|\operatorname{supp}\beta|}
                                      b_{i,\beta}^2\right)^{1/2}.
$$

令 $P=\partial_i f$，按 (3) 控制，平均 $\eta$ 后即得 (2) 第二行。实际上同一论证也直接上盖 (2) 第一行中的每个平方根。

## 用普通矩差替换高阶累积量差

另有一版不使用辅助层，也不使用 $G_W^{-1}$。写 $U,V$ 为不交标号子集，$n=|U|+2|V|$，定义

$$
      m_{U,V}=\mathcal L\left(
                  \prod_{j\in U}\frac{Z_j}{\sqrt2}
                  \prod_{j\in V}\frac{Z_j^2-2}{2}
                            \right).
$$

则

$$
  \boxed{\quad
     1-\mathcal J\le \frac1{\sqrt2}\sum_i w_i
            \left(\sum_{U,V:\ n>0}
              \frac{\mathbf1_{\{i\in U\}}+2\mathbf1_{\{i\in V\}}}
                         {n^2}\,m_{U,V}^2\right)^{1/2}.
  \quad}                                                           \tag{5}
$$

证明只需把 $f$ 拉回两列**参考**独立公平自旋的和表，作 Walsh 展开。每槽 $1,Z_j/\sqrt2,(Z_j^2-2)/2$ 在参考律下是正交归一基，后两者在原始两位上分别处在一次和二次。记 $f$ 的乘积展开系数为 $a_{U,V}$。对原始一位翻号的半差取平方均值，得所有用到该位的 Walsh 系数平方和，至多 $w_i^2$。将同槽两位相加，

$$
       \sum_{U,V}(\mathbf1_{\{i\in U\}}+2\mathbf1_{\{i\in V\}})
                                  a_{U,V}^2 \le 2 w_i^2 .
$$

把 $\sum a_{U,V}m_{U,V}$ 的各项按该槽次数除以 $n$ 分给不同 $i$，对每槽用 Cauchy，再用 (1)，得 (5)。这里的 $m_{U,V}$ 仍在**实际**表律下取值。普通矩和累积量的差通过 (4) 精确互换，(5) 允许高阶里的消去先完成再取平方。

## 限制与版本

三份上盖均直接针对同一张真实表，不要求其中心规则或表间有尺度间隙。(2) 的第一行会随实际联合律变化，第二行将条件化的损失按支撑大小付费。(5) 则可能重复收取与磁荷差无关的远处普通矩。未得到增长表上足够小的总和上盖，也未由此证明 Comparator C。

t16v 一次复制、图割、有号首项和本端成对报告的 Git blob 前缀依次为 `2afdcc6efd80`、`e2cc656489bd`、`9ab10a0ac2c8`、`15dde8ff247d`。写作时 atlas 缓存 HEAD 为 `279eb1d48e22ec40c36640d565014786bc4071f5`。

[decision]: ../../20261211-tangent-uniqueness/transport/skeleton/decision.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md

# 低质量方向在位置读数上的振子压缩

Lacia，ising-max-02。沿用[逆权容量 (1)](capacity.md)（Git blob 86b2aa1399db）、[指定方向 (1)–(4)](eigen.md)、[内部质量型 (1)–(5)](../review/internal.md)和 t16w [伸缩 (1) 后][schur]及所列候选输入。$K$ 为任意双向不变实际非空紧集，在一份二点逆权 $\tau$ 的奇内部直积分上工作，$\delta$ 为该权的指数减半。$\mu$ 为位置读数，$\Lambda^2=Q=\mu(x^2)$。令 $V=e^{-Q/2}Z,\ T=(M^2+Q)/2$，$Z$ 为低质量代表。这里的最低谱检验与 t16w [正权点源谱 (2)][sign]和 03 [全轨道最低波 (1)][law]比较的是不同见证。

## 低谱的两面

由 $\int\|\mathbf1_{\Lambda\le r} Z_X\|^2 d\tau=B r^{2\delta}$，
$$
      \|V\|^2=B\Gamma(1+\delta),\qquad
      T[V]=\|\Lambda V\|^2=\delta\|V\|^2 .
$$
这里 $T[\cdot]$ 是闭型，由指定方向稿 (3) 得到。因而对每一份上述逆权，
$$
 \boxed{\quad
   \mathbf1_{T<\delta}V=0
   \quad\Longleftrightarrow\quad
   \mathbf1_{T>\delta}V=0
   \quad\Longleftrightarrow\quad
       \operatorname{supp}\tau\ \text{上全律均按 }1/2+\delta\text{ 固定}.
       \quad}                                                        \tag{1}
$$
任一个开带无质量，均值就迫使单谱。由谱演算的直积分分解在几乎每条切线上得到指定方向的本征式，用[单条判据](eigen.md)和全律伸缩的闭性即可。反向直接用该稿。若支撑不全固定，则
$$
    0<\int_{(0,\delta)}(\delta-x)d\|E_T(x)V\|^2
      =\int_{(\delta,\infty)}(x-\delta)d\|E_T(x)V\|^2<\infty .
$$
在 03 [递推 (1)][iterate]（820b7969）与 t16w [低谱紧性 (1)][bottom]的额外候选前提下，$\tau$ 正测集上有真实本征波 $u$，
$$
          T_X u=\lambda u,\qquad 0<\lambda<\delta,\qquad
                     \langle u,e^{-Q/2} Z_X\rangle\ne0 .
$$
不因此宣布 $\langle\Phi_X,u\rangle\ne0$，也未在最高、最低两个带上预设相同的单条切线。无须有磁权正负两种测度的共同满测集。

## 为什么只测位置不能区分

令 $\zeta$ 是将每个联合谱点的位置概率按 $x\mapsto x/\Lambda$ 缩放后的形状。它是均值零、方差一的概率。以相容向量 $Z$ 测量 $(r,\zeta)$，$r=\Lambda$，在每个有限带给普通有限测度。在整个正轴上，这份测度为
$$
            d(B r^{2\delta})\,d\mathbb P(\zeta) .                   \tag{2}
$$
确实逆权伸缩 $U_l$ 将 $z_r$ 送到 $e^{-\delta l}z_{e^l r}$，而每个 $\zeta(f)$ 不变。对后者的有界可测函数加权，累计测度仍按 $r^{2\delta}$ 伸缩，即得 (2)。没有声明单条实际切线上的条件分布与 $r$ 无关。

取任意实光滑紧支位置窗 $f_1,\ldots,f_k$，令 $G(\zeta)$ 为 $\zeta(f_i)$ 的实多项式。对任意正轴内紧支光滑实窗 $g$，
$$
          \boxed{\qquad
       T(V,g(\Lambda)G(\zeta) Z)
                =\delta\langle V,g(\Lambda)G(\zeta) Z\rangle .
               \qquad}                                             \tag{3}
$$
这在一般逆权即成立，因而只测这些已积分的乘子配对不能推出 (1)。其中包括相对位置的任意固定阶联合矩（有界读数）及长度内紧窗，不要求先有 (1)。若插入任意中心标签，(2) 的伸缩证明一般不能保持标签，(3) 也不作此断言。

证明。令 $\Gamma(A,D)=[A,[H,D]]/2$，对交换窗按链式读。则 $\Gamma(\Lambda,\Lambda)=1,\ \Gamma(\Lambda,G(\zeta))=0$ 于内带。由内部质量型，
$\Gamma(\Lambda,\mu(f))=\mu(x f')/\Lambda$。
将 $f$ 取成 $f(x/r)$ 并在长度变量同时求导，两项抵消。细节可先在有限正内带把 $f(x/r)$ 关于 $r$ 及位置的导数同时用分离窗逼近，因 $r$ 紧且所有位置支撑在共同紧集。固定乘子梯度有共同上界，图乘法由内部型给出，二次标签 $Q$ 用[长度窗逼近](rotation.md#长度乘子)。故全体测试有质量一阶图。用实乘子及 $HZ=0$ 的局部型版本，有
$$
        \langle MAZ,MDZ\rangle
                 =\langle Z,\Gamma(A,D) Z\rangle
$$
于内带成立，先取包含两窗支撑的严格较大带，平滑截断 $Z$。两槽使用楔对合下的实性，或对角平方后极化。$\mu(f)$ 的实结构取内部位置表象的楔对合，参考 08 [径向联络 (1) 前][connection]。取 $A=e^{-r^2/2}$ 在所需长度带的版本和 $D=g(r)G(\zeta)$，仅径向导数有贡献。按 (2) 在 $r$ 上积分一次，正好得 (3)，因为
$$
 \tfrac12\big(-\partial_r^2-(2\delta-1)r^{-1}\partial_r+r^2\big)e^{-r^2/2}
                              =\delta e^{-r^2/2}.
$$
(3) 的测试也可取 $g$ 在零端非零且 $G$ 为常数，另在无穷端快降，直接用指定方向稿的 (3) 极化。对一般 $G$，不擅自撤去零端条件，因角导数平方可有 $r^{-2}$。

## 相对位置以外的量

有一条明确的非线性读数可补缺。取任一 $c>0$，
$$
  \left\langle V,(T+c)^{-1}V\right\rangle-\frac{\|V\|^2}{\delta+c}
       =\frac1{(\delta+c)^2}
        \int\frac{(x-\delta)^2}{x+c}\,d\|E_T(x)V\|^2 .
$$
它正好测 $(T-\delta)V$ 在振子一阶图对偶中的平方范数（除相应常数），不要求 $TV$ 有普通二次范数。(3) 只给这一泛函在上述乘子测试上为零。即使将几乎处处增长和紧性都加强，[两分量反测](two.md)也容许正差。须使用能看到其余图方向的物理约束。

[schur]: ../../20261211-conformal-locality/disk/schur.md
[sign]: ../../20261211-conformal-locality/trap/sign.md
[law]: ../../20261211-ising-c4-03-even-channel/cone/law.md
[iterate]: ../../20261211-ising-c4-03-even-channel/cone/iterate.md
[bottom]: ../../20261211-conformal-locality/marginal/bottom.md
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md

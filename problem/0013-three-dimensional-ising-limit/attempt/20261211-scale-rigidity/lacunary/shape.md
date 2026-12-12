# 角形状统计与径向变分差

采用[径向图 (1)–(4)](density.md)、[一次取等 (1)–(6)](reduce.md)、[局部零频 (1)](ims.md)及 02 [内部双交换子 (1)、(3)、(5)][internal]和各自候选输入。记 $R=\Lambda^2$，$d\nu=w(S)dS$ 是调和初值 $C$ 的长度谱，$Wg=g(\Lambda)C$。$\mu$ 是 02 的内部交换概率测度，$\mu(x)=0$，$\mu(x^2)=R$。用联合谱解释随机形状
$$
                \sigma(g)=\mu\big(g(x/\Lambda)\big)
$$
于 $\Lambda>0$，不在零长度处作除法。

## 结论

设 $t>0$，$g_t$ 是[径向极小元](density.md#完备的径向变分)，$z_t=-w g_t'>0$。记
$$
        \Delta_t=D_w(t)-\kappa^2t^2/n_X(t)\ge0 .
$$
对取值实的有限光滑形状读数 $F=\Psi(\sigma(g_1),\ldots,\sigma(g_n))$，各 $g_i$ 实光滑紧支，定义
$$
   \begin{aligned}
      W^* F W&=a_F(S),\\
      d_F(y)&=\sum_i \partial_i\Psi\,g_i'(y),\\
      B_F&=\sigma(d_F^2)-\sigma(d_F)^2-\sigma(y d_F)^2 .
   \end{aligned}
$$
第一行表示乘法算子，因 $F$ 与长度乘子对易。$B_F$ 有界非负，因为 $1,y$ 在每份 $\sigma$ 下正交且均为单位向量。对任意实 $\chi\in C_c^\infty((0,\infty))$ 有
$$
 \boxed{\quad
     \left|\int_0^\infty a_F(S)(z_t(S)\chi(S))'\,dS\right|^2
       \le \Delta_t
          \int_0^\infty\left[
              (\chi'^2+t^2\chi^2)a_{F^2}
                         +S^{-2}\chi^2 a_{B_F}\right]w\,dS .
      \quad}                                                       \tag{1}
$$
特别若 $\Delta_t=0$ 对某一个 $t$ 成立，那么出现一份与 $S$ 无关的形状概率律 $\pi$，且对所有有界 Borel 形状函数 $F$，
$$
     \boxed{\qquad W^* F W=\pi(F)I,\qquad I_{\rm mag}^* F I_{\rm mag}
                                                    =\pi(F)I .\qquad} \tag{2}
$$
此处 $I_{\rm mag}$ 为先前 $I$ 记号的磁嵌入，等式右侧 $I$ 为相应空间的恒等算子。未假设 $w$ 是幂律。与 t16w [固定点的形状概率][fixed]相比，这里不先取伸缩固定点，输入的是[自由变分取等](reduce.md)，不认定 (2) 中的单形状平均密度已有固定点的显式值。

## 形状乘子的质量代价

对实乘子记 $\Gamma(F,G)=[F,[M^2,G]]/2$。在任何长度内紧段，02 的公式和乘法链式法则给
$$
        \Gamma(\Lambda,F)=0,\qquad \Gamma(F,F)=B_F/R .
                                                                    \tag{3}
$$
确实形式方向为 $\partial_x\mu(g(x/S))=g'(x/S)/S$，另须扣掉 $S$ 本身的变化。由 $\Gamma(R,\mu(f))=2\mu(x f')$ 和 $\Gamma(R,R)=4R$ 得
$$
       \Gamma(S,S)=1,\qquad
       \Gamma(S,\mu(g(x/s)))|_{s=S}
                       =\sigma(y g'(y))/S .
$$
显式 $s$ 导数在 $s=S$ 恰为相反数。将原有的一阶导数减掉 $S$ 的分量，余下平方便是 (3)。取 $\Psi$ 再用同一链式。

为落实乘子的图域，可始终在 $\chi$ 的支撑外多留一层长度截断。将 $\chi(S)g(x/S)$ 在 $S$ 上光滑延成稍大内紧区间上的周期函数，在 $x$ 上有共同紧支，按 $S$ 作 Fourier 展开。系数及各固定阶 $x$ 导数按任意次幂快降。每一项为光滑长度乘子与 $\mu(f)$ 的积，作用在紧长度支撑的质量型域上按质量图收敛。这里每一因子所需的上盖只用上确界、一阶导数及 02 乘子公式，可由
$\|M e^{iuG}v\|\le\|Mv\|+|u|\|\sqrt{\Gamma(G,G)}v\|$
及 Fourier 反演取得。长度因子也可写成 $R$ 的紧支函数。对 $\Psi$ 先在各参数的有界范围外截断再作同样的 Fourier 反演。由此支撑在正长度紧段上的 $\chi(\Lambda)F$ 及其双交换子由上述分离乘子的图极限给出。

设 $h=F W\chi$。用[局部调和向量 (1)](ims.md)代替 $C$，长度范围取到支撑之外。把 $M^2$ 移到该调和向量的项消失，(3) 给
$$
 \begin{aligned}
       \|h\|_t^2
          &=\int\big[(\chi'^2+t^2\chi^2)a_{F^2}
                                +S^{-2}\chi^2 a_{B_F}\big]w\,dS,\\
       \Re\mathfrak m(Wg,h)
          &=\int g'\chi'\,a_F w\,dS
                                     \qquad(g\in\mathcal D_w\text{ 实}).
 \end{aligned}                                                      \tag{4}
$$
次式先对光滑紧支且近零常值的 $g$ 作实极化，再按径向图传递。对 $g_t$ 使用 (4) 后，在 $t$ 质量图中与 $h$ 配对的实部为
$$
      \int(g_t'\chi'+t^2g_t\chi)a_F w\,dS
                         =-\int a_F(z_t\chi)'dS .
$$
因 $h$ 的长度支撑离零，$V_t$ 与 $h$ 在该图中正交。以 $Wg_t-\kappa V_t/n_X(t)$ 代 $Wg_t$ 再用 Cauchy，按[平方差 (4)](density.md)即得 (1)。

## 径向无差时的独立性

若 $\Delta_t=0$，则在正开轴上 $(a_F z_t)'=a_F z_t'$。这里 $a_F$ 有界，$z_t$ 局部绝对连续且严格离零，所以 $a_F$ 局部绝对连续，导数为零。常数可在任一有正有限 $\nu$ 质量的长度段上，以归一的 $W$ 阶梯向量读出。取这一向量在形状谱上的概率为 $\pi$。由可数光滑测试生成概率测度的 Borel 结构，再作有界单调类延拓即得 (2) 首式。次式用[完整约化 (2)](reduce.md)。因此在该条件下，任一单位磁波给出的实际形状和长度是独立的，而非只在某组实预解上取得条件均值。

若另采用 02 [无原子与强振荡][decay]的完整扇区输入，对 $p(g)=\int\sigma(g)\,d\pi(\sigma)$ 有 $p$ 无原子、均值零和方差一。以 $\widehat p(q)=\int e^{iq y}dp(y)$，有
$$
       W^*\mu(e^{iqx})W=\widehat p(qS)
$$
作为长度乘子。该式可由 (2) 对长度阶梯函数和有界形状函数先相乘，再在正紧段取极限。不从压缩结果推断整个 $F$ 保持磁空间。后续[正则性](regularity.md)及[整锥证明](saturation.md)在其余所列输入下排除可变 $w$ 的分支，仍缺 $\Delta_t=0$。

[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[decay]: ../../20261211-ising-c4-02-entropy/front/decay.md

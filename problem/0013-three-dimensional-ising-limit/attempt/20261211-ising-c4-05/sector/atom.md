# 任一固定源的光线原子被相同横窗里的对数纵带能量支配

**ising-05，Lacia，候选证明。** 用[真面条带 (2)–(8)](plane.md)、[探测器位置比较 (1)](comparison.md)、t16w [一次对数 (1)](../../20261211-conformal-locality/horizon/threshold.md)及 07 [窄角重复读数 (2)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、[模型读数 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)和所列全部前件。这里加强[择源下盖 (1)–(2)](energy.md)，不对切线作伸缩平均。

## 结论

固定源切线 $X$。令 $\psi$ 的源物理能量至多 $L$，$n$ 方向光动量 $b\ge b_0>0$。令 $\lambda$ 为**加回中心位置**后的光向交换概率，$w_y=\lambda(\{y\})$。固定 $0<\eta\le1$。则有 $C,K<\infty$，可以对上述整份源带共同选取，使任一固定 $\psi$ 和固定 $0\le h\le1$ 有界 Lipschitz 横窗满足
$$
 \boxed{\begin{aligned}
   \left\langle\psi,
        b^2\sum_{y:w_y\ge\eta}w_y^2 h(y)^2\ \psi\right\rangle
       &\le C\lim_{R\to\infty}\liminf_{\delta\downarrow0}
          \sqrt2\delta\left\|
              \mathbf1_{\{R\delta<|x|<K\delta\log(1/\delta)\}}
                             h(y)D B_\delta^*\psi\right\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
右边为源切线的真实真面梯度，推进方向和长度换元同[真面能量稿](energy.md)。共同常数可依赖 $L,b_0,\eta$，不依赖 $\psi,h$ 及横窗的 Lipschitz 常数。极限仍逐波、逐窗读取。特别任一小横窗内的正原子读数都要求同一横窗有相应下盖。此处对数倍宽的上端依赖所取的能带及权重下限。

## 一组共同的换元测试

在[变角稿 (1)](transport.md)使用[零时条带稿](plane.md#不用模权的换元)的紧 $H=h_1(a,k)p_0(b)$ 和 $f=1$，这里用 $\ell$ 和 $\lambda'=e^\ell$ 作为角参数，避免与光向概率混淆。选 $\widehat g$ 为固定非零光滑函数，支在 $0<q_0\le q\le q_1$，另选 $0<k_0<k_1<q_0$。对
$$
   b_0\le s\le\sqrt2 L,\qquad \eta\le w\le1,\qquad
        q_0\le q\le q_1,\qquad k_0\le k\le k_1
$$
均有
$$
         a=\frac{q^2}{2sw},\quad
      b_{\rm new}=s-\frac{q^2-k^2}{2a}
                  =s(1-w)+sw\,\frac{k^2}{q^2}
$$
在固定正紧段中。令 $H=1$ 于这些 $(a,b_{\rm new},k)$，$p(\ell)=1$ 于相应的 $\ell=\log((q^2-k^2)/2)$。

对每个实 $z$，取横移的源 $\psi_z=U_X(-z e)\psi$，在 $n$ 适配的位置表中 $\psi_z(s,Y,\omega)=\psi(s,Y+z,\omega)$。以 $Y_{\delta,z}(\ell)$ 表其变角波。由 $d\ell=q\,dq/\lambda'$ 和上述紧盒，07 的模型给
$$
 \liminf_{\delta\downarrow0}\int\|\widehat Y_{\delta,z}(\nu)\|^2d\nu
     \ge c\int\frac{ds}{2s}\,d\sigma(\omega)\,
       s^2\sum_{u:\rho_\omega(\{u\})\ge\eta}
           \rho_\omega(\{u\})^2\|\psi(s,z-u,\omega)\|^2 .           \tag{2}
$$
这里 $c>0$ 只依赖共同测试，$d\sigma$ 是内部谱的控制测度。具体先把 $k,\ell$ 换成 $k,q$，对 $k$ 积分。作用于原始 $z_\delta(a,q)$ 范数平方的权是 $(a,q,m)$ 的固定连续有界函数，支在共同紧盒内，$m$ 为目标质量。模型中 $m^2=q^2(1/w-1)$，$b_{\rm new}=(m^2+k^2)/(2a)$ 正是上式。仅保留 $w\ge\eta$ 的谱部分，$k$ 积分有统一正下盖，$q$ 上再积固定的横波平方即得 (2)。迹值使用紧带源的带限版本。

(2) 左侧可以限在
$$
                     R<|\nu|<K_0\log(1/\delta)                     \tag{3}
$$
内，任意固定 $R<\infty$ 及某个**共同** $K_0$。低端消去同[变角稿](transport.md#一条能检测原子的频带)。高端在 $a$ 限于 $H$ 的紧段后，用 t16w 一次对数 (1) 将原始窄角波截在 $|N|\le K_1\log(1/\delta)$，误差在整体二次范数趋零，$K_1$ 只依赖紧段与横频。此时原来 $q$ 的 Fourier 变量 $|\xi|\le C_1\log(1/\delta)$，因为 $N=i a\partial_q$。对 $p(\ell)e^{i\xi q(k,\ell)-i\nu\ell}$，当 $|\nu|\ge K_0\log(1/\delta)$、$K_0>2C_1\sup|\partial_\ell q|$，积分以 $C_N(1+|\nu|+|\xi|)^{-N}$ 控制。积分核在该频段的二次范数趋零，有限 $k$ 宽度和 $H$ 的统一上盖可直接使用。因而无需按 $\psi$ 的原子贡献大小再选 $K_0$。

## 将整轴算式延到当前源

按[真面条带 (5)](plane.md#截取一份真正的降能测试)取固定的 $A_j$，只依赖上节的共同测试。对紧带源 $\psi_z$，该式用 $o(1)$ 的 $d\nu$ 二次范数误差在 (3) 上成立。说明为何不要求当前源本身有有界双代表。

取源能量 $A_X$ 的一个足够高的固定图范数。窄角算式左端按[单轴界](transport.md#一条能检测原子的频带)在该图上有一致算子范数上盖。右端主项由[真面条带 (6)–(8)](plane.md#全面与横向窄带)在源能带上有多项式上盖，按二幂求和仍由一个固定图控制。双代表的稠密性及其误差在 (3) 上趋零，故可先固定图逼近，再送 $\delta\to0$，最后去逼近。所用转移窗不必随双代表改变，因为该稿只选输出紧盒、$\lambda'/a$ 的正紧段和输入 $a,k$ 的一枚共同小邻域。对逐个 $z$ 应用即可。

在 (3) 内，[真面条带 (8)](plane.md#角频的二次估计)和非驻区的估计说明
$$
  \int_{\text{(3)}}\|\widehat Y_{\delta,z}(\nu)\|^2d\nu
    \le C\delta^{-1}\sum_j
       \int_{\mathcal I_{\delta,R}}
                    \|A_j(0,x,z/\delta)W_\delta\psi\|^2 dx
            +o_\delta(1)+o_R(1),                                  \tag{4}
$$
其中 $\mathcal I_{\delta,R}=\{c_1 R<|x|<C_1'K_0\log(1/\delta)\}$，$o_\delta(1)$ 先取极限，$o_R(1)$ 随后取。因 $W_\delta U_X(-z e)$ 对应目标横移 $-z/\delta$，右侧探测器的横坐标如式。常数吸收平方和有限槽数。$o_R(1)$ 对源单位球和横移一致，由该稿共同的二次输入上盖及非驻核二次尾直接给出。$o_\delta(1)$ 至少逐 $z$ 成立，且相应误差有共同上盖。

## 同一横位的积分

先取紧支 $h$。给 (2)、(4) 乘 $h(z)^2$ 再积分，依次用 Fatou、有界收敛和 $z=\delta y$。由于 $Y=z-u$ 是源横坐标，$Y+u=z$ 正是加回中心后的实际读出点。于是 (1) 左侧至多为
$$
       C\lim_{R\to\infty}\liminf_{\delta\downarrow0}
          \sum_j\int_{\mathcal I_{\delta,R}}\!\!\int_\mathbb R
                 h(\delta y)^2 \|A_j(0,x,y)W_\delta\psi\|^2dy\,dx .
                                                                    \tag{5}
$$
紧横窗的长度只乘已消失的误差。取等于一的纵窗于 $\mathcal I_{\delta,R}$，支在将下端减半、上端加倍的条带，Lipschitz 常数至多 $C/R$。将它与 $h(\delta y)$ 相乘后用[缓变比较 (1)](comparison.md)，两重极限中额外小量为零。最后由[真面换元 (2)](energy.md#必要条件)，横窗回到源的 $h(y)$，得 (1)。一般 $h$ 乘递增紧截断，左边单调收敛，右边可直接用未截断的较大正读数。证明全程未令窄角源随 $\delta$ 改变。

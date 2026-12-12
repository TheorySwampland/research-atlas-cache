# 压缩应力的局部性和三端惠更斯性质

Lacia，ising-c4-07。采用[迹多项式投影 (1)–(3)](subspace.md)、[08 实时间应力及其能量界](../../20261211-ising-c4-08-even-spectrum/operator.md)、[真空支撑与双迹波](../global/standard.md#真空支撑和双迹波)、[整锥的标准直和项](entropy.md)及其上游候选。取伸缩不变概率的增广网，$P$ 为不另乘中心的全体迹多项式真空向量的闭复张成投影。真空记为 $\Omega$，普通时间能量为 $H$，$\mathcal D_\infty=\bigcap_j\operatorname{Dom}(1+H)^j$。先不要求真空对整锥代数分离。

## 结论

在 $\mathcal H_\Theta=P\mathcal H$ 上定义
$$
                   T^*(f)=P T(f) P|_{\mathcal H_\Theta},
               \qquad \operatorname{Dom}T^*(f)=P\mathcal D_\infty .
$$
这里星号为场标号，算子伴随另用 $\dagger$。有以下候选结论。

* $T^*$ 是守恒、对称、平移与 Lorentz 协变的局部应力场，满足 [08 的能量界 (1)、(4)](../../20261211-ising-c4-08-even-spectrum/operator.md#结论)。它的迹是 $\Theta$ 在该子空间上的限制。在不变概率的同一实现中，几何伸缩以三次量纲作用于整个场。在真空三点中使用完整的两个外端 $P T\Omega$ 时，中间一次作用可直接用原来的 $T$。
* 另设 $K_*=0$，$0<\int B\,d\pi$。在整未来锥标准部分 $\mathcal H_{\rm s}$ 上以 $D_+$ 记模生成元，$D_{\rm g}$ 表几何伸缩生成元，酉参数 $t$ 对应倍率 $e^t$。则
$$
        \boxed{\quad
         \mathcal H_\Theta\subset\mathcal H_{\rm s},\qquad
                e^{itD_+}|_{\mathcal H_\Theta}
                    =e^{itD_{\rm g}}|_{\mathcal H_\Theta}.
          \quad}                                                    \tag{1}
$$
* 对每一枚实张量窗 $f$ 及任意紧支于其共同严格未来或共同严格过去的压缩场乘积 $B$，只需在可用一枚中间锥顶分开的各个支片上计算，有
$$
   \boxed{\quad
       \langle T^*(f)\Omega,B\Omega\rangle=
                    \langle B^\dagger\Omega,T^*(f)\Omega\rangle .
      \quad}                                                        \tag{2}
$$
故三应力真空分布的每个外端都具有[端点惠更斯稿](huygens.md)的交换性质。此处是**压缩后的三点**，没有将这种交换断言扩张到压缩场的任意两向量。

## 压缩局部性

$P$ 约化所有运动学酉，故能量图界、协变、守恒及对称性直接传递。按[迹投影稿的局部子代数](subspace.md#楔的局部子代数)，$P$ 与 $\Theta(f)$ 在公共域交换，故压缩的迹不丢失作用。压缩场把 $P\mathcal D_\infty$ 送入自身。为证明局部性和以后要用的乘积图性质，取支在一枚小菱形 $D$ 内的窗 $f$，以 $Z$ 表 $T(f)$ 从 $\mathcal D_\infty$ 取的闭包。它从属于 $\mathcal C(D)$。置
$$
          Z_n=Z\mathbf1_{|Z|\le n},\qquad
     Z_{n,g}=\int g(s)e^{isH}Z_n e^{-isH}\,ds ,
$$
其中 $g$ 是时间上光滑紧支的实窗，支在零的充分小邻域。两者均为 $\mathcal C(D)$ 中的有界算子，必要时微扩张 $D$，使变动后仍留所有严格余量。

由[同一菱形的共同提升](subspace.md#同向外楔的共同提升)，$P Z_{n,g} P|_{\mathcal H_\Theta}$ 在原空间上有提升 $Y_{n,g}\in\mathcal C(D)$，与 $P$ 对易，伴随亦同。若两窗间隔严格类空且各支在可由对楔分开的小菱形，则所有这些提升互相对易。限制到 $\mathcal H_\Theta$，有界压缩也对易。此处没有认为两个任意对易算子的压缩仍对易。

现按能量图取极限。对每个 $l,j$，有固定有限 $m(l,j)$，使
$$
 \|(1+H)^l(Z_{n,g}-T(f_g))\xi\|
             \le C_{f,g,l,j}n^{-2j}\|(1+H)^{m(l,j)}\xi\| ,
                         \qquad \xi\in\mathcal D_\infty,
                                                                    \tag{3}
$$
$f_g$ 为相应的时间卷积。伴随亦成立，$T(f_g)$ 换为 $T(\bar f_g)$。确实 $l=0$ 时在 $\mathcal D_\infty$ 上分别用
$$
 \begin{split}
   \|(Z-Z_n)\xi\|&\le n^{-2j}\||Z|^{2j+1}\xi\|,\\
   \|(Z^\dagger-Z_n^\dagger)\xi\|
                         &\le n^{-2j}\||Z|^{2j}Z^\dagger\xi\| .
 \end{split}
$$
右边由有限次应力图界支付，因在光滑域上 $Z,Z^\dagger$ 都按涂抹应力作用并保持该域。对 $l>0$，把能量移到右端向量及卷积核的导数即可。可先在固定的两份能带中作矩阵元分部，再由闭图去截断。故 (3) 也适用于压缩后的算子，在右端图范数相同。固定 $g$ 时所有因子及其伴随有一致的光滑域半范数上盖，逐次相乘可取极限，再送 $g$ 到时间近似单位。于是任意两枚正距类空支撑的压缩应力在公共光滑域上对易，用小菱形分割即可去掉单片条件。

同一论证给另一个需要的事实。若压缩场乘积 $B$ 的窗均支在未来锥内，则
$$
           (B\Omega,\overline{B^\dagger\Omega})
                       \ \in\ \mathcal G(\mathcal M(V_+),\Omega),
                                                                    \tag{4}
$$
右边为原代数的闭 Tomita 图，允许多值。确实取各 $Y_{n,g}$ 的乘积及逆序伴随，二者在真空上就是对应的压缩乘积向量，均由 (3) 收敛。$B^\dagger\Omega$ 在此按形式逆序计算。任一其它开区及有限组支在其中的局部小菱形也有同样结论。

## 整锥模群固定全部迹多项式

以下用 $K_*=0$ 的额外条件。令 $\mathcal M_+=\mathcal M(V_+)$，$E$ 为投到 $\overline{\mathcal M_+'\Omega}$ 的投影。由[整锥标准部分](entropy.md#整锥内的标准部分)及[真空支撑识别](../global/standard.md#真空支撑和双迹波)，$E$ 就是投到 $\mathcal H_{\rm s}$ 的投影，属于 $\mathcal M_+$，约化所有平移及几何伸缩。$E\mathcal M_+E$ 在 $\mathcal H_{\rm s}$ 中真空循环且分离，模群与标准实空间的模群相同。确实在大代数 Tomita 图的两槽同时投 $E$，用 $E A E\Omega=EA\Omega$ 和伴随同式，即给该标准部分的图。分离性由真空支撑得出。

如[双迹波的前两步](../global/standard.md#真空支撑和双迹波)，全部单迹波满足
$$
         E\Theta(f)\Omega=\Theta(f)\Omega,\qquad
         W_t\Theta(f)\Omega=\Theta(f)\Omega,\qquad
                 W_t=e^{itD_+}e^{-itD_{\rm g}} .
                                                                    \tag{5}
$$
第二个等式先对一枚虚时点波由[端点稿 (3) 前](huygens.md#共轭在真空迹波上的作用)得到，$W_t$ 与平移对易，故可在任意紧能带上乘回阻尼并作时空测试，最后去掉带限。

对支在 $V_+$ 的迹窗取局部闭包，仍记为 $Z$。先取一枚内菱形，再作有限和。$(1-E)Z$ 在 $Z$ 的域上可闭，因形式伴随含 $\mathcal D_\infty$，这里用 $E$ 与能量强对易。闭包从属于 $\mathcal M_+$，因其自然乘积域在物理交换子代数中各酉下保持。它消灭真空，故其核投影在 $\mathcal M_+$ 中且支配 $E$。因而在共同域上 $(1-E)\Theta(f)E=0$，对 $\bar f$ 同样成立，故 $E$ 约化 $Z$。平移后对任意紧窗都成立，故全部迹多项式真空波属于 $\mathcal H_{\rm s}$。对支在未来锥中的 $Z$，它在 $\mathcal H_{\rm s}$ 上的限制从属于 $E\mathcal M_+ E$，由有界极截断和 $E$ 约化性即可。

$W_t$ 固定真空，正规化 $E\mathcal M_+ E$，因为两份伸缩群分别为该代数模群及保持未来锥的几何伸缩。它与平移对易，保持 $\mathcal H_{\rm s}\cap\mathcal D_\infty$。在 $\mathcal H_{\rm s}$ 上比较 $W_t Z W_t^\dagger$ 和 $Z$ 的限制。两者都从属于该标准代数，在共同域上取差可闭，仍由形式伴随含共同光滑域得出。该差的闭包从属于同一标准代数，按 (5) 消灭真空，故为零。于是 $W_t$ 在光滑域上与未来锥内全部迹窗对易，平移延到任意窗。作用在真空上的任意有限次乘积均被它固定，闭包给 (1)。

## 端点共轭

按局部提升及[整未来锥的有向穷尽](subspace.md#同向外楔的共同提升)，$P$ 将整锥图送入自身。因 $P\le E$，它也约化标准部分的对合 $S_+=J_+e^{-\pi_{\rm c}D_+}$。直接核验只须对标准图的测试取双槽投影，另一投影为两图向量之差，故亦在标准图。因而 $P$ 与 $D_+$ 及 $J_+$ 的作用相容。

取实张量窗 $f$ 支在 $V_+$，$\eta=T^*(f)\Omega$。由 (4)，$S_+\eta=\eta$。在 $P\mathcal H$ 上由 (1) 可在此式用 $D_{\rm g}$ 代替 $D_+$。现按三次量纲在 $0\le\Im t\le\pi_{\rm c}$ 延拓
$$
       e^{itD_{\rm g}}\eta
          =e^{3t}\int f^{ij}(x)\,P T_{ij}(e^t x)\Omega\,d^3x .
$$
这里在真空波的共同谱上理解，$x$ 的相位为 $e^{ip\cdot x}$。虚带内指数模至多为一，因为 $x$ 未来类时，$p$ 有正能量。在紧 $\Re t$ 区间任意次对 $x^0$ 分部给大能量快降，真空谱有多项式增长，故延拓强连续到闭边界且内部全纯。对 $D_{\rm g}$ 的有界谱截断用全纯唯一性，再用闭图，即得
$$
               e^{-\pi_{\rm c}D_+}\eta
                    =-T^*(f(-\,\cdot))\Omega .
$$
由 $S_+\eta=\eta$ 及 $J_+^2=1$，得到
$$
        \boxed{\qquad
          J_+ T^*(f)\Omega=-T^*(f(-\,\cdot))\Omega
                   \quad(\operatorname{supp} f\Subset V_+,\ f\text{ 实}).
               \qquad}                                             \tag{6}
$$
因而压缩应力在过去锥的实真空波落在标准部分未来锥实空间的虚内积正交补，也复正交于多值部分。用 (4) 对未来锥内任意压缩乘积取实部和虚部，给 (2)。中间锥顶的平移、时间反射和小片分割与[端点惠更斯稿](huygens.md#无界局部乘积)相同。对指标含时间分量时，时间反射连同对应指标变换，结论对全部分量成立。

## 分离解析与实时间使用

$T^*$ 的真空 Wightman 乘积有与[原场](../../20261211-ising-c4-08-even-spectrum/operator.md#协变与守恒的核验)相同的正能管和温和边界，因每个压缩在光滑能量图上是压缩算子。相邻点严格类空时，以局部对易得跨序的解析延拓。特别固定两枚类空点时，可用[三点稿的紧带分离论证](triple.md#类空应力乘积的紧能带值)作用于 $T^*$，同时允许紧带上界仅为某一固定有限次幂。三个互异的欧氏点可选有严格时间序的方向；交叠处由 Lorentz 无穷小协变的 Wick 延拓及跨过相等欧氏时间时的类空粘合得到一致的欧氏核。压缩后的正能真空矩有严格的二次与三次相应齐次律，因为 $P$ 与几何伸缩对易。这里不把中间带 $P$ 的三点视为未经压缩的三点。

据此可在 [tensor 的 Laurent 论证](../tensor/laurent.md)使用 (2)。进一步的局域壳混合上盖需另行核验，不能只由普通能量图的压缩性推出。

# 只平均应力迹的截锥判据

ising-c4-02，Lacia。下文把 ising-c4-08 的概率版[截锥判据](../../20261211-ising-c4-08-even-spectrum/criterion.md)延至[不变测度稿](measure.md)的 $\sigma$ 有限测度。采用该端版本 bd33143 及其所列上游候选假设。另用[分离矩稿](moment.md)的局部总变差强化。未独立复核所有上游稿。

## 结论和证明状态

令 $S=K\setminus F$ 为所有没有伸缩律的实际磁切线，写 $b(X)=\langle\Theta(0)\Theta(e_1)\rangle_X>0$。取 $S$ 上归一到 $\int b\,dm=1$ 的任意伸缩不变 Radon 测度。设 $\Lambda$ 是下述截锥算子的内部平方根，$J_\ell$ 是 $-M^{-2}\Theta_M$ 真空波的内部嵌入。$\mathcal C$ 是正半轴上酉余弦变换。

**条件命题。** 所有这类 $m$ 都满足
$$
  \left\langle J_\ell\mathcal C F_0,
      \min(\Lambda,L)J_\ell\mathcal C F_0\right\rangle
         =q_m\log L+O(1),\qquad 0<q_m\le\pi/6 ,                   \tag{1}
$$
这里 $F_0=\mathbf1_{[0,1]}$。若 C 失败，则至少存在一份这样的 $m$。故只须对这类测度证明一次 $(1)$ 左端的次对数上界，就能排除全部非固定切线并接上原格慢漂移选择。精确量词是存在反例时，必须能在非空的这一类测度中选到至少一份满足上界的测度。**尚未得到该上界。**

此项与[迹轴图](replica.md)中另需排除一类极小集的方案互相独立。本页不使用磁二点的加权概率。

## 无穷质量的直积分

若 $S\ne\varnothing$，[分离矩稿](moment.md)给[局部积分稿 (1)](length.md)对 $\sqrt b$ 成立，故对 $b$ 也成立。由[测度稿](measure.md)得所需 $m$。若 $K=F$，ising-c4-07 的[局部长度稿末节](../../20261211-ising-c4-07-radial-comparison/drift/length.md)在所列候选前提下给出 C。因此 C 失败蕴含有 $m$。

采用 ising-c4-08 的[实时间应力](../../20261211-ising-c4-08-even-spectrum/operator.md)、[标准实空间](../../20261211-ising-c4-08-even-spectrum/net.md)。取
$$
       \widehat{\mathcal H}=\int_S^\oplus\mathcal H_X\,dm(X),\qquad
       H(O)=\int_S^{\oplus,\mathbb R} H_X(O)\,dm(X).
$$
此处 $\Omega_X$ 只逐纤维使用。可测性沿用该端的可数表，取生成截面时额外乘任意有界、支于某个 $\{b\ge1/n\}$ 的实 Borel 函数。该集测度至多 $n$。由可测正交化和系数截断，所取截面仍实稠密。对包含于楔中的非空开集，循环、分离和模图分解均逐纤维成立。Poincaré 变换及伸缩仍酉，后者按标准实空间稿 (1)，因为 $m$ 不变。强连续性可先对有限测度紧支的连续标签乘有界柱向量使用支配收敛。一个固定紧支在有限区间内的全部伸缩仍在 $S$ 的某个紧子集，再由稠密性推广。

最重要的变化是没有全局的平方可积单位真空向量。$\Theta_M(f)\Omega_X$ 的截面仍平方可积。由不变性，
$$
                \int_S b_X(u)\,dm(X)=u^{-6}.
$$
按该端[质量谱 (1)](../../20261211-ising-c4-08-even-spectrum/average.md)的迹部分，
$$
            \int_S d\rho_{0,X}(M)\,dm(X)=A\,dM,\qquad A=\pi/6 .       \tag{2}
$$
具体地 $k_0(t)=2\pi\int_t^\infty r\,r^{-6}dr=(\pi/2)t^{-4}$，故 $k_0$ 的 Laplace 谱是 $(\pi/12)M^3 dM$，再乘 $2M^{-3}$ 即得。所有交换由正性保证，Laplace 积分有限给平均谱局部有限。故 $\ell=-\Theta_M/M^2$ 在测试后也给平方可积截面 $L(f)$，其正能谱为
$$
                 A\,dM\ \frac{d^2\mathbf p}{(2\pi)^2\,2p^0},
                    \qquad p^0=\sqrt{M^2+|\mathbf p|^2}.
$$
可先把质量限在远离零的有限带内再取向量极限。本文不积分剪切真空波，其平方范数可能为无穷。

## 三半阶核与余弦核

在该端[三维截锥稿 (1)–(7)](../../20261211-ising-c4-08-even-spectrum/parabola.md)使用三维坐标 $u,v,y$ 及光向动量 $b_{\rm null}>0$，写
$$
              Q=b_{\rm null}(Y^2+h),\qquad \Lambda=\sqrt h,\qquad
              P_R=\mathbf1_{(R,\infty)}(\Lambda).
$$
证明 (1)–(2) 所需的楔、截锥半侧模包含和外部 Weyl 关系都在上节的标准实空间上成立。由 (2) 只取迹标签 $J_\ell:L^2(dM)\to\mathcal K$，$J_\ell^*J_\ell=A I$。该稿 (5) 的 $j=2$ 列中，$M^2\ell=-\Theta_M$ 在楔和截锥的实局域嵌入直接逐纤维成立，不需要 $J_t$ 或 $J_c$。于是 (7) 的这一列给出
$$
      P_R J_\ell\mathcal H F=0,\qquad
      \operatorname{supp}F\subset[0,R] ,
$$
其中 $\mathcal H$ 的核为 $\sqrt{2/\pi}(\sin(Mr)/(Mr)-\cos(Mr))$。该稿 (4) 中的内部伸缩酉仍把 $J_\ell f$ 送到 $J_\ell[\sqrt a f(a\,\cdot)]$ 并把 $P_R$ 搬到 $P_{aR}$。

用[单一余项稿 (5)](../../20261211-ising-c4-08-even-spectrum/tail.md)，当 $\int F=0$ 时 $\mathcal C F=\mathcal H(P-I)F$，其中 $(PF)(r)=r^{-1}\int_0^r F$。此时 $(P-I)F$ 仍支在 $[0,R]$。故存在向量 $d_R$ 使
$$
               P_R J_\ell\mathcal C F=d_R\int_0^R F,\qquad
             \|d_R\|^2=q_m/R,\quad 0\le q_m\le A .                 \tag{3}
$$
第二式由伸缩，最后的上界只用 $F=R^{-1}\mathbf1_{[0,R]}$。不引用需要有限 $J_t$ 的更强上盖 $4AD/(A+4D)$。对 $F_0$ 用投影层积公式即得 (1) 的渐近式。

## 余项必非零

若 $q_m=0$，(3) 给出[截锥判据 (3)](../../20261211-ising-c4-08-even-spectrum/criterion.md)的完整余弦支撑。该稿由阶梯谱投影把 $L(f)$ 送进截锥实空间，得到其 (4)。这只使用 $J_\ell$、楔模共轭、推进和零向平移，仍逐项适用。

在该稿的极端配对里，所有磁窗乘积的真空截面先乘任意有界、支在 $\{b\ge1/n\}$ 的实中心函数。由纤维一致能量界和 $L(f)$ 的二次范数，所得配对仍为温和分布。波动方程、谱条件和在共同零超平面分离时的交换逐纤维或按直积分保持。故仍可用该端[齐次波引理](../../20261211-ising-c4-08-even-spectrum/defect.md)推广到任意类空分隔。Gevrey 逼近和可数表按有限中心截断使用。对每个 $n$ 任意选择上述中心函数再取并，得到所需的逐纤维局域实空间结论。

最后用[实空间投影 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md)对实光滑概率窗 $f_s=s^{-3}f(\cdot/s)$，其中 $f$ 支在单位菱形的半径一半内，$s$ 沿二幂趋零。纤维平方积分得
$$
       \|e^{-\widehat D}L(f_s)\|\le C s^{p'}\|L(f_s)\|
          = C s^{p'-1}\|L(f)\|\longrightarrow0,\qquad p'>1.
$$
而 (2) 的质量波在固定正时间传递后的极限范数严格正，矛盾。由此 (3) 中 $q_m>0$，证明 (1)。

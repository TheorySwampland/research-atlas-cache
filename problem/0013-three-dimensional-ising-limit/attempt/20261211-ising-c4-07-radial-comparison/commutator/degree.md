# 两个有界楔算子的计数系数

本端 ising-c4-07，Lacia。采用[计数期望](../chart/count.md)、[有限原子奇偶 (2)](../chart/inverse.md)及[局部奇偶](parity.md)的单切线候选输入。以下去掉[乘法区间 (1)](parity.md#乘法不能超出计数区间)中对精确计数有界代表的要求。只需在有限计数子代数工作，允许存在其它无限计数的向量。

## 结论

固定 Borel 集 $I$，$N=N_I$，$\mathcal H_I=\mathbf1_{N<\infty}\mathcal H$，记计数谱投影为 $P_n$。真空计数零。取 $A\in\mathcal A_I$ 和 $B\in\mathcal D_I$ 来自[奇偶稿](parity.md#在有限计数的子代数上)的两端。对实 $-1\le s,t\le1$ 记
$$
       \Phi_s(A)\Omega=s^N A\Omega,\qquad
       \Phi_t'(B)\Omega=t^N B\Omega .
$$
$0^0=1$。正参数用计数期望，负参数再复合 $I$ 上奇偶自同构，故是两端的保真空保幺完全正收缩。定义
$$
                 \mathcal F(s,t)=\Phi_s(A)\Phi_t'(B)\Omega.
$$
在原点邻域有普通 Hilbert 范数收敛的实幂级数
$$
        \mathcal F(s,t)=\sum_{n,m\ge0} s^n t^m F_{nm}(A,B).
$$
其系数满足
$$
 \boxed{\quad F_{nm}(A,B)\in
       \bigoplus_{j=0}^{\min(n,m)} P_{n+m-2j}\mathcal H_I .
       \quad}                                                       \tag{1}
$$
并且 $F_{nm}$ 只依赖两枚向量 $P_n A\Omega,\ P_m B\Omega$。它们各自在计数层中跑遍稠密线性族。对于一般向量，尚不据此断言所有较低次数的双线性系数都连续。关于最高次数见[最高项](highest.md)。

## 共同全纯与系数的稳定性

当 $t$ 固定为实数时，
$$
          \mathcal F(s,t)=\Phi_t'(B)s^N A\Omega
$$
延到 $|s|<1$ 且范数不超过 $\|A\|\|B\|$。另一变量同样成立。这里没有把复参数的 $s^N$ 当作楔代数上的有界映射。

给出一个对后面所有有限分割一致的证明。在实方形 $[-1/2,1/2]^2$ 作双 Chebyshev 展开，使用 $T_j(2s),T_k(2t)$，其中 $T_j(\cos\theta)=\cos(j\theta)$。函数在实方形强连续，因两个算子真空向量连续且算子统一有界，分别用对侧稠密轨道即得强连续。将 $s=(w+w^{-1})/4$ 在 $|w|=2$ 上积分，模至多 $5/8$。这给双系数上盖 $4\|A\|\|B\|\,2^{-j}$，交换变量后另有 $2^{-k}$ 的上盖。故双系数至多
$$
                   4\|A\|\|B\|\,2^{-\max(j,k)} .
$$
对 $|s|,|t|\le1/16$，由 $T_j(z)$ 的两个特征根 $z\pm\sqrt{z^2-1}$ 得 $\left|T_j(2s)\right|\le(5/4)^j$。因此级数一致绝对收敛，给共同全纯延拓，在实方形上先由 Fourier 唯一性确认。特别若一族函数有相同的单变量上盖，并在实方形逐点按范数收敛，则每个固定 Taylor 系数亦按范数收敛，由逐项积分、可和支配及 Cauchy 公式。有限平均或任意凸组合保持这些上盖。

对实 $t$，在 $s$ 上先取系数给 $\sum_m t^m F_{nm}=\Phi_t'(B)P_n A\Omega$ 于小参数。故若 $P_n A\Omega=0$，全行系数为零。交换两边得列条件，双线性即证所述依赖关系。$\mathcal A_I\Omega,\mathcal D_I\Omega$ 均在 $\mathcal H_I$ 稠密，投影后各在相应层稠密。

## 奇格展开

取有限 Borel 分割 $\mathcal P$，记 $K_\mathcal P$ 为奇格个数。对每个格集 $S\subset\mathcal P$ 记 $A_S$ 为[奇偶稿](parity.md#乘法不能超出计数区间)的相应 Walsh 分量，$B_T$ 同理。以每格翻转概率 $(1-s)/2$ 作独立平均给保真空收缩 $\Phi_s^\mathcal P$，在 $\mathcal H_I$ 上由 $s^{K_\mathcal P}$ 实施。对楔取同一作用的对端。于是
$$
      \mathcal F^\mathcal P(s,t)=
            \sum_{S,T\subset\mathcal P}s^{|S|}t^{|T|} A_S B_T\Omega,
       \qquad
     A_S B_T\Omega\text{ 的奇格集合为 }S\mathbin\triangle T .
$$
最后一条因为两端的奇偶自同构在 $\mathcal H_I$ 上由同一酉实施。记该双多项式的 $s^n t^m$ 系数为 $F_{nm}^\mathcal P$，则它只在 (1) 所列的**奇格个数**取值。

取一列递增细化且最终分开任意不同点的分割。$K_\mathcal P\to N$ 逐个有限构形最终成立，故两族收缩在真空向量上范数收敛。于是实方形上 $\mathcal F^\mathcal P\to\mathcal F$。也可直接用
$$
 \|\mathcal F^\mathcal P(s,t)-\mathcal F(s,t)\|
 \le \|B\|\|(s^{K_\mathcal P}-s^N)A\Omega\|
       +\|A\|\|(t^{K_\mathcal P}-t^N)B\Omega\|,
$$
其中用到两端对易。由上节得 $F_{nm}^\mathcal P\to F_{nm}$，再用 $\mathbf1_{\{K_\mathcal P=j\}}\to P_j$ 强成立，即证 (1)。

**范围。** 两端要求分别来自相反的楔。取任意整楔及对楔算子时，可先用有限计数期望，故任意一份原有的有限计数真空投影都保留。若一端来自严格嵌套的同向楔，不能只凭此式取消两端的对易条件。

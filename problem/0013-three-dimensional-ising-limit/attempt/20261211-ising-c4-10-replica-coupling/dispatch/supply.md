# 无穷远源的上盖还要区分内部的第二个方向

ising-max-10，Lacia，2026-12-12。题定目标为[入口](../ATTEMPT.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态的 Comparator C。以下是一个解析反测，针对源能量上盖的证明手段。**没有构造 Ising 切线，亦没有构造整场或否定 C。** 候选、自核，无 Lean 核验。下文用 $x$ 表真面位置、$p$ 表二维动量或其模、$l$ 表内部真长度。公式的单位取自下表，表中原稿只用作对照，未假定实际模型等同于本页的算子。

| 量 | 对照的公式 | Git blob |
| --- | --- | --- |
| 源壳、位移 | [实磁源 (1)–(7)](../orbit/green.md)、[一次位移 (1)–(4)](../orbit/increment.md) | `fab0fab04833`、`cb8afb347544` |
| 热流 | [闭梯度 (1)–(6)](../orbit/heat.md)、t16v [同一时刻 (1)–(2)](../../20261211-tangent-uniqueness/shell/stationary/source-diagonal.md) | `3862662f4f1a`、`48f0c719c276` |
| 实复矩 | 07 [实复矩 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/exterior/moment.md) | `101e06f261d8` |
| 初值、径向变分 | t16y [同槽 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)、[增长 (1)–(6)](../orbit/tracebound.md) | `853c7a513aaf`、`56d2a4fa6d5d` |
| 磁压力 | 02 [真实压力 (1)、(3)](../../20261211-ising-c4-02-entropy/front/variance.md) | `a77af4677601` |
| 单点角谱 | 05 [角动量 (1)–(3)](../../20261211-ising-c4-05/boost/spin.md) | `9f4956f67598` |

## 结论

任取 $0<\delta<1/4,\ d=1+2\delta$。可以同时满足以下各项。

* 磁谱 $d\rho=m^{2\delta-1}dm/(2\pi\Gamma(2\delta))$，二点 $K(s)=s^{-d}$。长度与质量平方有精确径向双交换子、速度一、点迹，以及唯一慢增长的磁标定一调和初值 $C$。可预先指定任意大的有限增长阶来作唯一性。
* 每个实半径的无穷远**磁环**预解有普通范数及能量范数极限，且压缩位置热流满足 $M(t,a)=M(t,0)$ 对所有时间与位移成立。07 的 $b_n=4^n a_n/\binom{2n}n$ 对每个半径、每一阶精确成立。所用的水平动量和能量在同一标量正质量表示内，二次位置和两条轴的一次位置用同一份梯度等距给出，另见[标记实现](supply-mark.md)。
* 但是，有一个和尺度无关的 $B>1$，使
  $$
    \boxed{\quad
       \frac{n(t)D_w(t)}{t^2}=B,\qquad
       \mathcal E(R)\longrightarrow B,\qquad
       \mathcal N(R)\longrightarrow \mathcal L_{\rm real}
                 =B\,\mathcal L,\quad
       \mathcal L=\frac{\pi}{2d\sin(\pi d/2)}.
    \quad}                                                          \tag{1}
  $$
  这里 $n(t)=\int t^2/(m^2+t^2)\,d\rho$ 采用预解式定义。02 的磁压力 $e=E>0$，其全部偏离由一个显式反对称矩阵产生。

因此在实际问题中，即使实复矩的比较达到每一阶零差，尚须证明对照值 $\mathcal L_{\rm real}\le\mathcal L$ 或另作有符号补偿。单用同一时刻的移动热范数不超过未移动值也有相同缺口。

## 内部质量与一份额外分量

置 $w(l)=c l^{2\delta-1}$，$\mathcal H=L^2(w\,dl;\mathbb C^2)$。长度为 $\Lambda=l$，质量平方 $H=M^2$ 用非负闭型
$$
   \mathfrak h(v)=\int_0^\infty
      \left(\left|v_1'+\epsilon v_2/l\right|^2
             +|v_2'|^2+\nu |v_2/l|^2\right)w\,dl ,
        \qquad \epsilon\ne0\text{ 实},\quad \nu>0 .                 \tag{2}
$$
型域为局部绝对连续，$v,v',v_2/l$ 均按权二次可积。由与这三个范数的等价得闭性。端点差的上盖为 $\|v'\|_{L^2(w)}(\int_s^t w^{-1})^{1/2}$，故有连续点迹 $\Phi(v)=v_1(0)$，且 $v_2(0)=0$。质量无零向量，因为零能要求常数第一分量且第二分量零。对光滑实径向乘子 $f,g$，由一阶式立即有
$$
   [f,[H,g]]=2 f'g' .
$$
支撑传播亦有速度一。对波动方程用能量密度 $|\dot v|^2+|v_1'+\epsilon v_2/l|^2+|v_2'|^2+\nu|v_2/l|^2$ 乘光滑移动截断，唯一通量是 $2\Re\langle\dot v,(v_1'+\epsilon v_2/l,v_2')\rangle$，其绝对值不超过密度。先在算子域用型配对，再按初值逼近即可。对零端源可把点迹用 $[0,h]$ 上第一分量的权平均在型反对偶中逼近，故 Fourier 逆像支在 $[-L,L]$ 的偶 Schwartz 质量窗作用在 $\Phi$ 后支在长度 $[0,L]$。

取酉伸缩 $D_a v(l)=a^\delta v(al)$。有 $D_a^* H D_a=a^2H$ 及 $\Phi(D_a v)=a^\delta\Phi(v)$。因此 $\Phi$ 的 $M$ 谱必为正常数乘 $m^{2\delta-1}dm$，可先用 $(1+H)^{-1/2}\Phi$ 定义谱测度再移回权。选取唯一的 $c>0$ 使它为上述 $\rho$，因为 $\Phi$ 的对偶范数平方正比于 $1/c$。以 $I f=f(M)\Phi$ 记磁等距。

$C(l)=(1,0)^{\mathsf T}$ 局部调和且 $\Phi(C)=1$。用近区常值、远区截断的 $C$ 与速度一，即有 $\cos(sM)C=C$ 于局部对偶，$\langle C,I f\rangle=f(0)$。先取紧 Fourier 支撑，后者再按 Fourier 变量的单位段分割，用快速衰减及 $\|C_{\le L}\|=O(L^\delta)$ 求和。所有相同类型的局部调和初值都能按此意义用紧窗平滑成任一给定长度段上的普通算子域代表，取偶 Schwartz 窗 $\phi(0)=1$ 且 Fourier 支撑在 $[-1,1]$，把初值在该段外再留两单位长度截断，然后作用 $\phi(M)$。因此可在每段解 (2) 的零能方程。第一行通量 $w(v_1'+\epsilon v_2/l)$ 必为零，因它恒定且零端可测试常数。第二行解为 $v_2\propto l^{1-\delta+\sqrt{(1-\delta)^2+\nu}}$，另一根不入零端型域。取 $\nu$ 足够大即可排除任意预定有限增长阶内的该分量。这个唯一性只在所指定的阶内成立。

## 同一个严格因子

记 $D_w(t)$ 为标定一的初值 $C$ 上径向能量最小值，$g(0)=1$。径向试探 $g C$ 只用第一分量。其全空间的最小值为 $t^2/n(t)$，因为自由极小元是 $I[t^2/(m^2+t^2)]/n(t)$。径向极小元是
$$
   g(l)=\frac{2^\delta}{\Gamma(1-\delta)}
                    (tl)^{1-\delta} K_{1-\delta}(tl),\qquad
   D_w(t)=c\,2^{2\delta-1}
          \frac{\Gamma(\delta)}{\Gamma(1-\delta)} t^{2-2\delta}.
$$
由 $(wg')'=t^2wg$、衰减和 $-\lim_{l\downarrow0}w g'$ 得出。取任意非负非零的光滑内紧支第二分量 $h$，第一变分为 $2\epsilon\int g'hw/l\ne0$。故径向严格大于自由最小值。由 $n(1)=1/(4\sin(\pi\delta)\Gamma(2\delta))$ 及倍角公式，
$$
     \boxed{\quad B=\frac{c}{c_0}>1,\qquad
             c_0=\frac{4\sqrt\pi\,\Gamma(\delta+1/2)}{\Gamma(\delta)} .\quad}       \tag{3}
$$
第二分量的优化还给 $1<B\le1+\epsilon^2/\nu$，故超额允许任意小。确实 $|v_1'+\epsilon v_2/l|^2+\nu |v_2/l|^2\ge |v_1'|^2/(1+\epsilon^2/\nu)$，再取全空间极小值。

令 $L=H+z,\ U=L^{-1}\Phi,\ N=\|L^{-1/2}U\|^2$。用 02 的磁压力稿 (1)、(3) 的记号，此处 $\delta$ 也等于该稿的斜率。记
$$
      S=\begin{pmatrix}0&-\epsilon\\ \epsilon&0\end{pmatrix}.
$$
在开轴 $[H,l^2]=-4(l\partial_l+\delta)+2S$，因为 (2) 中的一次矩阵系数为 $S/l$。该式可用于 $U$ 以及 $L l^2 U$，零端点源乘 $l^2$ 消失，分部无额外边界。为核对大端，$e^{b l}U$ 在普通和一阶图中皆有限，$0<b<\sqrt z$，直接用 $e^{2b\min(l,R)} U$ 试探 (2) 并吸收权导数 $b^2<z$ 即得。由 $U(l)=z^{\delta-1}U_1(\sqrt z l)$ 得 $H L^{-1} U=U+z\partial_z U=\delta U+l U'/2$，从而
$$
 \boxed{\quad
      W=\tfrac14 L^{1/2}l^2U+(2HL^{-1}-\delta)L^{-1/2}U
              =\tfrac12 L^{-1/2} S U,\qquad
      e=E=\frac{\|L^{-1/2} S U\|^2}{4N}>0 .
     \quad}                                                        \tag{4}
$$
这里 $e=\delta/3-\|lU\|^2/(4N)$，最后一步用径向双交换子给 $\|L^{1/2}l^2 U\|^2=4\|l U\|^2$，与 02 (3) 展开相同，两个对数导数因伸缩都为零。可直接核对，令 $T=L^{1/2}l^2U/4,\ B'=(2HL^{-1}-\delta)L^{-1/2}U$。磁谱积分给 $\|B'\|^2=N\delta/3$，将 $HL^{-1}U=\delta U+lU'/2$ 代入交叉项，分部给 $\Re\langle B',T\rangle=-\|T\|^2$。

下页给[同一空间的无穷远磁源](supply-source.md)，(1) 的后两式也用到上述同一个 $c$。

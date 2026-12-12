# 双点距离的高质量尾只在指定自旋区间

Lacia。用[分离尺度 (1)–(4)](piece.md)和[有序三点 (1)–(4)](triple.md)的模型与上游。取 08 [实时间应力 (1)][stress]、02 [谱标记及接触 (1)][zero]、[单团下盖的证明 (3)–(6)][cluster]。均按候选引用。固定一条实际切线，不取不变平均。以下用 $S$ 表整数静止自旋，$M>0$ 为内部质量，
$$
          H=M^2,\qquad \mathcal J=MS,\qquad
          X_*=\frac{2\mathcal J}H,\qquad P_R=\mathbf1_{R\le M<2R}.
$$
对紧支光滑 $m$ 定义内部乘子
$$
       C_m=\frac12\iint |x-x'|\,m(x,x')\,dp(x)dp(x'),
                         \qquad c=(x+x')/2 .
$$
这里 $p$ 已去横质心。

## 可用的波

在 $db\,dY/b$ 的外部表示中，取 $\omega$ 光滑紧支于 $b>0$。用压缩
$$
                L_\omega u=\int \omega(b,Y)u(b,Y)\,dY\,db/b .
$$
固定一枚右楔，采用以下两类 $v=L_\omega u$ 的有限复线性组合。

1. $u$ 为[分离尺度稿](piece.md)的有界元经固定群卷积和推进 Gaussian 所得的测试，取翻号偶部分。
2. 将第一类中尚未作群卷积的有界元换成 $\Theta(\varphi)$，$\varphi$ 为紧含在楔内一个菱形中的实光滑时空窗，卷积支撑留在楔内。记此类 $v$ 的张成为 $\mathcal V_\ell$。

对任意这些固定的 $v,m$，实 $\chi\in C_c^\infty(\mathbb R)$，任意 $\epsilon>0$ 有
$$
      \boxed{\quad
         \|P_R(\chi(X_*)C_m v-C_{\chi(c)m}v)\|
                              \le C_{\epsilon,\chi,m,v} R^{-4/3+\epsilon},
                       \qquad R\ge2 .
            \quad}                                                   \tag{1}
$$
只对高质量带断言上述作用。特别若 $\chi=1$ 于 $m$ 支撑的全部中点，则可将 $P_R C_m v$ 的自旋限制到 $2S/M\in\operatorname{supp}\chi$，误差同阶。

## 先用平滑核

仍取分离尺度稿的 $F_L$，用 $D(F)=\iint F(x,x')dp(x)dp(x')$。对第一类波，$U\ge \max(L,R)$ 时
$$
 \big\|P_R\big(2\mathcal J D(F_L)-H D(c F_L)\big)v\big\|
                                   \lesssim_\epsilon U^{1/2+\epsilon}.
                                                                    \tag{2}
$$
确实在物理空间先用该稿 (1)，$S$ 参数取 $U$。暂用 $y,z$ 表未去质心坐标，$s=(y+z)/2$。在 $b$ 的正紧段上，
$$
 \begin{aligned}
    2\mathcal J B(F_L)u-H(B(s F_L)-Y B(F_L))u
       &=2b\{N B(F_L)u-a B(s F_L)u\}\\
       &\quad+2k B_0 B(F_L)u+k^2(B(s F_L)-Y B(F_L))u ,
 \end{aligned}                                                       \tag{3}
$$
由 $\mathcal J=bN+kB_0-abY$，$B_0$ 是纵推进。此处 $aY$ 的次序不动。先对 $b,Y$ 作光滑紧支积分，再投 $P_R$。第一行在 $U$ 的对偶图中受控，因任意 $P_R$ 单位向量乘固定的外测试在 $(1+a/U^2)^{1/2}$ 图中一致有界。第二行可把 $k$ 的导数全部移到外测试，$B_0$ 也可分部，费用 $O(L^{-1})$。因此不需要把 $N$ 穿过 $b$ 窗或质量窗估算。

现在使 $m$ 变为 $m(y-Y,z-Y)$，在 $Y$ 的紧测试段之外加光滑截断。对这一族取关于 $Y$ 的 Fourier 级数，参数的频率权放到外测试上，再逐项用 (3) 求和。右边只用有限阶测试半范数，系数快降，$L(y-z)$ 不动。由于 $\mathcal J,H$ 纯内部，左边按原式相加，取外测试 $\omega/b^2$ 后即得 (2)。按分布先在有限自旋上测试，再去此截断，由闭性也得 $P_R D(F_L)v\in\operatorname{Dom}\mathcal J$。

## 去掉折角的平滑

将 $|x-x'|m/2$ 在 $|x-x'|\gtrsim U^{-1}$ 上按二幂分割，每档为上述 $F_L$，$L\le U$，含至多有限个大端补片。记和为 $F^{(U)}$。其余核一致 $O_m(U^{-1})$，对应乘子也是这个上盖。由 (2)，
$$
  \|P_R(X_*D(F^{(U)})-D(cF^{(U)}))v\|
                 \le C_{\epsilon,m,v}R^{-2} U^{1/2+\epsilon}(1+\log U).
                                                                    \tag{4}
$$
以 $e^{itc}m$ 代替 $m$ 时代价至多多项式于 $t$。对
$e^{i(t-r)X_*}P_R D(e^{irc} F^{(U)})v$ 在 $0$ 与 $t$ 间求导积分，继以 $\chi$ 的 Fourier 反演，即得 $\chi(X_*)$ 版的 (4)。此时才去截断，两项的误差至多 $C_{\chi,m,v}/U$。取 $U=R^{4/3}$ 并缩小 $\epsilon$，得 (1)。未对未截的折角波假定自旋图。

第二类波取 $A=\overline{\Theta(\varphi)}$。$A$ 闭对称，谱截断 $A\mathbf1_{|A|\le n}$ 的范数至多为 $n$，属于局域代数。可拆成两枚 Hermitian 元作第一类测试。由 08 应力图，光滑能量域在 $A$ 下不变，也在 $A^*$ 的定义域且作用相同，故 $\Omega$ 有任意阶 $|A|$ 矩。由此真空波相差 $O_j(n^{-j})$ 对任意固定 $j$ 成立，群卷积、Gaussian 和 $L_\omega$ 保持普通范数的误差阶。取 $n=R^{\epsilon/3}$，第一类的上盖只多付 $n$，另用最终两项乘子的有界性即可。这一步也说明何处用到分离尺度稿的线性常数。

## 未选择时的必要区间

若该条 $X$ 有开线段缺陷 $D_X(r,w)=r\Lambda_{X,a_0}(r,rw)$ 不恒为零，则给定任一非空开区间 $I\Subset(0,\infty)$，任取 $0\le f\le1$ 光滑紧支于其中且在一个非空开段恒一，存在 $v\in\mathcal V_\ell$，使对 $m=f\otimes f$ 有
$$
  \boxed{\quad
        \limsup_{R\to\infty} R\sqrt{K_X(1/R)/R}\
             \|\mathbf1_{\{2S/M\in I\}}P_R C_m v\|>0 .
       \quad}                                                        \tag{5}
$$
开区间在负半轴也同样成立。波 $v$ 的自旋是零。特别，若在全部实际切线上各能找出一份这样的 $I,f$，使 (5) 的上极限对 $\mathcal V_\ell$ 全为零，则可接[全律选择](../light/selection.md)。这里的 $R$ 可限于二幂。

为核对存在性，取 02 [单团证明 (6)][cluster] 中一份非零配对，指定位置在 $f=1$ 的开段内。可使未作位置截断的测试为 $\chi_0(b,Y)J_\ell F(M)$，其中 $F$ 为稳定余弦窗，其余固定截断保一次图。$\mathcal V_\ell$ 在迹标记的质量二阶图中稠密。事实上 $\Theta(\varphi)\Omega$ 的正质量波为非零常数乘 $M^2\widehat\varphi\,J_\ell 1$，楔内实测试的复张成在这个标记的物理质量二阶图中稠密。若有正交向量，带上多项式质量权、$M^2$ 和正质量谱后得一份温和分布，谱在闭前锥，消失于楔内，正能量唯一性给全零。因无零质量，原波为零。对各固定测试再用支撑留在楔内的窄群卷积及窄推进 Gaussian，它们与质量对易并在该图中趋于恒等。最后以外部积分逼近所需内部向量，例如先逼近一枚张量再用归一化的对偶外窗收缩。这也给 $\mathcal V_\ell$ 内每个波都有任意阶质量图。

按此将单团证明中的内部测试换成一枚固定 $v\in\mathcal V_\ell$，保留 $\chi_0$ 及其它固定截断。非零性由一次图的配对连续性保持，[正转移 (3)][cluster] 对这份固定测试仍给同阶下盖。丢掉有界的位置截断并积分外变量，得[有序三点 (3)](triple.md)对 $v$ 成立，因所选窄盒只要求在 $f$ 的平台内有一固定正份额。故该稿 (4) 给 $B_R(C_m)$ 的下盖。

写 $h(R)=\sqrt{K_X(1/R)/R}$。若 $R h(R)\|P_R C_m v\|\to0$ 于二幂列，则 $h(R) B_R(C_m)\to0$。确实一档 $L\ge1$ 的贡献至多
$$
      \min(1,2L/R)\,\frac{2h(R)}{h(L)}
                              \big[L h(L)\|P_L C_m v\|\big].
$$
方括号外在两向均有几何衰减，因为 $h$ 的滑动幂在 $(0,1/4)$ 内。$M<1$ 付 $O(h(R)/R)$。这与下盖冲突。最后按 (1) 选支在 $I$ 的 $\chi$，使其在 $f$ 支撑的凸包恒一。误差乘 $R h(R)$ 后趋零，取 $\epsilon<1/3-\delta_+$ 即可。

**边界。** (1) 只把检测限定到线性大小的自旋。它没有给这份谱带的上盖，尤其不把单个光滑位置剖面的图正则性沿重合点直接传给 $C_m$。

[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[cluster]: ../../20261211-ising-c4-02-entropy/vertex/cluster.md

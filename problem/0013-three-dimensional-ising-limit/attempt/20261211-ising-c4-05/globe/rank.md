# 线段缺陷迫使线性多个奇异值同时放大

Lacia，ising-05。取任一枚实际切线，记 $g(r)^2=K(r)$ 为径向磁二点。采用[半阶估计 (3)–(4)](frequency.md)、t13t 的[两磁窗公式 (1)](../../20261211-conformal-locality/shellflux/segment.md)及[单切线内段解析密度 (1)](../../20261211-conformal-locality/light/single.md)，另用 t13s [滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)及其上游。各项按候选输入。下界本身只需内段密度光滑、磁谱上盖和 $w_D$ 的存在。

## 结论

若内段 $\Lambda_a$ 非零，可取三枚沿面内 $x_1$ 方向依次严格分离的小矩形 $D_-,K_0,D_+$ 及实非负 $\chi\in C_c^\infty(K_0)$，令 $D=D_-\cup D_+$，
$$
 f_N(x)=\chi(x)e^{iN x_2},\qquad
 B_N(F,G)=E[w_D(f_N) F G] .
$$
$F,G$ 分别取自两片磁窗张成的复二次闭空间，配对不取共轭。按共轭空间间的算子理解奇异值。有
$$
 \boxed{\qquad
 s_{\lfloor cN\rfloor}(B_N)\ge c\,N/g(1/N)^2
                         \ge c' N^{1-2\beta}\qquad (N\ge N_0) .
 \qquad}                                                           \tag{1}
$$
允许把两片扩大为全部二次读数，结论不变。故对 $1\le p\le2$，
$$
 \|B_N\|_{S_p}\ge c_p N^{1+1/p}/g(1/N)^2,\qquad
                       \|B_N\|_{S_2}\le C N^{1/2}.                 \tag{2}
$$
上盖对全部读数也成立。确实，核为 $w_D(f_N)$ 乘两片对独立边际的相对密度。该密度有统一上盖，故核在边际积下的二次范数至多 $C\|w_D(f_N)\|_2$，用[半阶估计 (4)](frequency.md)即可。这里 $S_1$ 若发散则视为 $+\infty$。

因 $\beta<3/4$，$p=1$ 的下盖严格超过 $N^{1/2}$。若对每条实际切线及上述分离几何，沿某列 $N\to\infty$ 在两片磁线性空间上能证
$$
             \|B_N\|_{S_1}=o(N^2/g(1/N)^2),                          \tag{3}
$$
则按[内段选择稿](../../20261211-conformal-locality/light/selection.md)的其余输入得完整 Comparator C。仅对下述具体压缩矩阵作检验也够。未证 (3)。

## 两端频率矩阵

取一处内段 $(r_0,\ell_0)$ 密度非零，记 $v_0=\ell_0/r_0$。三矩形中心依次为 $0,\ell_0e_1,r_0 e_1$。取实非负光滑紧支窗 $a,\chi,c_+$ 分别支在三矩形、在各自中心为正。缩小几何，使 $x=y+v(z-y)$ 同时落入相应支撑时，$v$ 一直留在 $(0,1)$ 的固定紧段，且 $(|z-y|,v|z-y|)$ 所在小邻域内 $\Lambda_a$ 密度有同一严格符号。下标 $a$ 是接触参数，与左窗无关。

对整数 $m,n$，取
$$
 U_m=\xi(a(y)e^{-i(N-m)y_2}),\qquad
 V_n=\xi(c_+(z)e^{-inz_2}).
$$
将两磁窗公式从 $z=y+r e$ 变回 $z$，令 $\ell=r v$，得
$$
 \begin{split}
 2 B_N(U_m,V_n)&=\iiint e^{i(m-n)y_2+i(Nv-n)(z_2-y_2)}
                             L(y,z,v)\,dy\,dz\,dv,\\
 L(y,z,v)&=r\Lambda_a(r,rv)a(y)c_+(z)\chi(y+v(z-y)),\qquad
                              r=|z-y|.
 \end{split}                                                       \tag{4}
$$
$L$ 是固定紧支光滑函数。令 $s=N(z_2-y_2)$，则右边乘 $N$ 后成为
$$
 \int e^{i(m-n)y_2}
     \left(\int e^{i(v-n/N)s}
           L(y,(z_1,y_2+s/N),v)\,dv\right) ds\,dy\,dz_1 .
$$
括号由 $v$ 分部积分有任意阶 $s$ 衰减，同样适用于外部变量的固定阶导数。$m=n$ 时把 $s/N$ 换成零，误差 $O(N^{-1})$ 一致，再用 Fourier 反演，得
$$
 2N B_N(U_n,V_n)=2\pi\int L(y,(z_1,y_2),n/N)\,dy\,dz_1+O(N^{-1}).
$$
故 $n/N$ 在 $v_0$ 附近一个固定开区间 $I\Subset(0,1)$ 时模有正下界。对 $m\ne n$ 再就 $y_2$ 分部积分，任意固定 $k$ 有
$$
        N |B_N(U_m,V_n)|\le C_k(1+|m-n|)^{-k}.
$$
取充分大的固定整数 $J$，令 $m,n$ 遍历 $J\mathbb Z\cap NI$。按 $k=2$ 的行列求和，去掉对角的算子范数严格小于对角最小模的一半。因此原压缩矩阵所有奇异值至少 $c/N$，阶数至少 $cN$。

## 两侧磁窗的合成范数

对任意有限复数列，
$$
   \left\|\sum_m u_m U_m\right\|_2
      \le C N^{-1}g(1/N)\left(\sum_m |u_m|^2\right)^{1/2}.            \tag{5}
$$
$V_n$ 同样。给 $K(|y|)$ 乘一枚光滑截断，等于一于全部左窗差集。在半径 $h$ 二幂环带上，按[分离导数](../../20261211-conformal-locality/stress/kernel.md)及滑动幂，$j$ 次导数的一次范数至多 $C_j h^{2-j}g(h)^2$。故截断二点的 Fourier 变换在 $|p|\ge c_0 N$ 上由 $C N^{-2}g(1/N)^2$ 上盖。确实 $h\le1/N$ 取 $j=0$，用 $2-2\beta>0$ 求和，$h>1/N$ 取 $j=3$ 并分部积分。固定大半径的尾部光滑。全频也有常数上盖。

面窗合成的 Fourier 变换是 $\widehat a$ 的分离平移线性组合，其二次范数至多 $C\|u\|_{\ell^2}$，例如用平移 Gram 矩阵的迅降。取 $c_0$ 充分小，$|p|<c_0N$ 时由所有中心距该域至少 $c_0 N$，二次范数又有任意阶 $N^{-1}$ 的额外衰减。合并两段给 (5)。最后按左右合成算子的范数给压缩矩阵奇异值上盖，即得 (1)。

**边界。** 从 (2) 中 $S_2$ 的上盖对 $O(N)$ 维压缩直接用 Cauchy，只能给 $S_1$ 的 $O(N)$。在左、右面之间插入有界局部算子时的迹范数估计见[半阶稿末节](frequency.md#两片之间的纯欧氏证明)，该论证尚不能把中间插入换成 $A\chi_0(M)\ell(f_N)$。

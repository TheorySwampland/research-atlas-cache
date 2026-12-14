# 沿一条光锥发生线把截锥削回中盘

本篇与[磁薄窗](packet.md)、[射线恢复](ray.md)、[条件量下界](rate.md)接[贴锥稿](mantle.md)、[条件量二阶响应](responsebound.md)。这是新的单方向检验。全程固定题定临界自由态的一枚实际切线 $X$。采用[磁网][net]、[时间片][time]和 02 [Tomita 图序及单调极限][order]等候选输入。无需给 $X$ 一份不变概率。

## 1　统一的几何

用中心在空间原点的 $D_r=\{|t|+|\mathbf x|<r\}$，锥顶 $(-r,0)$。第一空间坐标为 $x$，第二为 $y$。用
$$
 \begin{aligned}
   n(\theta)&=(-\cos\theta,\sin\theta),\\
   C_r&=\{t+r>|\mathbf x|,\quad t-x<r\},\\
   b_\infty(\theta)&=2/(1+\cos\theta).
 \end{aligned}
$$
$\theta=0$ 是 $D_r$ 与 $C_r$ 相切的方向，$\theta=\pi$ 处截止为无穷。按[方向区域][sort]或[贴锥窗第 1 节](mantle.md)，$C_r=O_r(b_\infty)$，用有限常数先截平再从内穷尽。这里允许实际截止半径与 $r$ 的比大于 $3/2$，[贴锥窗 (3)](mantle.md)的传播证明对每个固定有界上端相同，把图的斜率取得足够接近一即可。

固定一个光滑偶函数 $0\le\zeta\le1$，在 $[-2,2]$ 为零，在 $[-3,3]$ 外为一。对小量 $\lambda>0$ 和 $L\ge2$ 取
$$
  b_\lambda=1+\zeta(\theta/\lambda)(b_\infty-1),\qquad
  b_{\lambda,L}=\min(L,b_\lambda),\qquad
  N_{\lambda,L}(r)=O_r(b_{\lambda,L}).
$$
$\theta$ 取 $[-\pi,\pi]$ 代表。$N_{\lambda,\infty}(r)$ 也按内穷尽读取。用区域指相应代数。对 $O=D,C,N_{\lambda,L}$，记
$$
          R_O(r,z)=(1+z\Delta_{O(r)})^{-1},\qquad z>0.
$$
物理时间的正生成元为 $H$。以下的 $H$ 包含外动量，不是内部质量平方。令 $I=[r_0,r_1]\Subset(0,\infty)$。

**结论。** 任取 $0<s<1/2,\ 0\le\gamma<s$，$w(r)$ 为普通空间中 $C^1$ 的测试列，满足
$$
          \sup_I\big(\|(1+H)w(r)\|+\|w'(r)\|\big)\le B .
$$
则一致于 $z>0$，
$$
 \boxed{\begin{aligned}
   \|(1+H)^s R_O(\cdot,z) w\|_{L^2(I)}&\le C_{I,s}B,\\
   \|(1+H)^\gamma
        (R_C-R_{N_{\lambda,\infty}})(\cdot,z)w\|_{L^2(I)}
                            &\le C_{I,s}B\,\lambda^{1-\gamma/s}.
 \end{aligned}}                                                     \tag{1}
$$
对固定 $\lambda$，$R_{N_{\lambda,L}}w$ 在 $L^2(I;\operatorname{Dom}(1+H)^\gamma)$ 中趋于 $R_{N_{\lambda,\infty}}w$，$L\to\infty$，这里固定 $z$。特别可对另一个有限测度参数同时积分，若测试列有上述共同界。

## 2　削去量是角宽的平方

几何上
$$
     D_r\subset N_{\lambda,\infty}(r)\subset C_r,\qquad
             C_{(1-A\lambda^2)r}\subset N_{\lambda,\infty}(r)
                                                                    \tag{2}
$$
对共同 $A$ 成立。因 $b_\lambda\ge(1-A\lambda^2/2)b_\infty$，在同一锥顶降低这个倍率会把截平面改为 $t-x<(1-A\lambda^2)r$。再把下顶往未来推 $A\lambda^2 r$ 仍包含在内。有限截平是与以 $(-r,0)$ 为下顶、上顶为 $((2L-1)r,0)$ 的菱形作交。

还需要可对物理时间作两侧小平移。存在绝对正数 $c$，对 $a>0$，$|h|\le ca$，
$$
              O(r)+h e_0\ \subset\ O(r+a),                          \tag{3}
$$
一致于足够小的 $\lambda$、所有 $L$，包括 $L=\infty$。对 $C,D$ 直接成立。对削角处写空间位置固定时的开时间区间为
$$
 \begin{aligned}
    |\mathbf x|-r<t<T_r(\mathbf x),\qquad
    T_r(\mathbf x)=\min\Big\{r+x,\
       \min_{|\theta|\le3\lambda}
          \big[r(b_\lambda-1)+|\mathbf x-rb_\lambda n|\big]\Big\}.
 \end{aligned}
$$
确实，点在下锥内时，它比每个边点的过去光锥面更晚，故只要截掉边点的闭未来。在未改动的弧上，原 $b_\infty$ 的每个上界至少是 $r+x$。保留 $r+x$ 也合法，由 $b_\lambda\le b_\infty$。

$T_r$ 局部 Lipschitz。若该区间非空，活跃项的距离 $|\mathbf x-r b_\lambda n|$ 非零，否则 $T_r\le|\mathbf x|-r$。在内角极小点，置 $w=(\mathbf x-rb_\lambda n)/|\mathbf x-rb_\lambda n|$，有
$$
        b_\lambda'(1-w\cdot n)=b_\lambda w\cdot n',\qquad
        w\cdot n=
                \frac{(b_\lambda'/b_\lambda)^2-1}
                     {(b_\lambda'/b_\lambda)^2+1}.
$$
已排除 $w=n$，这也会使时间区间为空。因 $b_\lambda'=O(\lambda)$ 于该小弧，活跃项对 $r$ 的导数 $b_\lambda-1-b_\lambda w\cdot n$ 至少 $1/2$。若端角活跃，其值必等于 $r+x$，在 $T_r$ 可微处可直接用这条仿射上界。故在非空区间上上端对 $r$ 的导数几乎处处至少 $1/2$，下端导数为 $-1$。从某一 $r$ 起非空后就不会再变空。有限截平所加的上端导数是 $2L-1$。这证 (3)，可取 $c=1/2$。

## 3　模预解的平均能量图

简记 $R_r=R_O(r,z)$，$U(h)=e^{ihH}$。由 (3) 与图序，
$$
          R_{r-2|h|}\le U(h)R_r U(-h)\le R_{r+2|h|}.
$$
对任意闭区间 $I$ 与小量 $l>0$，有
$$
    \int_I\langle w(r),(R_{r+l}-R_{r-l})w(r)\rangle\,dr
                          \le C_I B^2 l .
$$
直接移变量，两个端段用压缩界，重叠段只用 $w$ 的一阶差。各配对可测由单调性和极化。对两个夹在同一算子区间内的正压缩，将它们与下端作差，差的平方不超过差本身。故
$$
       \int_I\|(U(h)-1) R_r w(r)\|^2 dr\le C_I B^2|h|.
$$
这里把 $U(h)$ 移到右端时另有 $\|(U(h)-1)w(r)\|\le |h|B$。乘 $|h|^{-1-2s}$ 后在零点可积，谱定理给 (1) 第一行。由 (2) 的夹逼，第二行先在 $\gamma=0$ 成立，右端为 $C_I B\lambda$。再用第一行和谱插值得到一般 $\gamma$。最后 $L\uparrow\infty$ 时，紧含菱形从内穷尽，故预解逐点强收敛。普通范数支配收敛，配合同一插值即得最后的结论。

这里的均方改善来自**在一段半径上先积分**，没有断言固定半径的模预解保持物理时间能量图。最有用的范围是 $\delta_+/2<\gamma<s/2$。此时即使配对端为读取一条发生线付出 $\lambda^{-1/2}$，仍有严格正幂。

[net]: ../../20261211-ising-kac-fold/modular/energy.md
[time]: ../../20261213-single-source-dynamics/work/timeslice.md
[order]: ../../20261211-ising-c4-02-entropy/domain.md
[sort]: ../../20261211-ising-c4-02-entropy/sort.md

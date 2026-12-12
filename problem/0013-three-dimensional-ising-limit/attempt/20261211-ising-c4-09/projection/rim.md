# 截断窗的首根法向在边界层怎样计价

Lacia，ising-max-09。候选。用 04 [一层 (1)–(3)](../../20261211-scale-information/contact/moment.md)（f2248b16），09 [单调权 (5)](../arbor/product.md)（35993015），01 [带标表示 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f）、[二元估计 (4)–(5)](../../20261211-c4-01-dilation-order/audit/reach.md)（545845c2）、[实场差 (3)](../../20261211-c4-01-dilation-order/audit/probe.md)（d918b2bc）。题定实际磁切线，任意正单位。$g(r)$ 为二点根，$h_y(u)=D_y J(u)$。

## 抵达首根

取非负非零有界紧支体窗 $f$，记 $F=F(f)$、$\alpha_f=D F(f)$。本页 $p(f)>0$ 是**倒数剂量**下的留数，即
$$
            J(f/l)=\frac{p(f)}{l-F}+\text{正则项}.
$$
与 01 [截断 (4)](../../20261211-c4-01-dilation-order/audit/front.md)相同。对点方向 $y$ 读 $f$ 的首根单纯性给
$$
         \boxed{\quad
          \alpha_f(y)=p(f) F
             \lim_{l\downarrow F}\frac{h_y(f/l)}{J(f/l)^2}.
          \quad}                                                   \tag{1}
$$
确实 $D_y[1/J(f/l)]$ 对 $f$ 求导的值为 $-h_y(f/l)/(l J(f/l)^2)$，在端点用 $1/J=M/H$ 和隐函数公式。传至点标用 05 [点读数 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）相同的真空核可积支配。固定行只对有界紧支密度及一个点腿取极限，分子分母先分开，$H(f/F)\ne0$。方向积分用 $D_bF(f)=\int\alpha_f(y)\,db(y)$，$b$ 亦为非负有界紧支体窗。

若 $f$ 支在 $Q_L(y)$，$0<a<L$，$L/a$ 为固定倍，记 $w=f|_{Q_a(y)}/F$。当 $F(w)<1$ 时
$$
          \boxed{\quad
     \frac{\alpha_f(y)}{p(f) F}
           \asymp g(L)^2\,\frac{h_y(w)}{1+g(L)^2 J(w)^2}
           \ \gtrsim\ g(L)^2 .
          \quad}                                                   \tag{2}
$$
上盖由 04 一层 (1) 将 $f/l$ 从 $a$ 推到 $L$ 再用 (1)。下盖用 09 单调权 (5) 从半宽 $a$ 的限制增到 $f/l$，再用该式从零出发。最后的粗下盖即使 $F(w)=1$ 也直接从零成立。

## 局部响应在另一份质量下的绝对连续性

设 $F(A)\le1-\rho$ 且 $F(b)\le1$，其中 $0<\rho<1$。则有 $\theta=\theta(\rho)>0$ 使
$$
       \boxed{\qquad
          D_bJ(A)\le C_\rho\, |b|^\theta
                                  (|A|+|b|)^{1-\theta} .
       \qquad}                                                     \tag{3}
$$
$|b|$ 记总质量。零表平凡。取 $R=1+\rho/4$，$z\mapsto D_bJ(z A)$ 在闭圆盘 $|z|\le R$ 全纯且模至多 $D_bJ(R A)$，用虚角正系数。由凸性或正系数，
$$
        D_bJ(R A)\le(4/\rho)J(R A+(\rho/4)b)
                           \le C_\rho (|A|+|b|),
$$
末步用首根余量和单腿正分式。在虚径上则 $0\le D_bJ(i t A)\le |b|$，由 01 实场差 (3) 的实磁荷递增及增量上盖，负 $t$ 用翻转。对右半盘作两常数估计，取 $\theta$ 为从一看到虚径的调和测度，即得 (3)。

## 任意接触切面

设 $0<d\le1$，$F(v)\le1$，$\lambda_2(v)\le1-d$。取 $f\le v$，$F(f)\ge1-d/4$，$f$ 支在 $Q_R(o)$。设 $A$ 位于半径 $R$ 的固定倍范围，$b\le v$ 支在 $A$。若对每个 $y\in A$ 均有
$$
             F(v|_{Q_{2a}(y)})\le1-d/2
                          \quad(a/R>0\text{ 固定}),
$$
则记 $A^+$ 为 $A$ 的 $2a$ 邻域，有
$$
    \boxed{\quad c p(f)g(R)^2|b|\le D_bF(f)
                  \le C p(f)g(R)^2
                               |b|^\theta |v|_{A^+}^{1-\theta}.
       \quad}                                                      \tag{4}
$$
常数允许读 $d$ 和几何倍数。上盖先以固定枚 $Q_{a/2}$ 覆盖 $A$，中心在 $A$。用 (2) 时 $L$ 取足够大固定倍的 $R$，把每份 $w$ 上盖为对应 $Q_{2a}$ 上 $v$ 的限制除以 $F(f)$，其首根倒数至多 $1-d/4$。$h$ 按正系数单调，逐盒对 $b$ 的相应份用 (3) 后相加。下盖只用 (2) 最末项，不需要局部假设。

若 $|y-o|_\infty\ge2R$，则直接用 (2) 在 $y$ 附近取空窗，得到
$$
        \alpha_f(y)\asymp p(f) g(|y-o|_\infty)^2.                   \tag{5}
$$
在此处仍假设 $1-d/4\le F(f)\le1$。常数不读支撑内近点的布置，也不读 $p(f)$ 的大小。

## 法向与真移动量

若另有 $f+b\le v$，则
$$
         D_b F(f)\le F(f+b)-F(f)\le C_d D_b F(f),\qquad
       F(f+b)-F(f)\le D_bF(f+b)\le C_d(F(f+b)-F(f)).
                                                                    \tag{6}
$$
这是 01 二元估计 (5) 中的单场矩阵论证。给出适用细节。对 $f,b$ 取带标表示 $T$，$D$ 为第一块，$Q$ 为跨块，$e$ 为 $D$ 的第一单位向量，补零。$\|(T-F)e\|^2=\|Q^*e\|^2=F D_b F(f)$，最后一步由第二块乘 $\sqrt t$ 后读 $t=0$ 一阶。用 $(F(f+b)-T)(\lambda_2(f+b)-T)\succeq0$ 在 $e$ 上的二次型得第一行所需上盖，因为 $F(f)-\lambda_2(f+b)\ge3d/4$。整窗第一单位向量在第二块投影的平方乘 $F(f+b)$ 即 $D_bF(f+b)$，同 [删取 (1)](escape.md) 的 Rayleigh 差给第二上盖。两个下盖用凸性。带标表示可先在光滑窗用，再以同一正磨光核传递，固定行根单纯，所有用到的方向导数由隐函数公式收敛。这里不要求 $b$ 与 $f$ 分离。

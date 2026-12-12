# 协方差沿正窗的原函数和角前缀

`ising-c4-01` · Lacia。取连通有限铁磁图，$p$ 为非零非负整数窗，$h$ 为任意实方向。沿用[谱稿](ray.md)。[c4-09 的角前缀](../../20261211-ising-c4-09/coefficient/prefix.md)提出任意实背景下的角序及其在零背景的局部二阶检验。这里给出**局部检验**等价的右半平面和矩阵矩条件。它蕴涵[谱稿 (8)](ray.md)及重复正窗的全阶 Hessian 正性。一般图上的该检验尚未证明。

## 一个周期中的测度

令 $Z(z)=E e^{X(z)}$，$Y=X(h)$，取
$$
 C_h(z)=D_h^2\log Z(zp),\qquad L_h(z)=\int_0^z C_h(w)\,dw .
$$
原函数沿右半平面定义，用零附近的解析延拓取零值。$N=\sum_i p_i$，$0<\theta_1<\cdots<\theta_N<\pi$ 是 $M(tp)$ 一个周期中的根。对小实数 $s$，$Z(zp+sh)$ 的对应根写 $z_j(s)$，$z_j(0)=i\theta_j$。令
$$
 a_j=-z'_j(0)=\alpha_j(h),\qquad k_j=\Im z_j''(0),\qquad
 S_h(u)=\sum_{0<\theta_j<u}k_j\quad (0<u<\pi).
$$
整体翻号和复共轭给 $z_j(-s)=-\overline{z_j(s)}$ 及 $z_{N+1-j}(s)=i\pi+\overline{z_j(s)}$，故 $a_j$ 实，$z_j''(0)=i k_j$，$\sum k_j=0$。$S_h$ 在两端附近均为零。取 $D=\{i:p_i>0\}$，
$$
    c_h=\operatorname{Var}(Y\mid \sigma_i=+1\ (i\in D)),\qquad
    d\mu_h(u)=\sum_{j=1}^N a_j^2\delta_{\theta_j}(du)+S_h(u)\,du .
$$
$c_h$ 非负，在 $h$ 支持于 $D$ 时为零。

**分解。** 对 $\Re z>0$，
$$
 \boxed{\quad
   L_h(z)=c_h z+\int_0^\pi\coth(z-i u)\,d\mu_h(u).
 \quad}                                                              \tag{1}
$$
证明如下。写 $Z(zp+sh)=e^{-Nz}P_s(e^{2z})$，$P_s$ 的首项系数 $b(s)$ 是 $E[e^{sY}\mathbf1_{\{\sigma_D=+\}}]$。因而在零背景邻域，
$$
     Z(zp+sh)= 2^N b(s)e^{\sum_j z_j(s)}
                         \prod_j\sinh(z-z_j(s)).
$$
对数关于 $s$ 的二阶导数在零点给
$$
 C_h(z)=c_h-\sum_j a_j^2\operatorname{csch}^2(z-i\theta_j)
                          -i\sum_j k_j\coth(z-i\theta_j).
$$
对 (1) 右边求导，连续部分在 $u$ 上分部积分恰给最末项。测度关于 $\pi/2$ 对称，且支撑离开端点，故 (1) 右边在 $z=0$ 也为零。

## 等价条件

下列三项对每个给定的实方向 $h$ 等价。

* 每个 $0<u<\pi$ 有 $S_h(u)\ge0$。
* 在 $\Re z>0$ 上有 $\Re L_h(z)\ge0$。
* 对
    $$
       B_j(h)=\frac{(-1)^j}{(2j+1)!}
                \kappa_{2j+2}(X(p)^{[2j]},Y,Y)
    $$
    有 $\sum_{r,s=0}^m b_r b_s B_{r+s}(h)\ge0$，其中 $m$ 任意，$b_0,\ldots,b_m$ 为任意实数。

第一项给出正测度，故由 (1) 有第二项。反向取 $z=x+it$，$t$ 在某个开间隙中，
$$
      \Re\coth(x+i(t-u))
             =\frac{\sinh(2x)}{\cosh(2x)-\cos(2(t-u))}.
$$
其周期积分为 $\pi$，在离开 $u=t$ 模 $\pi$ 的紧集上一致趋零，故当 $x\downarrow0$，$\Re L_h(x+it)\to\pi S_h(t)$。第二项给回第一项。

按 $z$ 的奇次系数读取 (1)。$\coth$ 的一阶以上偏导可用 $\sinh$ 的 Euler 乘积作绝对收敛的部分分式展开，故
$$
 \boxed{\quad B_j(h)=\mathbf1_{j=0}c_h+
   \int_0^\pi\sum_{l\in\mathbb Z}(u+l\pi)^{-2j-2}\,d\mu_h(u).
 \quad}                                                              \tag{2}
$$
将 $(u+l\pi)^{-2}\,d\mu_h(u)$ 按 $r=(u+l\pi)^{-2}$ 推前，对 $l$ 求和，加 $c_h\delta_0$，便得到 $[0,F(p)^2]$ 上总变差有限的实测度，其第 $j$ 矩为 $B_j(h)$。第三项等价于此测度非负，因为连续非负函数的平方根可用多项式一致逼近。第一项当然使之非负。反向在 $u\in(0,\pi/2)$ 的无根开间隙中，$r=u^{-2}>4/\pi^2$ 只来自 $u$ 和 $\pi-u$ 两个相同符号的连续贡献，故也有 $S_h(u)\ge0$，另一半由对称得到。三项等价。

若上述条件对所有 $h$ 同时成立，则把 $B_j$ 极化成矩阵后还有全部分块 Hankel 不等式
$$
                 \sum_{r,s=0}^m B_{r+s}(h_r,h_s)\ge0 .
$$
直接在 (2) 推前的正矩阵测度上积分向量多项式即可。

## 与根的速度

(2) 的原子部分按所有正负根求和正好为
$$
             \sum_n \lambda_n^{2j}\,|D\lambda_n(p)[h]|^2 .
$$
因此局部角前缀若非负，则对全部 $j\ge0$ 同时有
$$
       B_j(h)\ge \mathbf1_{j=0}c_h+
               \sum_n\lambda_n^{2j}|D\lambda_n(p)[h]|^2 .         \tag{3}
$$
$j=0$ 即[谱稿加强式 (8)](ray.md)，还可扣除支撑外的条件方差。一般整数窗的前提若获证，任意严格正实窗先由有理数逼近和齐次性得到有限阶结论与有限个根的上盖，再穷尽根列。零坐标固定不动的逼近同理。对于切线，非负光滑紧支窗与受支配方向可取有限自由盒、格胞近似及固定排名极限，前提必须先覆盖任意大小的宿主。

[c4-09 的三枚等剂量推论](../../20261211-ising-c4-09/coefficient/prefix.md)已给出 $N\le3$ 的局部角前缀符号，故此时有 (1)–(3) 的全部正性。另由[三站收缩](normal.md)，只限制支撑站数而剂量任意时已有 $j=0$ 的 (3) 于同支撑方向，不涉及高阶。

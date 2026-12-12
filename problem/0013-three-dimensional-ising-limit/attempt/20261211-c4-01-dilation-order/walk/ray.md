# 沿一枚正窗的全部零点给出逐端正交系

`ising-c4-01` · Lacia。有限图自含代数部分依[两端路径](../phase/path.md)。实际切线版本依下列零点、矩和严格性输入，属候选。主要结果是 (2) 的逐端正交、(4) 的零点插值和 (6) 的收缩式。最后一节的更强上盖仍待证。

## 记号与前提

先取一张有限连通铁磁图，取非零非负窗 $p$ 和有号窗 $h$，要求 $h=pf$，其中 $f$ 有界。写 $X(a)=\sum_i a_i\sigma_i$，$G(a,b)=E X(a)X(b)$。令
$$
   M(v)=E e^{iX(v)},\qquad M_p(t)=M(tp),\qquad H_a(t)=-DM(tp)[a].
$$
以下 $t_n$ 枚举 $M_p$ 的**全部正根和负根**，每个只列一次。采用 Lee–Yang 性、沿射线增长阶数小于二和实根单纯性。有限图最后一项可用[无零域稿的严格二端式](../angle/tube.md#关于正图的基本事实)。在各自单根附近编号并置
$$
 \lambda_n=1/t_n,\qquad
 \alpha_n(a)=\frac{H_a(t_n)}{H_p(t_n)},\qquad
 D\lambda_n(p)[h]=\lambda_n\alpha_n(h).
$$
最后一式是隐函数微分。$\alpha_n$ 是正泛函，$\alpha_n(p)=1$。写 $F(p)=\max_n|\lambda_n|$。

取[路径稿 (1)](../phase/path.md)的路与区间值为共同资料，$\rho$ 为给定资料后任一层 $A$ 的条件律。用 $W_{ab}$ 表按非负端窗 $a,b$ 加权的资料测度，包括两端标签 $x,y$。例如 $W_{pp}$ 中端点权为 $p_x p_y$。记
$$
      r(t)=\int e^{itA(p)}\,d\rho(A),\quad
      u_n=r(t_n)/H_p(t_n),\qquad
      K_{ab}(t,s)=W_{ab}[r(t)\overline{r(s)}] .
$$
未除以 $W_{ab}$ 的总质量 $G(a,b)$。变量 $t,s$ 在用共轭的公式中取实值。

## 正交与端点分布

对任意非负端窗，
$$
 \begin{aligned}
 K_{ap}(t,s)&=\frac{H_a(t)M_p(s)-M_p(t)H_a(s)}{t-s},\\
 K_{ab}(t,t)&=H_a(t)H_b(t)- M_p(t)D^2 M(tp)[a,b].
 \end{aligned}                                                       \tag{1}
$$
第一行用[路径稿 (2)](../phase/path.md)取两源 $itp,-isp$，第二行先把首源改为 $i(tp+\epsilon b)$，令 $s=t$ 后对 $\epsilon$ 求导。于是
$$
 \boxed{\quad
  W_{ap}[u_n\overline{u_m}]=\delta_{nm}\alpha_n(a),\qquad
  W_{ab}[|u_n|^2]=\alpha_n(a)\alpha_n(b),\qquad
  W_{ap}[u_n]=\lambda_n\alpha_n(a).
 \quad}                                                              \tag{2}
$$
第二项说明 $|u_n|^2 W_{pp}$ 是概率，其两个位置独立同律，任一位置对 $f$ 的平均是 $\alpha_n(pf)$。第一项则说把其中一端乘任意位置权后，全部零点仍正交。这两项的结论不同。

## 插值与边端平均

偶性、整函数阶数和零点位置给
$$
  M_p(t)=\prod_{t_n>0}(1-t^2/t_n^2),\qquad
  - (\log M_p)''(t)=\sum_n(t_n-t)^{-2}.                          \tag{3}
$$
这里第二式限于非零点，按对数导数解释。在 $L^2(W_{pp})$ 中，(1) 给 $r(t)$ 对 $u_n$ 的系数为 $M_p(t)/(t_n-t)$。而 $K_{pp}(t,t)$ 由 (1)、(3) 正好等于这些系数模方的和，故
$$
       \boxed{\quad \frac{r(t)}{M_p(t)}
                   =\sum_n\frac{u_n}{t_n-t}.\quad}                \tag{4}
$$
对非根实 $t$ 成立，且在 $|t|<1/F(p)$ 可按 Hilbert 空间幂级数逐项求导。事实上 $\sum_n\lambda_n^2=G(p,p)$，几何级数在任意更小闭圆上一致收敛于该空间。$r(t)$ 的向量解析性还可直接用 Jensen 与单层指数矩上盖。

因此 $1=\sum_n\lambda_n u_n$，对 $0\le a\le Cp$ 在 $W_{ap}$ 中也成立。用 (2) 得 $G(a,p)=\sum_n\lambda_n^2\alpha_n(a)$。又若 $0\le a,b\le Cp$，对任意整数 $k\ge1$ 有
$$
 \left\|[t^k]\frac{r(t)}{M_p(t)}\right\|_{L^2(W_{ab})}
       \le F(p)^{k-1}\sqrt{G(a,p)G(b,p)} .                          \tag{5}
$$
确实逐项取范数后，右侧只须上盖 $\sum_n|\lambda_n|^{k+1}\sqrt{\alpha_n(a)\alpha_n(b)}$，用 Cauchy 即得。

## 收缩式

令 $P$ 为 $L^2(W_{pp})$ 中正交系 $(u_n)$ 的闭线性包投影，$V=(f(x)+f(y))/2$。由 (2) 及两端对称，$V$ 对 $u_n$ 的系数就是 $D\lambda_n(p)[h]$。端点联合测度为 $p_x p_y G_{xy}$，于是
$$
 \boxed{\quad
 \sum_n |D\lambda_n(p)[h]|^2 +\|(1-P)V\|^2_{L^2(W_{pp})}
      = \frac{G(h,h)+G(p,p f^2)}2 .\quad}                            \tag{6}
$$
单用 $\alpha_n$ 的正性和 $\alpha_n(p)=1$，Jensen 只给 $G(p,p f^2)$。式 (6) 省下的量至少为 $W_{pp}[(f(x)-f(y))^2]/4$。若 $f$ 在 $p$ 所见处不为常数，则该量严格正。

等价的概率写法是先令 $n$ 的权为 $\lambda_n^2/G(p,p)$，给定 $n$ 再以 $\alpha_n(p\,\cdot)$ 为位置 $x$ 的分布。设 $\mu$ 是其位置边际，$\pi$ 为 $W_{pp}/G(p,p)$ 的两端联合律，也有边际 $\mu$。则
$$
 E\operatorname{Var}(f(x)\mid n)
      \ge \tfrac14 E_\pi (f(x)-f(y))^2 .                          \tag{7}
$$
在固定有界支撑的光滑正窗下，若 $\pi\ge\delta\mu\otimes\mu$，(7) 给 $\operatorname{Var}(E[f(x)\mid n])\le (1-\delta/2)\operatorname{Var}_\mu f$。例如实际切线上，二点密度在固定紧盒内离开对角有统一正下界，且 $G(x,p)$ 有统一有限上界，故有这样的 $\delta>0$。

## 传至任意实际切线

取非零非负光滑紧支 $p$，用有矩收敛的任一实际切线，$f$ 取光滑有界。采用 [t13s 的严格 Rayleigh 界与增长阶数](../../20261211-tangent-uniqueness/field/rayleigh.md)、[实轴接触稿](../../20261211-tangent-uniqueness/field/touch.md)中所用的 Hadamard 分解前提，以及[切线稿](../phase/limit.md)的格胞和矩输入。原格把端点按 $p$ 的格胞积分乘场单位加权，每端另在格胞内按 $p(x)dx$ 条件分布抽位置。此时乘 $f(x)$ 正好把端窗改成 $pf$。有限自由盒可以按每个格距取足够大，使逐个固定测试的矩沿对角序列收敛到原切线的相应矩。

$W_{pp}$ 的总质量趋于 $G(p,p)>0$，归一后抽取两端位置及随机概率 $\rho$ 对标量 $A(p)$ 的推前的联合极限。位置支撑紧，单层指数矩由[路径稿 (5)](../phase/path.md)上盖，用[切线稿 (4) 后](../phase/limit.md)的随机概率律紧性即可。对该联合极限仍记未归一测度为 $W_{pp}$。对所有连续 $f,g$，端权再乘 $f(x)g(y)$ 给 $W_{pf,pg}$，正负部分按线性分开。特征函数与端点连续有界测试可直接传极限，原场一二阶插入由矩上盖截断后传递。所以 (1) 对所需端窗成立。单层指数矩对极限仍成立，用有理指数及单调上盖即可。以后按极限场自身的零点在 (1)–(7) 推导，不作增长编号的根列极限。(5) 只要求两个端窗分别由固定倍 $p$ 上盖。

## 尚缺的加强

一个更强的目标是
$$
              \sum_n |D\lambda_n(p)[h]|^2\le G(h,h).               \tag{8}
$$
由 (6)，(8) 等价于残差至少为 $W_{pp}[(f(x)-f(y))^2]/4$。单纯两端对称只给投影前反对称部分与各 $u_n$ 正交，不能下盖对称平均 $V$ 自身的残差。若 (8) 成立，则在两非负窗之间的线段上积分，用有限个有相同排名的根再穷尽，得到正负全部零点的倒数序列以 $\sqrt{G(p-q,p-q)}$ 控制的 $\ell^2$ 距离。线段内部 $q-p$ 受相应正窗的固定倍控制，端点取连续极限。此加强及跨格距比较待证。

## 有限数值检查

在本端目录执行 `uv run --no-project --with numpy python -B walk/spectrum.py` 可复算整数窗的 (8) 检查。脚本枚举自旋表，解一个角周期的配分多项式，使用 $\sum_{k\in\mathbb Z}(t+k\pi)^{-2}=1/\sin^2t$ 同时计入正负全体根。把 (8) 右边矩阵减去左边矩阵，取最小特征值。每个站数二至十各抽取一千张脚本指定的随机正图和窗，去掉根太近、偏离单位圆过多或斜率过小的样本。本机保留 8 992 张，未见最小特征值小于 $-10^{-6}$ 的样本。使用的是浮点计算，不涉及 (8) 的一般证明或原格的选择。

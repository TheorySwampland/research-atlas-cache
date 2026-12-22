# 均匀外场的临界磁化与自由立方的响应

在三维最近邻铁磁 Ising 模型的精确临界温度取均匀无量纲外场 \(h>0\)，使 Boltzmann 权多一个 \(\exp(h\sum_x\sigma_x)\)。记 \(m(h)=\langle\sigma_0\rangle_h\)，\(p(h)\) 为每站对数配分函数的热力学极限。用同一格的零场无限自由态定义
\[
  g(x)=\langle\sigma_0\sigma_x\rangle_0,\qquad
  \chi_R=\sum_{Q_R}g,\quad B_R=\sum_{Q_R}g^2,\quad D_R=1+\log B_R,
  \qquad Q_R=[-R,R]^3\cap\mathbb Z^3 .
\]
对所有充分小的 \(h>0\)，有
\[
 \boxed{\quad
    m(h)\ge c\,[hD_{\lfloor h^{-1/3}\rfloor}]^{1/3}
           \ge c'[h\log\log(1/h)]^{1/3},\qquad
    p(h)-p(0)\ge c h^{4/3}D_{\lfloor h^{-1/3}\rfloor}^{1/3}.
        \quad}                                                        \tag{1}
\]
这给出普通均匀外场沿整条临界等温线的下界。推导使用零场原光滑窗的泡图估计，适用于任意允许的二点尺度分支。临界指数 \(\delta\) 的严格大于三及零场固定体窗四阶的正常数下界仍待证明。

## 自由立方中的实场不等式

自由立方 \(Q_R\) 内取整盒总磁矩 \(S=\sum_{x\in Q_R}\sigma_x\)，\(N=|Q_R|\)，\(V=\langle S^2\rangle_0\)，\(d=-\kappa_4(S)/V^2\)。写 \(m_R(h)=\langle S\rangle_h/N\)，\(s_R(h)=\operatorname{Var}_h(S)/N\)。下列两式精确适用于任意有限零场自由铁磁图的均匀场：
\[
  m_R(h)\ge\frac{h V/N}{1+h^2 Vd/6},\qquad
  s_R(h)\ge\frac VN(1-h^2Vd/2).                                      \tag{2}
\]
证明取 \(Y=S/\sqrt V\)，由有限体 Lee–Yang 定理，\(E e^{tY}\) 的零点为成对虚根 \(\pm i y_j\)，含重数。对称性、指数型及 \(E e^{0Y}=1\) 给乘积 \(\prod_j(1+t^2/y_j^2)\)。设 \(u_j=2/y_j^2\)，在原点附近展开对数得 \(\sum u_j=1,\ \sum u_j^2=d/3\)。写 \(L(t)=\log E e^{tY}\)。权 \(u_j\) 下的 Jensen 不等式给
\[
   L'(t)=t\sum_j\frac{u_j}{1+t^2u_j/2}
               \ge\frac{t}{1+t^2d/6}\qquad(t\ge0).
\]
对 \(z\ge0\) 有 \((1-z)/(1+z)^2\ge1-3z\)，故逐项求导得 \(L''(t)\ge1-t^2d/2\)。在 \(t=h\sqrt V\) 代回即得 (2)。两式在原点展开到首个非线性项时均取相同系数，分别为磁化的三次项及磁化率的二次项。[窗的 Lee–Yang 乘积](native-fk.md)

现在回到最近邻临界自由立方，有与 \(R\) 无关的常数
\[
        V/N\asymp\chi_R,\qquad Vd\le C\chi_R^3/D_R .                 \tag{3}
\]
第一式的上界来自逐站求和及 \(\chi_{2R}\le C\chi_R\)。下界在内层放一枚宽 \(\epsilon R\) 的光滑正窗，固定足够小的 \(\epsilon>0\)。六面镜像比较使其自由盒方差保留全格方差的固定份额，滑动红外界再给 \(\chi_{\epsilon R}\ge c\epsilon^2\chi_R\)。窗取未除体积的权，故其方差与 \(R^3\chi_R\) 同阶，而逐站正相关将其上送到 \(V\)。对第二式，在全格放一枚光滑非负窗 \(f(x/R)\)，使其在整个立方上至少为一。零场负四点核逐项非负，且增加铁磁耦合使它单调不减。于是原自由立方的 \(-\kappa_4(S)\) 至多为这枚全格光滑窗的负四阶。该窗方差 \(\asymp_f R^3\chi_R\)，归一负四阶至多 \(C_f\chi_R^2/(R^3D_R)\)，除以原立方的 \(V\) 给出 (3)。[内窗的六面比较](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/interior-cylinder-scale.md) · [同宽泡图上界与滑动红外界](window-bubble-bound.md) · [Ursell 单调性的修正证明](https://arxiv.org/abs/2611.09151)

由 (2)–(3)，每个充分大的 \(R\) 以及每个 \(h>0\) 满足
\[
       m(h)\ge m_R(h)\ge\frac{c h\chi_R}{1+C h^2\chi_R^3/D_R}.        \tag{4}
\]
首步在非负实场用 Griffiths 不等式把盒外的边和自旋接回，再耗尽宿主。并且只要 \(h^2\chi_R^3\le b_0 D_R\)，就有 \(s_R(h)\ge c\chi_R\)。这里的方差是普通均匀场下整个自由立方的热力学响应。

## 随实场选尺

固定足够小的 \(b>0\)，令 \(R(h)\) 为首次使 \(h^2\chi_R^3\ge bD_R\) 的二幂宽。临界 \(\chi_R\to\infty\) 且 \(B_R\le\chi_R\)，故首次跨越存在；固定所有有限尺度再令 \(h\downarrow0\)，可知 \(R(h)\to\infty\)。固定倍径增量的上界及 \(D_R\) 单调，给
\[
       b\le h^2\chi_{R(h)}^3/D_{R(h)}\le C_0 b .
\]
此选尺允许 \(\chi_R^3/D_R\) 在相邻尺度之间下降。取 \(C_0b\le b_0\)，匹配到的同一个自由立方有 \(m_R(h)\ge c h\chi_R\) 和 \(s_R(h)\ge c\chi_R\)。于是 \(m(h)^3/h\ge c D_{R(h)}\)。由红外上界 \(\chi_R\le CR^2\) 及 \(D_R\ge1\)，有 \(R(h)\ge c_b h^{-1/3}\)。固定倍径的泡图可比（由 MMS 或同宽泡图稿式 (7)），故 \(D_{R(h)}\ge c'D_{\lfloor h^{-1/3}\rfloor}\)。同宽泡图稿还给 \(B_r\ge c\log r\)，从而得到 (1) 的磁化界。在 \([h/2,h]\) 上积分磁化下界即得压强界。

也可以直接从无限自由态光滑窗导出 (4)：取 \(0\le f\le1\)，按 \(hf(x/R)\) 施场，(2) 的第一式用于 \(S_f=\sum f(x/R)\sigma_x\)，分母中的站数换成 \(\sum f\)。单调增大各站外场到 \(h\) 后，每站均值至多升到 \(m(h)\)。这一路径只用全格窗估计；自由立方的推导另给同一物理外场下的有限体积方差界。两者都由零场四阶上界起步，(1) 本身不判定原磁窗有非高斯子列。

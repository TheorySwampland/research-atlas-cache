# 临界面的周期曲率严格异号

使用[真实相界 (1)](periodorder.md)和[热反演](tomography.md)的记号和候选前提。本页证实此前未确定的一个符号。三维临界最近邻格的一站六边星，记
$$
   S=\sum_{|v|_1=1}\sigma_v,\qquad g=E(\sigma_0\sigma_{e_1}),
                         \qquad A=\sigma_0 S-6g .
$$
$L$ 是以最近邻热键定标的原格热泛函。则
$$
                 \boxed{\qquad L(A^2)=L(S^2)-72g>0 .\qquad}        \tag{1}
$$
相反，单条中心化边的平方的 $L$ 为 $-2g<0$。因此可在同一固定大周期、每个方向均值都为零的最近邻改键中，使真实相界的二阶项取两种严格符号。没有假设远处的热三点函数为正。

## 1　六点与四点的计数

在任意有限零场铁磁图，$w(U)=\operatorname{Cov}(\prod_{i\in U}\sigma_i,\sigma_x\sigma_y)$，$x,y$ 在给定六点集 $I$ 外，$x\ne y$。有
$$
                       2w(I)\le\sum_{U\subset I,\ |U|=4}w(U).       \tag{2}
$$
取独立副本 $\tau$。给定逐站的 $\eta_i=\sigma_i\tau_i$，两色诱导图上的 $\sigma$ 为各自加倍耦合、零场自由的 Ising。再给出它们的 FK 簇，簇符号独立对称。由协方差的两副本公式，
$$
  w(U)=\tfrac12 E[(\sigma_U-\tau_U)(\sigma_x\sigma_y-\tau_x\tau_y)] .
$$
在 $\eta_x\ne\eta_y$ 且每个簇遇 $U\cup\{x,y\}$ 的点数皆偶时，条件均值为二。其余时为零。事实上各簇偶数已保证 $U$ 中负色为奇数。若 $I$ 满足事件，两个外端所在不同簇各在 $I$ 内先留一枚点。余下四点在每簇皆偶，故可分成两对同簇点。删去其中任一对都留下一个合格四点集。逐记录求和即证。取自由耗尽，再按[热协向量 (4)](thermal.md)用远键作比值送远，(2) 对 $L$ 也成立。

## 2　一站条件恒等式

令 $U_j=\sum_{B\subset I,\ |B|=j}\sigma_B$，$I$ 为上述六邻点，$S^2=6+2U_2$。推到远键时，可先给定中心以外全部自旋，故
$$
       6=L(\sigma_0 S)=L(S\tanh(\beta_c S))
                       =c_2 L(U_2)+c_4 L(U_4)+c_6 L(U_6).
$$
为免近似定号，令 $v=\tanh(2\beta_c)$，$z=v^2$。按六枚独立等概率符号作函数的多线性展开（只为求系数），得到
$$
 \begin{pmatrix}c_2\\c_4\\c_6\end{pmatrix}
   =\frac1{64}\begin{pmatrix}
       -4&16&12\\-4&-16&12\\60&-48&12
     \end{pmatrix}
      \begin{pmatrix}\tanh(2\beta_c)\\\tanh(4\beta_c)\\
                      \tanh(6\beta_c)\end{pmatrix}.
$$
例如三列依次对 $|S|=2,4,6$ 的符号作和，每个符号乘 $|S|$ 及指定子集的符号积。故
$$
   c_2=\frac{v(1+2z)}{(1+z)(1+3z)},\quad
   c_6=\frac{3v z^2}{(1+z)(1+3z)},\quad
   c_4+c_6/2=\frac{v z(3z/2-1)}{(1+z)(1+3z)} .
$$
下节给 $z<2/3$、$6g c_2<1$。由 (2) 和 GKS 的 $L(U_4)\ge0$，
$$
             6\le c_2 L(U_2),\qquad
                    L(S^2)\ge12/c_2>72g.
$$
$\sigma_0^2=1$ 及 $L(\sigma_0 S)=6$ 即给 (1)。

## 3　所需的粗数值界

只用三维红外界的精确系数、简单路上盖和一个有限整数不等式。记归一化环面积分为 $\int$，
$$
          C(k)=\tfrac13\sum_j\cos k_j,\qquad W=\int(1-C)^{-1}.
$$
下证 $W<1.520$。由[长方平台稿红外截断](plateau.md)的证明，临界二点的 Fourier 密度满足
$0\le\widehat G\le[6\beta_c(1-C)]^{-1}$，不存在零频剩余。由 $\int\widehat G=1$ 得 $\beta_c\le W/6$，从而 $z\le(2\beta_c)^2<2/3$。由对称性 $g=\int C\widehat G$，丢掉负半部并用 $C$ 的分布对称，
$$
  6\beta_c g\le\int_{C>0}\frac{C}{1-C}
       = W-1+\frac12\int\frac{|C|}{1+|C|}
       \le W-1+\frac1{2(1+\sqrt6)}<0.665 .
$$
用到 $\int C^2=1/6$ 及凹性。有限图高温展开中，从含两源的图中抽掉一条简单连接路，剩下偶图求和由原分母上盖。每步除首步外至多五种选择，故 $5\tanh\beta<1$ 时自由磁化率有限，有限集判据给 $\beta_c\ge\operatorname{arctanh}(1/5)>0.202$。所以 $v\ge5/13$。$v/\beta_c$ 随 $\beta_c$ 递减，$(1+2z)/[(1+z)(1+3z)]$ 也递减。代入端值有
$$
         c_2/\beta_c\le\frac{5/13}{0.202}
           \frac{1+2(5/13)^2}{(1+(5/13)^2)(1+3(5/13)^2)}
                       <1.49 .
$$
故 $6g c_2<0.665\cdot1.49<1$。

给出 $W$ 的有理上盖以便直接复算。由对称性和单调收敛，
$$
   W=\sum_{n\ge0}\int C^{2n},\qquad
   \int C^{2n}=36^{-n}\binom{2n}n
                  \sum_{j=0}^n\binom nj^2\binom{2j}j .
$$
后一式数 $2n$ 步返回原点的路，先选一轴所占步数，再用 Vandermonde 恒等式合并其余两轴。至 $1024$ 含端点的和小于 $1.502$。以下是已运行的纯整数判定，内层用相邻项之比。

```python
from math import comb

p = 1
for n in range(1, 1025):
    term = 1
    total = 1
    for j in range(n):
        term = term * (n-j)**2 * (4*j+2) // (j+1)**3
        total += term
    p = 36*p + comb(2*n, n)*total
assert 1000*p < 1502*36**1024
```

尾项只算 $C\ge0$ 再乘二。在 $[-1,1]^3$ 用 $1-\cos s\ge11s^2/24$，$C^{2n}\le e^{-11n|k|^2/36}$，延伸高斯积分至全空间。在其余部分用 $1-C\ge11/72$。故
$$
    \int C^{2n}\le
       \frac{2}{(2\pi)^3}\left(\frac{36\pi}{11n}\right)^{3/2}
             +2e^{-11n/36}
        \le 0.267 n^{-3/2}+2e^{-11n/36}.
$$
$1024$ 以后总和小于 $0.017$。这给出的余量足够，不使用临界点或内能的数值拟合。

## 4　从星到周期波

按[差分 (2)–(4)](difference.md)和[热反演第 1 节](tomography.md)，热核的键中点 Fourier 矩阵 $\widetilde K(q)$ 可积，离零光滑、实对称。单键给 $\int\widetilde K_{11}=-2g$。六边星在该相位约定下的向量是 $a_j(q)=2\cos(q_j/2)$，展开有限和给
$$
            \int a(q)^{\mathsf T}\widetilde K(q)a(q)=L(A^2)>0 .
$$
因而有两片严格异号的开集，各自可取非零有理频率及实极化。取[二阶剪切 (8)](rectify.md)的中点余弦表，热系数恰为对应二次型。各表每一方向平均零，关于同一个半格中心反演对称。通约周期后用[全周期相界 (1)](periodorder.md)即得真实曲率异号。下一页将用这两个开集在[原温度上精确调临界](balance.md)。

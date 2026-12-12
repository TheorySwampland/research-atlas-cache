# 由局部平方余量支付真实长度的指数矩

Lacia，ising-max-02。接[磁预解方程 (1)](jet.md)、[局部估计 (1)–(4)](estimate.md)与[正交化 (1)–(5)](normal.md)（74bde526）及同一批候选前提。$\|u\|_1^2=\|u\|^2+\|Mu\|^2$，$Q=\Lambda^2,\ H=M^2,\ L=H+z$。以下指数只乘真实长度。对每条实际切线，固定 $I'\Subset I^\circ$ 为正实轴内紧区间。

## 结论

存在只依赖上述区间和共同估计的 $s>0,C<\infty$，对一切常数 $0\le c\le3$，
$$
  \boxed{\quad
     \sup_{z\in I'}\|e^{s\Lambda}\partial_z^k G_c(z)\|_1
         \le C^{k+1}k!\left(\int_I\|G_c(z)\|_1^2\,dz\right)^{1/2}
                                         \quad(k=0,1,\ldots).
        \quad}                                                      \tag{1}
$$
$G_c$ 是完整磁预解波和两枚参考波之差。对于[垂直分量](normal.md#长度也可一同保留) $Y_X$ 有
$$
     \sup_{z\in I'}\|e^{s\Lambda}\partial_z^k Y_X(z)\|_1
          \le C^{k+1}k!\left(\int_I E_X(z)\,dz\right)^{1/2} .        \tag{2}
$$
可另缩小 $s$。其要点是右端随局部缺陷一起变小。直接对三枚预解波各自取指数上盖不能给出此项。

## 有界长度权的型差

全篇内积右线性。设 $A=e^{\ell(\Lambda)}$，$\ell$ 为实光滑、无穷端恒定，$\|\ell'\|_\infty\le s\le1$。有
$$
 \begin{aligned}
    |\langle A^2 u,Lv\rangle-\langle Au,L Av\rangle|
                      &\le C s\|Au\|_1\|Av\|_1,\\
    \Re\langle A^2 u,Lu\rangle
                      &=\|L^{1/2}A u\|^2-\|\ell'(\Lambda) A u\|^2.
 \end{aligned}                                                      \tag{3}
$$
确实对 $p=Au,\ q=Av$，用 $e^{it\ell(\Lambda)}$ 共轭 $L$，一次项由实参数非负二次式与二次项 $\ell'(\Lambda)^2$ 极化得 $C s\|p\|_1\|q\|_1$ 的界。将 $t$ 延到虚单位得 (3)，因有界光滑长度窗作为一阶图乘子有界，窗大小只影响延拓存在性，不影响一次项的界。

此外，取 $F$ 为磁预解方程中的任意固定次导数，窗对长度的导数用下标 $r$，有
$$
 \begin{aligned}
   \Re\langle A^2 F,(LQ-2QL)F\rangle
      =-\|L^{1/2}\Lambda AF\|^2
                  +\langle AF,(1+6r\ell_r+r^2\ell_r^2)(\Lambda) AF\rangle .
 \end{aligned}                                                      \tag{4}
$$
先在有界窗上用双对易子极化得
$\Re\langle A^2 F,L Q F\rangle=\Re\langle Q A^2 F,L F\rangle+
4\langle F,r A A_r F\rangle$。再对 $r A$ 用平方梯度式。$Q$ 可由大端截断去窗，合法性见方程稿的热积分图估计。这里没有把乘子 $A$ 的一致算子范数用于 (4)。

## 同时截长度和参数

取 $I'\Subset I_1^\circ\Subset I^\circ$，光滑实窗 $0\le\chi,\psi\le1$ 支在 $I^\circ$，$\chi$ 在 $I_1$ 为一，$\psi$ 在 $\chi$ 的支撑邻域为一。取光滑递增有界 $\rho_n(r)$，正轴上 $\rho_n(r)=r$ 于 $r\le n$，$0\le\rho_n'\le1$ 且大端恒定，令
$$
         \ell(z,r)=s\chi(z)\rho_n(r),\qquad A=A(z)=e^{\ell(z,\Lambda)} .
$$
对于 $F=G_c$，在[微分式 (2)](estimate.md#固定参数的算子估计)的 $k=0$ 用 $\psi^2 A^2 F$ 测试。第二导数分部，留两份主项
$$
          \int\psi^2 \big(4z\|L^{1/2} A F'\|^2+
                                   \|L^{1/2}\Lambda A F\|^2\big)dz .
$$
这里 $F'$ 为参数导数。具体估计如下。

* 由 (3)，$\Re\langle A^2 F',L F'\rangle$ 所差至多 $s^2\|A F'\|^2$。$s$ 取决于 $I$，可吸收。
* (4) 余项至多 $C\|AF\|^2+C s^2\|\Lambda A F\|^2$。分部后导到 $A^2$ 的一项由 (3) 控为
  $C s(\|\Lambda AF\|_1+\|AF\|_1)\|AF'\|_1$。确实 $\|\rho_n(\Lambda)p\|_1\le C(\|\Lambda p\|_1+\|p\|_1)$ 一致成立，可对 $\rho_n(r)/r$ 用图乘法上盖。
* 其余一阶项由 (3) 控在 $C\psi^2\|AF\|_1\|AF'\|_1$，导到 $\psi$ 的项另用 $C|\psi\psi'|\|F\|_1\|F'\|_1$，在此 $A=1$。常数项只需 $C\psi^2\|AF\|^2$。

故取 $s$ 充分小并吸收，得
$$
  \int \psi^2(\|A F'\|_1^2+\|\Lambda A F\|_1^2)
       \le C\int(\psi^2\|A F\|_1^2+|\psi'|^2\|F\|_1^2).
$$
取 $R\ge1$，用在 $r\le R$ 为一、$r\ge2R$ 为零的光滑截断拆开 $A$。前段作为一阶图乘子的界至多 $C_R$，后段除以 $r$ 后去掉 $A$ 的标量因子，其上确界及一阶导数至多 $C/R$，所以
$$
       \|A F\|_1\le C_R\|F\|_1+(C/R)\|\Lambda A F\|_1 .
$$
先选足够大的固定 $R$ 吸收。$I_1$ 上因 $A$ 不随参数变化，用一维图值 Sobolev 不等式得到 $k=0$ 的 (1)，先对截断成立。送 $n\to\infty$ 用普通空间 Fatou、强收敛及图弱闭性。

## 参数解析性

用[局部估计 (4)](estimate.md#固定参数的算子估计)，$F$ 在 $I'$ 的某个固定复邻域上有未加权的一阶图解析上盖 $C(\int_I\|F\|_1^2)^{1/2}$。在稍大实段还有刚证的指数界。对任何整数 $j\ge1$ 在 $j-1\le r\le j+2$ 用光滑长度窗 $\varphi_j$，取单位宽的共同光滑分割。实段上 $\|\varphi_j(\Lambda)F\|_1$ 多得 $C e^{-sj}$，因窗乘 $e^{-sr}$ 的一阶导数也有这个上盖。在以 $I'$ 点为心的小上、下半圆上用两常数定理，半径固定且直径留在稍大实段内。圆内半径缩半后直径的调和测度有一致正下界 $\theta$，故一阶图上仍多得 $C e^{-s\theta j}$。可逐个单位范数对偶测试使用最大模，再取上确界。小端另用一枚固定窗。乘回 $e^{s'\Lambda}$ 后按图算子范数开销 $C e^{s' j}$ 求和，取 $0<s'<s\theta$，用 Cauchy 得全部 (1)。

取 $c=\delta(z_*)$，其右端由局部估计稿 (5) 后的论证控制。$Y_X$ 只多乘解析系数及加上一枚 $U_2$ 乘局部误差量级的解析系数。$U_2$ 在固定复邻域有一致的小指数长度图上盖，可由热分片的 $e^{-a\Re z}$ 和长端 Gaussian 直接求和，或将 $(m^2+z)^{-2}$ 的余弦原像按单位段切开，原像和固定次数导数均有共同的指数尾。小端单独用预解本身的图和长端之差。故 (2) 成立。

特别在[回归等式 (1)](energy.md)的非零向量 $v$ 上，
$$
    \|e^{s\Lambda} v\|_1^2
            \le C(\|v\|^2+\|Mv\|^2).
$$
这用 (2) 在 $z=1$、不变性及[磁方向 (3)](normal.md#任一测度与原格回归)。上式常数不支付 $\int 1\,dm$，即使该量无穷也适用。没有由长度的指数矩推出质量大端或静止自旋的一致衰减。

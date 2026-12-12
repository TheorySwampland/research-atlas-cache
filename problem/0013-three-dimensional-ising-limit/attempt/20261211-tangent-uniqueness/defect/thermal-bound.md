# 无迹平移与镜奇余项给出严格小于二的热维数上界

固定三维最近邻临界自由态。采用[镜奇首项](mirror-rank.md)、[热双臂准乘](../thermal/product.md)及同题另一尝试的[分离应力](../../20261211-conformal-locality/stress/separated.md)和[平移公式](../../20261211-conformal-locality/stress/contact.md)。这些输入皆为待复核推导。本页不使用尺度协变。

**结论。** 存在固定 $c,\eta>0$ 使
$$
       \boxed{\quad P(r,R)\ge c (r/R)^{2-\eta}
                       \qquad (1\le r\le R).\quad}                \tag{1}
$$
这个结论是[盒边 Simon–Lieb 界](../scale/boundary.md)的另一证法。盒边稿保留了额外的易感率信息。令 $p_s=P(1,s)$，于是
$$
             \frac{R^3 p_R}{r^3 p_r}\gtrsim (R/r)^{1+\eta},
      \qquad \frac{R^2 p_R}{r^2 p_r}\gtrsim (R/r)^\eta .
$$
特别是面上热扰动不再是临界幂的边界情形。前述维数的说法只指滑动幂界，没有先证明指数存在。

## 双镜奇的上盖传给切线

任取 $s_n\to\infty$，抽一枚磁场切线 $X$。按[归一约定](../ATTEMPT.md)，两点轴向单位可取原格 $g_{s_n}$，与固定探针定标只差可比因子。固定充分小 $h>0$，令
$$
                   p(h)=\liminf_n P(\lfloor h s_n\rfloor,\lfloor s_n\rfloor).
$$
取 $F$ 读半径 $C_1 h$ 的球内资料，翻号偶，并关于过球心的两张正交镜都为奇。取 $A$ 只读距球心至少 $d_0$ 的区域。则对任意可积的这两个读数有
$$
               |E[F A]|\le C h^{1+\gamma} p(h) E|F| E|A|.         \tag{2}
$$
常数可依固定 $C_1,d_0$。由切线的欧氏不变性，只须取原点处两张坐标站镜。对有界连续柱函数在格上实施两种反射及翻号投影。以 $e_1$ 为第一法向，热键沿第三坐标，故[镜奇稿 (1)](mirror-rank.md)的分母标记关于第二镜不变，分子恰为零。用该稿 (2) 的余项及准乘，固定倍径之差只给常数。选达到下极限的子列即得 (2)。再用相对联合密度上界及 $L^1$ 逼近即可。此步对每个固定 $h$ 先取极限，球心、标记位置或逼近读数无需在 $h$ 间作共同选取。

## 任意切线都有统一的平移响应

取固定光滑非负概率窗 $f$ 支在半径 $1/8$ 的球内，$f_t=f(\cdot-te_1)$。由原格两点幂界、一致分离下界和正性，固定 $M>2$ 充分大使
$$
              E X(f) X(f_2)-E X(f) X(f_M)\ge c_0>0
$$
对所有切线成立。因此有某个 $t\in[2,M]$ 使
$$
           |\partial_t E X(f)X(f_t)|\ge c_0/M.
$$
取紧支光滑无散度速度 $v$，在 $te_1$ 的半径 $1/3$ 球内恒为 $e_1$，在其半径 $2/3$ 球外为零。例如以 $u=x-te_1$，取 $\nabla\times[\chi(u)(e_1\times u)/2]$。令 $H=e(v)$ 为其对称梯度。它是无迹张量，支撑距两枚磁窗均有固定正距。对 $A=X(f)X(f_t)$，由[平移公式 (3)](../../20261211-conformal-locality/stress/contact.md)，
$$
       |\langle T(H)A\rangle|\ge c_0/M,\qquad E|A|\le C.          \tag{3}
$$

## 用半径 $h$ 的同一剪切测试展开

以固定光滑径向概率窗 $\rho$ 作 $\rho_h(x)=h^{-3}\rho(x/h)$，$\rho$ 支在单位球内。由[应力测试的 $C^2$ 界](../../20261211-conformal-locality/stress/limit.md)及[重叠磁阶稿 (1)](../../20261211-conformal-locality/stress/contact.md)，把 (3) 中 $H$ 换成 $H*\rho_h$ 只改变 $O(h)$，常数一致。亦可用固定盒分割后逐盒作分离壳表示。

在实对称无迹矩阵空间中，固定五枚基 $B_j$，各是某对正交单位矢量的对称张量积。三枚取非对角项，另两枚取适当转过四十五度的非对角项。写 $H(z)=\sum_j H_j(z)B_j$。每个 $T(\rho_h(\cdot-z)B_j)$ 对球外 $A$ 可用半径 $C_1 h$ 内的壳函数 $F_{h,z,j}$ 表示，由[壳表示 (4)](../../20261211-conformal-locality/stress/separated.md)，
$$
                         \|F_{h,z,j}\|_\infty\le C h^{-3}.
$$
由张量的反射协变，可取此函数的翻号偶、关于上述两个单位矢量的法平面均奇的部分。具体地，原壳函数在球外所有读数上均代表相应插入，将它关于两面分别取奇部，所代表的张量插入不变。应用 (2)，
$$
  |\langle T(\rho_h(\cdot-z)B_j) A\rangle|
                         \le C h^{-2+\gamma}p(h).
$$
只在 $z\in\operatorname{supp} H$ 使用，所需 $d_0$ 可固定。把此式乘 $|H_j(z)|$ 求和积分，以分布的线性连续性及 (3) 得到
$$
                   p(h)\ge c h^{2-\gamma}.                         \tag{4}
$$
积分时只用配对值，故无需让各个壳代表联合可测。此处的正下界来自平移，未使用应力的迹为零。

## 回到原格长区间

固定任意充分大的整数 $L$。若
$$
          \liminf_{r\to\infty} P(r,Lr)< c L^{-2+\gamma},
$$
选取达到下极限的序列，以 $s_n=Lr_n$ 取磁场切线，在 (4) 取 $h=1/L$ 即矛盾。因此对 $r\ge r_0(L)$，$p_{Lr}/p_r\ge c' L^{-2+\gamma}$，其中 $c'$ 与 $L$ 无关，用了一次[准乘](../thermal/product.md)。选 $L$ 使 $c' L^{\gamma/2}\ge1$，沿半径乘积迭代，尾端固定倍数及有限个初始尺度用常数吸收，再用一次准乘得 (1)，可取 $\eta=\gamma/2$。

# 有界长度中心的统一局部正性

本次推导，atlas-56。保持[固定面积计数](energy.md)的记号。$X$ 是[题定](../../../problem.md)的光滑三维簇，$\rho(X)=1$，$H$ 是模挠的 ample 正生成元，$d=H^3$，$k=d^{1/3}$。以下从整曲线的次数与限制斜率推出结论，无需让所给的点或曲线在族内移动。

## 定理

固定 $E\ge1$ 及 $0<\delta<1$。存在只依赖于 $E,\delta$ 的 $A,K,B$，使 $k\ge K$ 时，令
$$
                 U_A=X\setminus\bigcup_{HC\le Ak} C .
$$
所去的整曲线至多 $B$ 条。取任意互异点 $x_i\in U_A$ 及以 $x_i$ 为支撑的零维理想 $\mathfrak a_i$，令 $e_i=e(\mathfrak a_i)$ 为 Hilbert–Samuel 重数。假设
$$
                \sum_i e_i\le E,\qquad
                t_i\ge0,\qquad
                \sum_i e_i t_i^3\le(1-\delta)^3 .
$$
则以下结论同时成立。

1. 对正规化映射为 $f:\bar C\to X$ 的任一整曲线 $C$，令
$$
       m_i(C)=\sum_{y\in f^{-1}(x_i)}
                         \operatorname{ord}_y(\mathfrak a_i\mathcal O_{\bar C}) .
$$
   有
$$
                     HC\ge k\sum_i t_i\,m_i(C).                 \tag{1}
$$
   这等价于在同时吹起上 $\pi^*H-k\sum_i t_i F_i$ 为 nef，其中 $\mathfrak a_i\mathcal O_{\rm Bl}=\mathcal O_{\rm Bl}(-F_i)$。其立方为 $d(1-\sum_i e_i t_i^3)$。特别地，令所有权重相等，得到联合 Seshadri 常数至少为体积上界 $k/(\sum e_i)^{1/3}$ 的 $1-\delta$ 倍。
2. 置 $b_i=\lfloor t_i k\rfloor$，则联合限制
$$
                H^0(X,H)\longrightarrow
               \bigoplus_i H^0\big((\mathcal O_X/\mathfrak a_i^{\,b_i+1})(H)\big)
                       \quad\text{满射}.                       \tag{2}
$$

总长度有界时自动可以取有界的 $E$。例如每点的长度 $l_i$ 给 $\mathfrak m_{x_i}^{l_i}\subset\mathfrak a_i$，故 $e_i\le l_i^3$。对通常的多点 jet 取 $\mathfrak a_i=\mathfrak m_{x_i}$ 即可。由加权 Hölder 对偶，(1) 还给出
$$
              HC\ge(1-\delta)k
                  \left(\sum_i\frac{m_i(C)^{3/2}}{\sqrt{e_i}}\right)^{2/3}.
$$
定理对 $U_A$ 内的全部互异点组同时成立，允许点组由任意对应联系。

## 限制斜率与高重数

令 $U$ 为[高重数估计](multiplicity.md#定理)所用的开集，即只去掉 $HC\le\eta k$ 的整曲线。取绝对常数 $C_0$，使任何遇 $U$ 的整曲线，记 $q=HC$，满足
$$
            \mu_{\max}(f^*\Omega_X^1)\le C_0 q/k .
                                                               \tag{3}
$$
这由[高次对称幂在 $U$ 上生成](multiplicity.md#横向符号的转化)直接得到。对 $f^*T_X$ 的每个向量丛商取高次对称幂再用生成所需的 $H$ 扭转，其行列式非负，给该商斜率下界 $-C_0 q/k$。故有 (3)。

若 $s\in H^0(X,H)$ 非零，$v=\operatorname{ord}_C s$，且在各点 $s$ 局部属于 $\mathfrak a_i^{u_i}$，则
$$
                \sum_i (u_i-v)m_i(C)\le q(1+C_0 v/k).
                                                               \tag{4}
$$
理由是 $v$ 阶绝对主符号在 $\bar C$ 上给出 $\operatorname{Sym}^v(f^*\Omega_X^1)\otimes f^*H$ 的非零截面。所有低阶 jet 在稠密开集为零，拉回后处处为零，故这一截面在奇异分支上方也正则。$v$ 次偏导把 $\mathfrak a_i^{u_i}$ 送入 $\mathfrak a_i^{\max\{u_i-v,0\}}$，由乘积的 Leibniz 法则即得。因此截面的零除子次数至少为 (4) 的左边。用 (3) 及特征零曲线上对称幂的斜率估计得到 (4)。

## 两个截面的选取

令 $\beta=\delta/(4E^{1/3})$，取
$$
                      u_i=\lfloor(t_i+\beta)k\rfloor .
$$
对正整数 $u$ 有
$$
        \operatorname{length}(\mathcal O_{X,x_i}/\mathfrak a_i^u)
                                  \le e_i\binom{u+2}3.
$$
事实上在无限剩余域上，取 $\mathfrak a_i$ 的三个一般线性组合形成参数约化 $J_i$。可在特殊纤维环中取三个一次齐次参数，得到 $\mathfrak a_i^{n+1}=J_i\mathfrak a_i^n$ 对大 $n$ 成立，故二者重数相同。$J_i$ 为正则序列，商长等于 $e_i$，按其幂过滤即得不等式。

设 $\beta k\ge4$。用加权三次范数的三角不等式，
$$
 \begin{aligned}
   \sum_i e_i\binom{u_i+2}{3}
       &\le\frac d6\sum_i e_i(t_i+2\beta)^3\\
       &\le\frac d6(1-\delta+2\beta E^{1/3})^3
        =\frac d6(1-\delta/2)^3 .
 \end{aligned}
$$
因 $h^0(H)\ge d/6$，在 $k$ 充分大时可取两个独立截面都满足所需理想条件。

若 (1) 失败，记 $m=\sum_i m_i(C)>0$。此时 $C$ 遇到某个支撑点。只要先令 $A\ge\eta$，这样的 $C$ 遇 $U$，可应用 (4)。又 $q<k\sum t_i m_i(C)\le km$，代入得
$$
                  (\beta k-1-v)m\le C_0 v q/k
                                      \le C_0 v m .
$$
于是两个截面沿 $C$ 的泛重数均至少为 $\beta k/(2(1+C_0))$。由于秩一和原始性，每个 $H$ 除子都整，故两者正常相交。在 $C$ 泛点的二维正则局部环中，两式都属于极大理想的相应次幂，故交长至少为该阶数的平方。由此
$$
              q\le\frac{4(1+C_0)^2}{\beta^2}k .
$$
因此取
$$
              A=\max\{\eta,64(1+C_0)^2 E^{2/3}/\delta^2\}
$$
便与该支撑点属于 $U_A$ 矛盾，证明 (1)。由[固定面积计数](energy.md#固定归一化面积下全部整曲线的统一条数界)得所删曲线的条数界。上述推导到次数上界为止只需要支撑点在 $U$ 内，且 $k$ 满足 $\beta k\ge4$ 和 $d(1-(1-\delta/2)^3)/6\ge2$，这部分还可用于随 $k$ 变化的参数。条数界使用固定的 $E,\delta$。

## 吹起与限制

吹起上每条不被收缩的整曲线由其像的正规化提升，相应的 $F_i$ 交数为 $m_i(C)$。在垂直曲线上，由 $-F_i$ 的相对正性，所给类也非负。又 $F_i^3=e_i$，可在 $x_i$ 邻域用单个中心的吹起，其相对很 ample 线丛 $\mathcal O(-F_i)$ 的 Hilbert 多项式与 $\mathcal O_{X,x_i}/\mathfrak a_i^n$ 长度的首项比较给出该式。各不同中心互不相交，混合项中含 $F_i$ 及 $\pi^*H$ 者也为零，给出定理中的立方。

为证 (2)，一开始对 $\delta/2$ 选取 $A,K,B$，必要时增大 $K$。于是 $k$ 充分大时 $\sum_i e_i((b_i+3)/k)^3\le(1-\delta/2)^3$。在同时对数解消 $\mu:Y\to X$ 上，仍以 $F_i$ 表示各理想的除子，故
$$
                         \mu^*H-\sum_i(b_i+3)F_i
$$
nef-big。由 Kawamata–Viehweg 消没及 Leray 的低次单射，
$$
          H^1\left(X,\mathcal O_X(H)\otimes
              \mathcal J\!\left(\prod_i \mathfrak a_i^{b_i+3}\right)\right)=0 ,
$$
这里 $K_X$ 平凡。由 [Skoda 定理，Lazarsfeld 定理 3.13](https://arxiv.org/pdf/0901.0651#page=21)，在每个支撑点乘子理想包含于 $\mathfrak a_i^{b_i+1}$，而这些理想的商只有零维支撑。故 (2) 成立。

## 曲线芽

给定任意固定正整数 $r$，取一个光滑曲线芽的长度 $r$ 截断，在形式坐标中
$$
                         \mathfrak a=(w_1,w_2,z^r).
$$
这是参数理想，重数为 $r$。取 $b=\lfloor(1-\delta)k/r^{1/3}\rfloor$，模 $\mathfrak a^{b+1}$ 对应的单项式包括恰好所有
$$
                 w_1^{i_1}w_2^{i_2}z^j,\qquad
                        i_1+i_2+\lfloor j/r\rfloor\le b .
$$
因此任意这样的芽都能由 $H$ 截面在其上实现直到 $r(b+1)-1$ 阶的全部一元 jet。这个阶数与 $k$ 的比可通过预先增大 $r$ 取得任意大的固定下界，所避开的曲线集合允许依赖 $r$。该结论控制指定高阶曲线芽上的限制，把它转化为只依赖切向的对称微分还需另外论证。

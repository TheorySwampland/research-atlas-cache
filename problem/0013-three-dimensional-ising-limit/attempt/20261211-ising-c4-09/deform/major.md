# 删键弱源流的全部倒根前缀和

采用[输运 (5)–(10)](transport.md)的两张有限铁磁图 $A\ge H$。正窗 $v$ 在 $A$ 上沿删键路径推成弱源窗 $w=T_0(v)$。记 $y_n^J(v)$ 为 $M_J(t v)$ 的正零点，按重数递增排列，令 $\lambda_n^J(v)=y_n^J(v)^{-2}$。本页的 $\lambda_n^J$ 只指零点，热单位另写为 $\lambda_R^{\rm th}$。

## 完整前缀序

对任意整数 $k\ge1$，
$$
     \boxed{\qquad
        \sum_{n=1}^k \lambda_n^A(v)
                  \ge\sum_{n=1}^k\lambda_n^H(w),
        \qquad
        \sum_{n\ge1}\lambda_n^A(v)=\sum_{n\ge1}\lambda_n^H(w).
     \qquad}                                                       \tag{1}
$$
所以[方差匹配的整数阶](moment.md)还可以换成任意实 $q>1$ 的倒根逆平方幂和。两图有共同传递群时可用全一窗及对称分配，把各自的 $\lambda$ 除以各自的总磁化方差后直接比较。这里只比较正窗，其方向沿有序改键路径匹配，不是任意图与任意背景下的角前缀。

### 零点和微分

先假设有限图在整条路径上连通，$v$ 逐站严格正。删键参数为 $s$，当前弱源窗为 $v(s)$，$V=G(v,v)$ 不变。下文省略 $s$，点表示沿流求导。全正窗上由 Lee–Yang 及指数型的偶整函数乘积，
$$
        P(t)=\log Z(t v)=\sum_{n\ge1}\log(1+\lambda_n t^2),
                      \qquad 2\sum_n\lambda_n=V.                  \tag{2}
$$
这些零点全部单纯。按[环面零点](modulus.md#预备)的非零同号法向，$|dM(yv)/dy|$ 在全部实根及整段路径上有共同正下界。确实，给定任一站为正的条件配分在路径与紧相位环面上从不为零，且各 $v_j(s)$ 有正下界。路径逐段有界速度，因此在任一光滑段
$$
                |\dot y_n|\le C(1+y_n),\qquad
                        |\dot\lambda_n|\le C'\lambda_n .
$$
对固定有限图，常数允许依赖最小正场和键表。由 Jensen 零计数与统一指数型也有 $y_n\gtrsim n$。故可在 (2) 中沿参数逐项求导，$\sum_n |\dot\lambda_n|<\infty$。

### 两份正测度的乘积

记 $r_j=(Gv)_j$，$d_{ij}=\tfrac12\operatorname{Cov}(\sigma_i\sigma_j,\sigma(v)^2)=r_j L_{ij}(v)$。则有两份支在 $[0,\lambda_1]$ 的概率 $\mu_j,\nu_{ij}$，分别满足
$$
     \frac{m_j(t v)}{t r_j}=\int\frac{d\mu_j(x)}{1+t^2x},\qquad
     \frac{B_{ij}(t v)}{t L_{ij}(v)}=\int\frac{d\nu_{ij}(a)}{1+t^2a}.
                                                                    \tag{3}
$$
第一份是正实部磁化表示，第二份是输运 (8)。零权键可略去。对 $i\ne j$，严格正窗使 $d_{ij}>0$，直接保留 $v_i v_j\operatorname{Var}(\sigma_i\sigma_j)$ 项并用 GKS。对第一式乘 $v_j r_j$ 求和，再对 (2) 求 $t$ 导数得到
$$
            \sum_j v_j r_j\mu_j=2\sum_{n\ge1}\lambda_n
                                      \delta_{\lambda_n} .          \tag{4}
$$
这里用紧支测度的 Stieltjes 变换唯一性。

记 $a_{ij}\ge0$ 为当前从 $ij$ 分给站 $j$ 的删键速度。沿弱源流求导得
$$
       \dot P(t)=\sum_{i\ne j} a_{ij} m_j(t v)
                           \big[t L_{ij}(v)-B_{ij}(t v)\big].
$$
将 (2)、(3) 代入，除以 $t^2$，再用
$$
 \frac{(1+t^2a)^{-1}-(1+t^2x)^{-1}}{a-x}
                       =\frac{-t^2}{(1+t^2a)(1+t^2x)}.
$$
在零点取幂系数，逐项即得对多项式 $f$ 的恒等式
$$
    \boxed{\quad
       -\sum_n \dot\lambda_n f(\lambda_n)
        =\sum_{i\ne j} a_{ij} d_{ij}
            \iint a\,\frac{f(a)-f(x)}{a-x}\,d\nu_{ij}(a)d\mu_j(x).
          \quad}                                                    \tag{5}
$$
对角取普通导数。用多项式一致逼近 $f'$ 再积分，利用左侧的绝对可和性和右侧分差的一致控制，(5) 适用于 $[0,\lambda_1]$ 上每个 $C^1$ 函数。因此对非减 $f$ 右端非负。取在 $[0,\lambda_{k+1}]$ 为零、在 $[\lambda_k,\lambda_1]$ 为一的光滑非减函数，沿路径积分即得 (1)。两端的总和相同已由 (2) 给出。

若图不连通，可在所有图上加同一组趋零正键，必要时将输入 $v$ 全部坐标加同一小量。对严格正 $v$，$r_j\ge v_j$ 保证弱源流关于图参数连续。再从严格正窗向下逼近有零坐标的情形，使用[输运稿末节](transport.md)。零点按重数连续，因整函数在复紧集一致收敛且全部零点均实。幂和比较可用 $\sum (\lambda_n-a)_+$ 是各前缀和减 $ka$ 的上确界，再按 $q(q-1)a^{q-2}$ 积分。

## 真实临界格上指定的热方向

继续采用[热方向 (1)–(7)](thermal.md)的 $W,w_j,V,b_j,D_j,r_j$ 与原始上游输入，另用 t13s [任意固定排名的单纯性与正间距](../../20261211-tangent-uniqueness/field/rayleigh.md)。取固定非负非零光滑紧支 $v$，在全部足够大正实宽度上，对每个固定 $k\ge1$ 有
$$
      \boxed{\quad
       0<c_{v,k}\le\partial_b\sum_{n=1}^k\frac{\lambda_n}{V}
                                       \le C_{v,k}<\infty .
           \quad}                                                   \tag{6}
$$
这里 $\partial_b$ 为只给真实原格短键增强的导数，磁窗固定，故 $\partial_b V=2V$。允许 $R$ 的下限依赖 $k$。$k=1$ 给 $F/\sqrt V$ 的严格热导数。$k$ 可以任取大整数，但没有对 $k\to\infty$ 的统一正常数。

先在含有支撑的充分大有限连通自由图取微分，按各自的实际 $D_j,r_j$ 定标 $b_j=w_j r_j/D_j$。如有某个 $w_j=0$，直接取 $b_j=0$。此时沿反向弱源流，一阶源速度恰为 $-w$。因为零点逆平方对源是二次齐次，(5) 成为
$$
    \sum_n (\partial_b\lambda_n-2\lambda_n) f(\lambda_n)
       =\sum_{j:w_j>0} w_j r_j
            \iint a\,\frac{f(a)-f(x)}{a-x}\,d\nu_{j}(a)d\mu_j(x),
                                                                    \tag{7}
$$
$\nu_j$ 指 $e(j)$ 的速度测度。只在有限图中用全频绝对可和性。对只选前 $k$ 枚的 $f$，左侧取自由耗尽时只要这些根和其邻近间隙保持单纯。按 t13s 的输入，对大 $R$ 有 $\lambda_{k+1}\ge c_k>0$、$\lambda_k-\lambda_{k+1}\ge c'_k>0$、$\lambda_1\le C$。各固定 $R$ 的有限自由图足够大时亦可取同一半下盖。有限图估计中若磁窗有零坐标，环面法向仍各项不为零，只须保留一枚非零源站给出根导数的下盖。

给定 $0<\eta<c_k/4$，所有活动站都有
$$
                     \nu_j([a_*,\eta])\ge c_*>0                    \tag{8}
$$
对某些 $a_*,c_*$ 成立。为证，按[实轴保序](real.md)，$B_j(T)/L_j\ge B_j(1)/L_j\ge c_0>0$ 于 $T\ge1$，后一步用 (3) 和 $\lambda_1\le C$。选固定 $T$ 使 $1/(T\eta)<c_0/2$。$(\eta,\infty)$ 上的积分对 $B_j(T)/L_j$ 贡献至多 $1/(T\eta)$，故 $\nu_j([0,\eta])\ge c_0/(2T)$。再用热方向 (6) 取另一个充分大的固定实强度 $T'$ 排除 $[0,(T')^{-2}]$ 上一半以上的这份质量。该估计在原无限格得到，固定 $R$ 时只需两份固定强度的实轴不等式，所有足够大自由盒也成立，常数略缩即可。由此得 (8)。

在 (7) 中选择前 $k$ 的非减 $f$。只保留 $x=\lambda_1$ 及 (8) 的区间，分差至少为 $1/\lambda_1$，故右侧至少为
$$
      \frac{a_*c_*}{\lambda_1}
        \sum_j w_j r_j\mu_j(\{\lambda_1\})=2a_*c_* ,
$$
等式用 (4)。除以 $V$ 即得严格下盖。上盖只需在间隙中取 $\|f'\|_\infty\le C_k$，再用 $\sum w_j r_j=V$。最后在每个固定大 $R$ 上自由耗尽，有限源、有限重权和相关的导数在复紧集一致收敛，由单根的隐式微分传递左侧固定前缀，得到 (6)。

这个严格序沿热方向成立。将相同方向换成格距的对数导数，(5) 的非负权尚无对应推导。

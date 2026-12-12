# 同一条原格轴上的固定二次扣除与正能量

沿用[曲线配对](matching.md)、[扣方差整函数](entire.md)和两稿所列候选输入。另用[实场的逐核比较][real]。本稿只在一条实际格轴上加场。令 $\sigma_j=\sigma_{j e_1}$，$G_j=E\sigma_0\sigma_j$，$u_s$ 是格宽分母 $s$ 的磁场单位。

## 只需原格的一个数

轴上磁化率
$$
                 \chi_{\rm ax}=\sum_{j\in\mathbb Z}G_j<\infty
$$
由磁幂下指数 $\alpha>1/2$ 保证。它只按原格求一次。对实紧支光滑线窗 $h$，记 $b_j=(u_s/s)h(j/s)$，定义
$$
          I_s(h)=\tfrac12\chi_{\rm ax}\sum_j b_j^2
                          -\log E\exp\left(\sum_j b_j\sigma_j\right).
$$
则沿取得切线 $X$ 的全部正实宽度列，
$$
 \boxed{\quad
    I_s(h)\longrightarrow I_X(h):=
      \tfrac14\iint_{\mathbb R^2}(h(t)-h(r))^2 K_X(|t-r|)\,dt\,dr
                                      -\log\widehat Z_X(1;h\,dt).
       \quad}                                                       \tag{1}
$$
$h\,dt$ 表示嵌入该直线的测度。对紧支且分片 Lipschitz、仅有有限个跳跃点的有界实窗，(1) 仍成立。$I_X$ 在任一有限线窗表的实参数上解析，连同所有固定阶导数在实紧集上收敛。

原格上要用的恒等式为
$$
   \chi_{\rm ax}\sum b_j^2-\sum G_{j-k}b_j b_k
                   =\tfrac12\sum G_{j-k}(b_j-b_k)^2 .
$$
其右边在极限中给双积分，近对角处用 $K_s(d)\lesssim (d+1/s)^{-2\beta}$ 与 Lipschitz 差的平方，若跨越跳点则用给定间隔时起点集长度 $O(d+1/s)$。$d=0$ 的格点项恰为零。尾部用 $d^{-2\alpha}$，因此近远两端均可统一截断。中间用分离点核传递。余下按[整函数 (1)](entire.md)处理，采样方式对应原子质量 $h(j/s)/s$，在半径至少 $1/s$ 上满足一维上盖。

为说明实轴不出现新的零，取有限原格上的任意实权 $b$，对
$$
           W_s(b)=\tfrac12\sum G_{j-k}b_j b_k
                          -\log E e^{\sum b_j\sigma_j}
$$
有
$$
                |W_s(b)|\le W_s(|b|)
                      \le -\kappa_4(\sigma(|b|))/24.                 \tag{2}
$$
## 有号源的直接控制

记 $a=s'b$，$0\le s'\le1$，$\Gamma_a$ 为截断二点。已知 $G-\Gamma_a$ 逐项非负，故
$$
       |b^T(G-\Gamma_a)b|\le |b|^T(G-\Gamma_a)|b|
                           \le |b|^T(G-\Gamma_{|a|})|b| .
$$
第一步由 DSS，第二步**只用**[实场比较 (2)][real]的矩阵序。乘 $1-s'$ 对 $s'$ 积分得 (2) 第一项。正窗的第二项由零点乘积和 $0\le x-\log(1+x)\le x^2/2$。按[树界 (3)](matching.md)四阶上盖一致有限，故 $\widehat Z_X$ 的实值在实紧集有严格正下盖。对数局部解析与导数收敛由复紧集收敛及局部非消失性得到。

## Hessian 为带非负杀死项的跳跃型

对实窗 $h$，原格 Hessian 在增量 $w_j=(u_s/s)f(j/s)$ 上为
$$
    \tfrac12\sum_{j,k}\Gamma_b(j,k)(w_j-w_k)^2
             +\sum_j\left(\chi_{\rm ax}-\sum_k\Gamma_b(j,k)\right)w_j^2 .
                                                                    \tag{3}
$$
所有系数非负，由 FKG、DSS 和磁化率有限。对任意 $1$-Lipschitz 实函数 $\Psi$ 满足 $\Psi(0)=0$，有
$$
         0\le D^2 I_X(h)[\Psi\circ f,\Psi\circ f]
                         \le D^2 I_X(h)[f,f].                       \tag{4}
$$
这里 $\Psi$ 作用在增量的窗值上，再乘同一单位 $u_s/s$。沿实线窗传递即可。尤其 $I_X$ 为偶凸泛函且 $I_X(0)=0$。在两枚非负、不交支撑的方向上混合二阶导数非正。对非负 $h$，还可用[实场比较 (2)][real]的 $G-\Gamma_b\succeq0$ 得 $D^2 I_X(h)\succeq D^2 I_X(0)$。这最后一条没有延到任意有号场。

若 $f$ 本身非负，则 $W_X(f)=-\log\widehat Z_X(1;f\,dt)$ 非负，且对非负增量超可加，因为 $D^2 W_s=G-\Gamma$ 逐项非负。零源二次型的非对角核恰为 $-K_X(|t-r|)$。因此即使被扣去的磁化率是全体切线共同的原格常数，余下的 Hessian 仍然含有待选择的整张径向二点核。

[real]: ../../20261211-tangent-uniqueness/rigidity/conjugate.md

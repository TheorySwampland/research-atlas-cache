# 根速度投影的显式核与任意阶余项

Lacia，`ising-c4-01`。沿用[单窗收缩](contraction.md)的记号及候选输入，特别是正负实根单纯性和 [t13s 密度 (1)](../../20261211-tangent-uniqueness/field/density.md)。仍取 $U=X(p)$ 方差一、密度 $f$，$r(s)=\int_s^\infty u f(u)\,du$，$\rho(ds)=r(s)ds$。对根 $t_n$，写 $\lambda_n=1/t_n$，$H_n=-M'(t_n)$，$M(t)=E e^{itU}$。写 $b_n=d_n(g)-c\lambda_n$，$c=G(p,g)$，每对正负根的 $b_n$ 互为相反数。

## 单边积分

对 $t_n>0$ 定义偶函数
$$
             F_n(s)=\int_s^\infty \sin(t_n(u-s))f(u)\,du .
$$
其偶性由 $f$ 偶和 $M(t_n)=0$ 得出。则
$$
       \boxed{\quad
           \frac{d\nu_g}{d\rho}(s)-c
             =2\sum_{t_n>0} b_n\frac{F_n(s)}{r(s)}
                      \quad\text{在 } L^2(\rho).
           \quad}                                                  \tag{1}
$$
证明用[单窗收缩 (5)](contraction.md)。对 $v_n=B u_n$ 乘 $\rho$ 后的 Fourier 变换，约定振荡因子为 $e^{it s}$，由[谱稿 (1)](../walk/ray.md) 得
$$
          \int e^{it s} v_n(s)r(s)\,ds=\frac{M(t)}{t+t_n}.
$$
这里 $u_n$ 取正指数。直接积分或微分可验
$$
           v_n(s)r(s)=i\int_s^\infty e^{-it_n(u-s)}f(u)\,du .
$$
事实上记右端为 $W$，则 $W'=-if+i t_n W$。两端尾界可用 $M(t_n)=0$。实部即 $F_n$，负根的 $v$ 是其正根的负共轭。合并正负项即证 (1)。这里暂不主张 $F_n$ 全部非负。

## 任意阶尾

设
$$
       V_{n,m}(s)=F_n(s)-
              \sum_{j=0}^{m-1} (-1)^j\lambda_n^{2j+1} f^{(2j)}(s),
                        \qquad m=0,1,2,\ldots .
$$
则有只依赖固定窗和 $m$ 的有限常数 $C_m$ 使
$$
              \|V_{n,m}/r\|_{L^2(\rho)}
                              \le C_m\lambda_n^{2m+1}.             \tag{2}
$$
证明先在 $s\ge0$ 连续分部积分 $2m$ 次，再作一次分部积分，用尾界消去无穷端点，得到
$$
       |V_{n,m}(s)|
            \le \lambda_n^{2m+1}
              \left[ |f^{(2m)}(s)|+\int_s^\infty |f^{(2m+1)}(u)|du\right].
$$
由偶性只需证明方括号在 $L^2(ds/r(s))$ 一致有界。

细节如下。由统一 Fourier 上盖每个固定高阶导数都有一致上盖。记 $P(s)=\int_s^\infty f(u)\,du$。固定 $k$，选 $l>k$ 足够大，取 $[0,1]$ 上多项式 $q$ 满足 $\int_0^1 q(t)t^j/j!\,dt=\mathbf1_{j=k}$ 对 $0\le j<l$，由有限维 Gram 矩阵可逆。对 $f(s+dt)$ 用 Taylor 式后乘 $q$ 积分，给
$$
       |f^{(k)}(s)|\le C_{k,l}(d^{-k-1}P(s)+d^{l-k}) .
$$
取 $d=P(s)^{1/(l+1)}$，再取 $l$ 足够大使 $(l-k)/(l+1)\ge7/8$，得到 $|f^{(k)}(s)|\le C_k P(s)^{7/8}$。因此方括号由 $C_m P(s)^{3/4}$ 上盖，用 $\int_0^\infty P(u)^{1/8}du<\infty$ 的一致性。$s\ge1$ 时 $r(s)\ge s P(s)$，而 $0\le s\le1$ 时 $r$ 有统一正下界。故所需积分一致有界，(2) 成立。

## 低阶信息与有限排名

定义
$$
      a_j=\sum_{\text{全部根 }n} b_n\lambda_n^{2j+1}.
$$
因为 $\sum\lambda_n^2=1$ 且 $\sum |b_n|^2<\infty$，各和绝对收敛。$a_0=0$，对 $j\ge1$ 有
$$
       a_j=\frac{(-1)^j}{(2j+2)!}
           \left.\frac d{dt}\right|_{t=0}
              \kappa_{2j+2}\big(X(p+t(g-cp))\big) .                \tag{3}
$$
单变量符号约定 $\kappa_k(Y)$ 为同一 $Y$ 重复 $k$ 次。证明可在 (1) 乘 $e^{it s}\rho(ds)$，用 $\widehat F_n(t)=t_n M(t)/(t_n^2-t^2)$。所得和除 $M(t)$ 后的 $t^{2j}$ 系数正是 $a_j$。另一方面，[投影稿](score.md)的一次分部积分给该商为
$$
   \frac{E[X(g-cp)e^{itU}]}{it M(t)} .
$$
其 $t^{2j}$ 系数给 (3)。这不要求对无限根表逐项微分。

以 $n=1,2,\ldots$ 依次枚举正根。合并 (1)–(3) 得
$$
 \left\|\frac{d\nu_g}{d\rho}-c-
     \sum_{j=1}^{m-1}(-1)^j a_j\frac{f^{(2j)}}r-
             2\sum_{n=1}^N b_n\frac{V_{n,m}}r\right\|_{L^2(\rho)}
      \le C'_m (N+1)^{-m}
                    \left(\sum_{n>N}|b_n|^2\right)^{1/2}.           \tag{4}
$$
确实 $\lambda_{N+1}^2\le1/(2N+2)$，故 $\sum_{n>N}\lambda_n^{4m+2}\le(2N+2)^{-2m}/2$，再用 Cauchy–Schwarz。$m=1$ 已可在不加低阶磁矩的情况下得 $O((N+1)^{-1})$。若使用有限个低阶累积量速度，则可取得任意预定的负幂。这里常数随阶数变动，不能据此让 $m$ 在固定 $N$ 下趋无穷。全格宽速度的可积性尚缺。

## 去掉一对高排名实根

再用 t13s [鞍点稿 (1)](../../20261211-tangent-uniqueness/field/saddle.md)。存在固定窗的统一排名 $N_0$，使所有 $n\ge N_0$ 的正根都满足
$$
               F_n(s)>0\quad(s\in\mathbb R),\qquad
      \frac{M(t)}{1-t^2/t_n^2}
                =\int e^{it s}\,t_n F_n(s)\,ds .                  \tag{5}
$$
因此分母消根后的整函数仍为概率特征函数。这里每次只消一对。

证明只需考察 $s\ge0$。由鞍点稿，存在一致的 $L$ 使每个 $f$ 在 $[L,\infty)$ 严格下降。在该区间内按正弦的连续半周期交错积分，首个正半周期严格超过后一个负半周期的模，其余依次相配，得到 $F_n(s)>0$。在 $[0,L]$ 上，由 (2) 证明中的点态上盖，$F_n(s)=\lambda_n f(s)+O(\lambda_n^3)$ 一致。固定紧集上 $f$ 有一致正下界，且 $\lambda_n\le 1/\sqrt{2n}$。故所有充分高的排名在紧集也严格正。最后一个等式用 (3) 证明中的 Fourier 变换在可去点连续延拓，取 $t=0$ 得总质量一。没有证明任意低排名也成立。

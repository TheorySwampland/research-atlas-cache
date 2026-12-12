# 磁投影的位置密度在原点外光滑

固定一枚实际切线 $X$，沿用[强收敛 (1)–(6)](strong.md)中的 $A_q,\beta,N$ 及同题候选输入。此页不需零长度排除。测试族 $\mathcal T$ 为该稿 (2) 的有限线性组合。记磁 Hilbert 空间 $\mathcal V=L^2(\rho_X)$，$\Delta_t u(q)=u(q+t)-u(q)$。

## 结论

对每个 $f\in\mathcal T$、$\varphi\in C_c^\infty(\mathbb R\setminus\{0\})$，有
$$
       \boxed{\qquad
          \|J^*\mu(\varphi(y)e^{iqy})J f\|_{\mathcal V}
                   \le C_{\varphi,f,n}(1+|q|)^{-n}
                  \quad(n=0,1,\ldots).
            \qquad}                                                 \tag{1}
$$
换言之，$\varphi(y)J^*\mu(dy)J f$ 有光滑紧支的 $\mathcal V$ 值密度。其每个固定阶导数的范数上盖对 $X$ 一致。这一结论在整条磁质量轴取二次范数。另见[零转移截面 (1)–(2)](../midpoint/endpoint.md)，其 Stieltjes 公式在两个正质量参数的分布测试上还给出了正负两半平面的全纯延拓。

## 任意阶误差

记 $R,Q,P_R,w,\tau,v$ 如强收敛稿。令 $B_{R,f}(q)$ 为该稿 (5) 中从 $\mathcal F_q$ 构造的波，每份 $f$ 用同一份输入的具体测试表示。对任意 $m\ge1$，有展开
$$
    B_{R,f}(q)=P_R A_q f+
        \sum_{j=1}^{m-1}R^{-j}
           \sum_i c_{ji}(N/R,q/R)\,P_R A_q f_{ji}
                       + O_{\mathcal V}(R^{-m}),\quad f_{ji}\in\mathcal T .
                                                                    \tag{2}
$$
每层只需有限和，$c_{ji}$ 为在所用紧片各阶有界的光滑函数。其定义不需在 $v=0$ 有界。

具体在[强收敛稿 (4)](strong.md#缩窄纵向转移)的积分里视 $q/R,\ N/R$ 固定，把 $R^{-1}$ 换为小参数 $h$。则 $w=1-h^2\tau$，$qx/R^2=h(q/R)x$。**不展开** $A_q f_a$。其余因子 Taylor 展开时，每个固定阶系数都是有限个下列形式的和，
$$
       a^{-1/2} e^{-x^2/(4a)-\tau a v}
                      a^p\, x^i \tau^j\, b_{pij}(N/R,q/R)
                                      \qquad(p\in\mathbb Z).
$$
积分余项受 $C_m h^m$ 乘 $a+a^{-1}$ 的固定多项式及 $e^{-c(a+1/a)}$ 支配，故可用 $\|A_q\|\le1$ 取磁质量范数。将 $\tau v$ 换成 $u$，$x^i,u^j$ 可乘进原来的两个正紧窗。$a^p$ 在 $p\ge0$ 时用 $(-\partial_u)^p$ 产生，在 $p<0$ 时由 $-2x^{-1}\partial_x$ 的 $-p$ 次幂产生。逐次分部仍只改变两枚紧窗，系数中 $v$ 的负幂在此有界。这证 (2)。

对 (2) 右边每个 $P_R A_q f_{ji}$ 用相同的式子反解，至总次数 $m-1$ 为止。所有系数都在输出质量槽相乘。由[强收敛稿 (6)](strong.md#对近似波求导)，得到
$$
          P_R A_q f=\widetilde B_{R,m}(q)+O_{\mathcal V}(R^{-m}),
        \qquad
          \|\partial_q^k\widetilde B_{R,m}(q)\|
                  \le C_{m,k} q^{2-k} R^{\beta-3/2}
                          \qquad (Q\le q\le2Q).
$$
这里 $R^{-1}\le2/q$ 可用于每个系数导数。按输出段相加，取 $m\ge k$ 并在固定步长 $t$ 上作 $k$ 阶差分，遂得
$$
       \|\Delta_t^k(A_q f)\|
                       \le C_{t,k} q^{\beta+1/2-k}\qquad(q\ge2).
                                                                    \tag{3}
$$
任意固定步长下，大 $q$ 可以把全部有限个移点放在一段 $[Q,2Q]$ 中；余下有界区间用收缩性。负 $q$ 同理。

## 原点外

给定 $\varphi$ 和 $k$，选足够小的 $t>0$，使得 $e^{ity}-1$ 在 $\operatorname{supp}\varphi$ 上无零点。令 $\psi(y)=\varphi(y)/(e^{ity}-1)^k$，在其余零点附近补零。则
$$
      J^*\mu(\varphi(y)e^{iqy})J f
          =\int\widehat\psi(p)
                        \Delta_t^k(A_{q+p}f)\,\frac{dp}{2\pi}.
$$
$\widehat\psi$ 迅降，由 (3) 取任意大的 $k$ 即证 (1)。逆 Fourier 积分可逐次求导，得到所述向量值密度。这里不控制 $\varphi$ 的支撑接近原点时的统一导数，(1) 也不排除每一条件概率自身有原子。

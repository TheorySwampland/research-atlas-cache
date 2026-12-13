# 每个充分大的偶角动量都能产生四枚最低粒子

**条件证明候选。** 仍取[生产稿 (1)–(3)](production.md)的同一条实际欧氏不变临界磁切线、同列严格升温零场，以及[开段角曲线 (1)](production-curve.md)、[交叉正密度 (1)–(5)](cross-density.md)、[单角系数 (1)](cross-fourier.md)的所有前提。总能量参数为 $w=E_{\rm cm}^2/(4m^2)$。设
$$
          b(w)=\operatorname{arcosh}
                     \left(1+\frac{2w}{(w-1)(w-4)}\right),\qquad
          C_4(w)=\frac{4\pi^2(w-4)^2}{w}.
$$
则在 $8$ 的一个开邻域 $J_0$，对**每个**充分大的正偶 $j$ 和**任意**区间 $V\subset J_0$，有
$$
     \boxed{\quad
        j^2\log^4 j\int_V e^{j b(w)} P_{4,j}(w)\,dw
              =\int_V C_4(w)\,dw+o(1)|V|+O(1/j).
                    \quad}
 \tag{1}
$$
两误差对 $V$ 一致。$P_{4,j}$ 是两枚最低粒子从第 $j$ 个角动量入射，出射为四枚质量 $m$ 粒子的总概率。任一固定形状容差 $\epsilon>0$，将概率限为[静心动量靠近两对 (1)](production-shape.md)的 $P_{\epsilon,j}$ 后，(1) 仍成立，允许相应缩小 $J_0$。证明未使用[共同窗的弱极限](production-window.md)作为输入。

特别对中心 $w_j\to8$ 的任意区间 $V_j\subset J_0$，若 $|V_j|\to0,\ j|V_j|\to\infty$，则 (1) 左侧除以 $|V_j|$ 趋于 $8\pi^2$。还有固定的 $K,c,C>0$，使当 $[w_c-K/j,w_c+K/j]\subset J_0$ 时，
$$
       \boxed{\quad
          \frac c{j^3\log^4 j}
              \le e^{j b(w_c)}\int_{|w-w_c|\le K/j} P_{4,j}(w)\,dw
              \le \frac C{j^3\log^4 j}.
                    \quad}
 \tag{2}
$$
这里 $K$ 可取一个足够大的常数。由有限分割，每个这样的窗内或紧邻它都有一枚宽 $2/j$ 的窗达到同阶下盖，中心距原中心 $O(1/j)$。因此不需沿稀疏的角动量子列选中心。未在 (2) 中令 $K$ 任意小，也未从这些结论推出实能量逐点的等价式。

## 用正性取得每个小窗的一致上盖

在[单角估计 (1)](cross-fourier.md)的较大闭区间 $J$ 上记两份正测度
$$
           d\mu_j(w)=j^2\log^4 j\,e^{jb(w)}I_j(w)\,dw,\qquad
           d\nu_j(w)=j^2\log^4 j\,e^{jb(w)}I_j^0(w)\,dw .
$$
由[比较系数 (5)](cross-density.md)，$\nu_j$ 在八旁有一致有界的密度，且一致趋于 $8\pi^2(w-4)^2/(4\sqrt w)$。由[原系数的角指数 (1)](production-curve.md)，$\mu_j(J)+\nu_j(J)\le C_\delta e^{\delta j}$ 对每个 $\delta>0$ 成立，可缩 $J$ 或用[绝对和 (1)](cross-moment.md)。

取非负 Schwartz 函数 $k$，积分为一，在 $[-1,1]$ 有严格正下界，且 Fourier 变换支在 $[-\epsilon_0,\epsilon_0]$，$\epsilon_0$ 为[单角估计 (1)](cross-fourier.md)的频率比例。例如取原点旁很小的实偶光滑非负频率窗，反演后模方再规范化即可。以同稿的 $A$ 定义
$$
      k_j(x)=c_j\, j k(jx)e^{-A j x^2},\qquad
              c_j^{-1}=\int k(u)e^{-A u^2/j}\,du\to1 .
$$
对任一靠近八的中心 $a$，
$$
                  |(k_j*(\mu_j-\nu_j))(a)|
                              \le C e^{-c j}.
 \tag{3}
$$
因反演 $k(jx)$ 只取频率绝对值不超过 $\epsilon_0 j$，高斯保持原样，其余代价仅固定次幂。把中心 $a$ 取在比较系数一致有界段的紧内区 $J_1$，则 $k_j*\nu_j$ 在该处有共同上盖，外面有固定距离的部分用高斯及上述任意小指数即可。因此由 (3)、正性及 $k_j$ 的下界，
$$
                  \mu_j([a-1/j,a+1/j])
                       +\nu_j([a-1/j,a+1/j])\le C/j,
                              \qquad a\in J_1 .
 \tag{4}
$$

## 用总变差估计端点成本

把 $J_0$ 取在 $J_1$ 的紧内区并含八。在 (3) 对 $a\in V$ 积分。对 $\mu_j,\nu_j$ 各自，将卷积指标换为 $\mathbf1_V$ 只花 $O(1/j)$。确实对 $w\in J_1$，误差至多
$$
                         C_M(1+j\,\operatorname{dist}(w,\partial V))^{-M}
$$
对每个 $M$ 成立，由 $k$ 的尾给出。按距两个端点的 $1/j$ 条带，(4) 给出可求和上盖。$J_1$ 以外的输入有高斯的固定指数小量。因此
$$
              \left|\int_V(d\mu_j-d\nu_j)\right|\le C/j .
 \tag{5}
$$
同样可在内乘固定的光滑权 $2/\sqrt w$，用区间原函数的 (5) 及分部积分，权的总变差有统一上盖。于是再用比较系数的一致极限，$2 I_j/\sqrt w$ 代替 $P_{4,j}$ 时已有 (1)。由[非四体的严格余量 (1)](production.md)，缩小 $J_0$ 使 $b(w)$ 严格低于余项的指数率，即可换为所求概率。再用[动量集中 (1)](production-shape.md)亦可换为 $P_{\epsilon,j}$。

因 $C_4$ 在闭小段有严格正下界，取 $K$ 足够大，(1) 对长度 $2K/j$ 的窗给同阶双侧估计。$j(b(w)-b(w_c))$ 在该窗至多 $O(K)$，得 (2)。上式中主概率以外的全部入出差平方，在这样的窗上占比指数小。若中心趋向八，任何固定动量偏差的条件尾也有同样上盖，必要时增大所用 $j$ 的门槛。这里用的是整个窗内真实非负概率，未把复振幅在不同角动量之间相加后取模。

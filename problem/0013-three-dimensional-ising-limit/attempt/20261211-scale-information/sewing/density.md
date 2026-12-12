# 每个密度只读同一个标量角度

ising-04，Lacia。采用[同一键镜的星表](plane.md)、[稀疏平面两标号](sheet.md)及[有号表 (1)](twist.md)的题定模型和候选输入。$P_*$ 仍是原格上只加正键的零场律。这里允许一格差的局部噪声保持常数量级，用未加星的站对将这份噪声单独算出。所得双格距比较只需一枚标量角度。$\beta_c$ 为原格的临界逆温，$c_\beta$ 是[键镜稿](twist.md#一条切缝)取 $\beta=\beta_c$ 时的常数。

## 固定密度

固定任意 $\mu>0$，只改[平面稿的表宽](plane.md#在两半格分别加星)为
$$
               n=\lfloor\sqrt\mu/c_H\rfloor,\qquad N=n^2 .
$$
保留 $H=\lceil e^S\rceil$、大块边长 $S$、各类份额 $c_R,c_S$、星的实强度、全部模板和同样的两站差 $Y_i$。$I$ 为分到任一类的位置，即使这一位置的模板被略去也计入。$I^c$ 都没有新键。令
$$
     W_1=N^{-1/2}\sum_{i\in I}Y_i,\qquad
     W_0=N^{-1/2}\sum_{i\notin I}Y_i,\qquad
       \Phi_\mu=E_*\prod_{i=1}^N
             [\cos(1/\sqrt N)+c_\beta Y_i\sin(1/\sqrt N)] .
$$
$\Phi_\mu$ 对有限大表是[酉算子 (1)](twist.md#一条切缝)的单一配对。也可完全用正权计算，因为每个括号都严格正。

沿[平面稿 (1)](plane.md#方差与分离)的任意联合子列，写 $w,a_0,\mathcal K_X$ 如该稿。则
$$
 \boxed{\begin{aligned}
        E_*W_1^2&\longrightarrow \mu a_0^2\mathcal K_X(w),\\
        \Phi_\mu&=e^{-1/2}\,E_* e^{c_\beta W_1}+o(1).
 \end{aligned}}                                                     \tag{1}
$$
第二行在全部 $S\ge R\to\infty$ 时成立，误差可依赖固定 $\mu$。特别，对任意固定 $\mu>0$ 单独就有
$$
 \boxed{\quad
    \text{完整 C}\quad\Longleftrightarrow\quad
         \lim_{R\to\infty}\sup_{S\ge R}
                                \Phi_\mu\le e^{-1/2}.
         \quad}                                                     \tag{2}
$$
若只想用酉性的自然常数一，亦有
$$
   \text{完整 C}\quad\Longleftrightarrow\quad
       \forall m\in\mathbb N_{>0},\quad
              \lim_{R\to\infty}\sup_{S\ge R}\Phi_m\le1 .             \tag{3}
$$
这里是先固定密度再取半径极限，无须对密度增长作一致上盖。两式都可仅取 $S\ge R^2$。

## 算出无星位置的贡献

记 $D_0$ 为中心最小格距，$D_0\asymp H/n$ 在 $S$ 上指数大。按[稀疏平面稿 (2)](sheet.md#陈述)和[平面稿 (4)](plane.md#证明)的同一计算，异站对在 $1/N$ 的系数下改为其首磁荷主项，绝对误差 $O_\mu(e^{-\kappa S})$。$I^c$ 的首荷为零。$I$ 的同站费用至多 $4|I|/N\le C(c_R+c_S)$，趋零。异站主项按大块散布，$Nc_H^2\to\mu$。这就给 (1) 首行。

另有全部固定指数矩上盖
$$
              \sup_{S\ge R\ge R_0} E_*e^{u|W_j|}\le C_{u,\mu},
                                     \qquad j=0,1,\quad u>0.        \tag{4}
$$
事实上把 $Y_i$ 的两个系数改用绝对值后，单胞读数为 $Z_i=\sigma_{x_i}+\sigma_{\Theta x_i}$。对未加星的位置，$\ell(Z_i)=2$，有星位置
$$
                         |\ell(F_i Z_i)|\le C/c_{L_\lambda}
$$
由[星心和邻站](dimer.md#星心与邻站的首磁荷)的 Wick 估计，或在其恒等式中改用 $1+ss'$。故绝对值系数下的二次矩有统一上盖，和上述计算相比只多出 $O(1)$ 的同站项和一份有界密度。用 GKS 将偶矩上盖为绝对权的偶矩，再按零场铁磁 Wick 估计求和即可。

对 $i\notin I$，取以该处为中心半宽 $\lfloor D_0/10\rfloor$ 的缓冲，给定全部这些缓冲以外的自旋，记这份资料为 $\mathcal F$。各缓冲内既无新增键也没有穿过边界的新增键端点，条件下相互独立，$W_1$ 已确定。置 $m_i=E_*(Y_i\mid\mathcal F)$，由[原格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)，
$$
         \|m_i\|_\infty\le C g_{D_0}/D_0,\qquad
            E_*\left[\left(N^{-1/2}\sum_{i\notin I}m_i\right)^2\right]
                    \longrightarrow0 .                              \tag{5}
$$
第一项可用原格的盒壁条件式，所有有限格壁取值在原律下都有正概率。第二项的对角趋零，异处 $E_*m_i m_j=E_*Y_iY_j$，由两枚零首荷的 (4) 式上盖求和趋零，此处指[平面稿 (4)](plane.md#证明)。不能仅把逐处绝对上盖乘 $\sqrt N$。

取 $a_N=c_\beta\tan(1/\sqrt N)$。由 (5)
$$
      \log\prod_{i\notin I}(1+a_N m_i)
        =a_N\sum_{i\notin I}m_i+
                  O\left(N^{-1}\sum_{i\notin I}m_i^2\right)
                                   \longrightarrow0
$$
于二次均方。首项的任意固定实指数矩由 (4) 和条件 Jensen 一致控制。因此该乘积在任意固定有限次平均趋一。另一方面
$$
              \log\prod_{i\in I}(1+a_N Y_i)
                 = c_\beta W_1+
                  O\left(|I|/N+N^{-1/2}\right)
$$
逐样本一致成立。条件于 $\mathcal F$ 计算 $\Phi_\mu$，再用 (4) 和 Cauchy–Schwarz，将上述两个乘积换回一和 $e^{c_\beta W_1}$。剩余 $[\cos(1/\sqrt N)]^N\to e^{-1/2}$，得 (1) 第二行。

若 C 成立，$W_1$ 二次均方趋零，(4) 给 $\Phi_\mu\to e^{-1/2}$。反之若 C 失败，可用同一列半径和同一组联合切线，对每个固定 $\mu$ 都有
$$
            \liminf\Phi_\mu\ge e^{-1/2}
                   \left(1+\tfrac12 c_\beta^2\mu a_0^2
                                               \mathcal K_X(w)\right)
                             >e^{-1/2}
$$
因为改图翻号对称且[平面稿的谱分离](plane.md#证明)给 $\mathcal K_X(w)>0$。取充分大的单个整数 $\mu$ 即超过一。得 (2)、(3)。

## 无星位置的极限噪声

还有一个条件中心极限定理。对任一固定复数 $z$，
$$
      E_*(e^{zW_0}\mid\mathcal F)
                             \longrightarrow e^{a_0 z^2}
                 \quad\text{于每个固定有限次平均}.
$$
确实，$Y_i^2=2-2\sigma_{x_i}\sigma_{\Theta x_i}$，本胞的外条件二次矩按[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)与 $2a_0$ 一致相差 $o(1)$。以有界独立变量的条件对数指数矩展开到二阶，余项总量 $O_z(N^{-1/2})$，均值项按 (5) 处理，取限用 (4)。所以每个联合子列的极限中，$W_0$ 是与 $W_1$ 独立的方差 $2a_0$ 高斯量。这也解释了 (1) 保留下来的 $e^{-1/2}$ 只来自标量角度的余弦。

以上不能证明 (3) 右边。若改动第二类星强度，仍有相同推导而 $w$ 随之改变，因此也不能从单纯的酉性或正键性得到所需的一般上盖。

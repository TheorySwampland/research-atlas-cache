# 无穷测度下真迹角边缘的 $7/3$ 阶尾

Lacia，ising-02。取[混合界 (1)–(5)](../balance/mixed.md)的实际磁切线模型及伸缩不变正 Radon 测度 $m$，$0<\int\sqrt b\,dm<\infty$，允许 $m(S)=\infty$。采用 08 [标量右逆 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)、06 [单纤维远位置 (2)](../../20261211-c4-06-exterior-response/limit/rate.md)、[无穷测度径向分解](../../20261211-c4-06-exterior-response/invariant/ratio.md#径向分解)及其上游的候选结论。08 [狭缝稿](../../20261211-ising-c4-08-even-spectrum/helicity/slit.md)在一般联络的有限剪切情形已得 $7/3$ 以下的角矩。这里用两枚输入的消去和中心分层，得到无穷测度版本及端点尾的改进。不假设 $Cv_1$ 或 $Cd$ 有普通向量代表。

## 结论

在 $Z$ 平方加权的正长度交换表示中，记 $\lambda=\Lambda$，$x$ 为实际位置，$y=x/\lambda$ 的边缘为有限测度 $\rho$，径向规约为 $\lambda^{-2}d\lambda\,d\rho(y)$。也可将 $\rho$ 除以其总量得到[角密度稿](../pencil/density.md)的概率约定。对 $R\ge1$，令
$$
   I=[1,2),\qquad
   B_R=\mathbf1_I(\Lambda)\mu(x^2\mathbf1_{|x|>R})^{1/2},\qquad
   t_R(X)=\|B_R Z\|_X .
$$
这里 $B_R$ 只在本页表示该正乘子，$\|B_R\|\le2$。则有
$$
   \boxed{\qquad
      \big(2^n\int t_{2^{3n}}^2 dm\big)_{n\ge0}\in\ell^{3/2},\qquad
      \big(2^{7n}\rho(|y|>2^{3n})\big)_{n\ge0}\in\ell^{3/2}.
   \qquad}                                                         \tag{1}
$$
特别 $\rho(|y|>R)=o(R^{-7/3})$，且
$$
       \int\frac{|y|^{7/3}}{(1+\log_+|y|)^\gamma}\,d\rho(y)<\infty
                                 \qquad(\gamma>1/3).
                                                                    \tag{2}
$$
这里未给出无对数的 $7/3$ 阶矩。另外 $\|t_R\|_{L^s(m)}\le C_s R^{-1/6}$ 对所有 $3/2<s\le\infty$ 成立。

## 两动量消去

由 06 远位置 (2)，取固定正窗覆盖 $1\le |x|\le2$，逐个二幂环求和得
$$
                \|B_R Z_p\|_X\le C p^{-1}R^{-1/2}
                  \qquad(p>0,\ pR\ge2).                           \tag{3}
$$
确实 $D_X([0,L])\le C L$ 给 $\tau_X(x)\le C |x|^{-4}$，故 $|x|\asymp L$ 段的普通位置质量至多 $C p^{-2}L^{-3}$，乘 $x^2$ 再求和即可。这个上盖关于所有切线一致，不在 $m$ 上直接积分。

按[三动量分解 (4)](triple.md#固定两个绝对值之和)写 $Z_p$，取 $p>0$。因 $b_p=e^{-p\Lambda}b^{\rm ang}_+$，有
$$
          2e^{-p\Lambda}Z_p-Z_{2p}
              =e^{-2p\Lambda}Z
                          -2p e^{-p\Lambda}l_p+2p l_{2p}.
                                                                    \tag{4}
$$
两枚不可全轨道平方积分的指数波逐条消去。$l_p=p^{-1/2}\mathcal U_{1/p}l_+$，$l_+\in\mathscr X_1\cap\mathscr X_2\cap\mathscr X_\infty$，$\mathscr X_j$ 为物理中心 $j$ 次范数。由 $\|B_R\|\le2$ 以及 $\Lambda\in I$，(3)–(4) 给
$$
      t_R(X)\le C_0 p^{-1}R^{-1/2}
           +C_0\sqrt p\,e_p(X),\qquad
        e_p(X)=\sqrt p\big(\|\mathbf1_I l_p\|_X
                                      +\|\mathbf1_I l_{2p}\|_X\big)
                     \qquad(0<p\le1,\ pR\ge2).
                                                                    \tag{5}
$$
这里将 $e^{2p\Lambda}$ 乘回只花常数。对 $p=2^{-j}$，$j\ge0$，记
$$
       a_j=\|e_p\|_{L^1(m)},\qquad c_j=\|e_p\|_{L^2(m)} .
$$
则
$$
          \sup_{0<p\le1}\|e_p\|_\infty<\infty,\qquad
                              (a_j),(c_j)\in\ell^2 .                \tag{6}
$$
确实 $p^{1/2}\mathbf1_I l_p=\mathcal U_{1/p}\mathbf1_{pI}l_+$，伸缩对两种中心范数均为等距。$pI$ 彼此不交。对二次范数直接求和，对一次范数先退去伸缩再用
$$
      \left(\sum_j\left(\int\|\mathbf1_{2^{-j}I}l_+\|_X dm\right)^2\right)^{1/2}
                        \le\int\|l_+\|_X dm .
$$
第二枚余波只改一个指标及固定比例。这里未把中心和长度当成独立坐标。

## 按单条读数分层

取 $R=2^{3n}$，$n\ge1$，$z=2^{-n/2}$。在 (5) 分别取 $p=2^{k-n}$，$0\le k\le n$，则
$$
               t_R\le C_0 z(2^{-k}+2^{k/2} e_{2^{k-n}}).
                                                                    \tag{7}
$$
特别由 $k=0$ 得 $t_R\le C z$。在 $t_R>2 C_0 z$ 上仍取 $k=0$，得 $\int t_R^2dm\le C z^2 c_n^2$，此处积分只限该层。

对 $1\le k\le n$，在 $2 C_0 z2^{-k}<t_R\le4 C_0 z2^{-k}$ 上应用 (7) 的第 $k$ 个式子，第一项不超过 $t_R/2$。故在此层
$$
        \int t_R^2 dm
            \le C z2^{-k}\int t_Rdm
            \le C z^2 2^{-k/2}a_{n-k}.
$$
末层 $t_R\le2 C_0 z2^{-n}$ 时直接用 $\|t_R\|_1\le C$，因为 $\mathbf1_I Z\in\mathscr X_1$。所以
$$
         2^n\int t_R^2dm
            \le C\left(c_n^2+\sum_{k=1}^n2^{-k/2}a_{n-k}+2^{-n/2}\right).
                                                                    \tag{8}
$$
由 (6) 右侧关于 $n$ 平方可和。下面先提升到 $3/2$ 次可和。第 $k$ 个中间层还可以直接平方 (7) 中的第二项，故 (8) 的中间和可替换为
$$
       \sum_{k=1}^n \min\big(2^{-k/2}a_{n-k},\,2^k c_{n-k}^2\big).
                                                                    \tag{9}
$$
置 $A_j=a_j^2+c_j^2$，则 $\sum_j A_j<\infty$。略去零项。令
$$
           r_j=-\tfrac13\log_2 A_j,\qquad m_j=j+\lfloor r_j\rfloor .
$$
对 $j=n-k$，(9) 每一项至多
$$
   \min(2^{-k/2}\sqrt{A_j},\,2^k A_j)
             \le C A_j^{2/3}2^{-|n-m_j|/2}.
$$
按整数 $m$ 归并 $b_m=\sum_{j:m_j=m} A_j^{2/3}$。固定 $m$ 时，和中各项分别在 $[2^{-2(m-j+1)},2^{-2(m-j)}]$，故整和受最大指标那一项的常数倍控制。最大指标存在，因为 $A_j$ 有界。于是
$$
             \sum_m b_m^{3/2}\le C\sum_j A_j<\infty .
$$
(9) 由 $b_m$ 和可和的指数核卷积上盖，故关于 $n$ 在 $\ell^{3/2}$ 中。由 $I=[1,2)$，
$$
       R^2\rho(|y|>R)
          \le\int_1^2\int_{|\lambda y|>R} y^2\,d\rho(y)d\lambda
                            =\int t_R^2dm .
$$
证明 (1)。按相邻倍率八的段估计任意 $R$ 即可得所述小量，在同一几何序列用 $3/2,3$ 的 Hölder 不等式即得 (2)。

对 $s>3/2$，中间第 $k$ 层改用 $t_R^s\le C_s(z2^{-k})^{s-1}t_R$，得到上盖 $C_s z^s2^{-(s-3/2)k}a_{n-k}$。首层用 $t_R\le Cz$ 及一次范数的 (7)，末层用 $\|t_R\|_1\le C$。这给 $L^s$ 的结论。总质量有限时可以省去分层即得弱 $7/3$ 尾，(9) 还记录了端点的更强求和性。

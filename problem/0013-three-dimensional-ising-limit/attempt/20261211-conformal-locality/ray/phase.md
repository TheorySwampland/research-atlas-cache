# 任意双迹表下的薄面相位余项

Lacia。延伸 02 [薄面相位 (1)–(3)][null]，采用其[全偶首项][rank]和本端[对偶代表的单次取样矩 (2)](ratio.md)的候选前提。在一条实际切线上，不要求 $G_X=0$。记 $D=(1+M^2)^{1/2}$，$Q=\Lambda^2$，$U=(J_t+J_\ell/2)1$，$c(v)=\langle\zeta,v\rangle$ 为全偶首项。取偶 Schwartz 窗 $\chi$，
$$
           W_l=J_\ell[M^2\chi(lM)],\qquad
           A_l=c(Q W_l),\qquad 0<l\le1 .
$$
这里 $A_l$ 只是标量。$H_f=b\mu(f(Y+\cdot))$ 中 $b$ 为正光动量，$Y$ 为横质心。

对 $r>1/2$ 有共同 $\gamma>0$，对每个实 $C^3$ 函数且二、三阶导数有界，有
$$
 \boxed{\begin{aligned}
   &|A_l|\le C_\chi,\\
   &\left\|D^{-r}
      \left((e^{iH_f}-e^{ibf(Y)})W_l
          -\frac{ib}2 e^{ibf(Y)}f''(Y)A_l U\right)\right\|\\
   &\hspace{16mm}\le C_{\chi,r}\left[
       b(\|f''\|_\infty+\|f'''\|_\infty)l^\gamma
            +b^2\|f''\|_\infty^2 l^{3/2}\right].
 \end{aligned}}                                                      \tag{1}
$$
$D^{-r}U$ 为普通向量。相位共同因子提到括号外，不让 $D^{-r}$ 穿过位置乘子。此处未断言 $A_l$ 在单纤维趋于某一常数。

取 $g(x)=f(Y+x)-f(Y)-x f'(Y)$，只须处理 $\mu(g)W_l$，相位二阶余项按 02 薄面稿原证。将 $\chi$ 在余弦时间分成单位宽的偶片。相应波 $v_k$ 支在 $\Lambda\le h=l(k+2)$，且 $\|v_k\|\le C_N l^{-5/2}(1+k)^{-N}$。对任一支在该带的 $w$，
$$
       \|D^{-r}(w-c(w)U)\|\le C h^{1/2+\eta}\|w\|,
       \qquad 0<\eta<\min(r-1/2,\eta_{\rm even}).
$$
在 $M\le1/h$ 用首项余幂，其上直接用两项各自的范数和 $\|\mathbf1_{M\le R}U\|\le C\sqrt R$。$h>1$ 时用 $|c(w)|\le C\sqrt h\|w\|$。代入 $w=\mu(g)v_k$，其范数至多 $\|f''\|_\infty h^2\|v_k\|/2$，求和给 $O(l^\eta)$，也给 $A_l$ 上盖。

若 $0<\epsilon<1$ 取到对偶代表取样矩的范围，则
$$
  |g(x)-f''(Y)x^2/2|\le C(\|f''\|_\infty+\|f'''\|_\infty)|x|^{2+\epsilon}.
$$
用概率 Cauchy 将 $|x|$ 留给 $v_k$、$|x|^{1+\epsilon}$ 留给 $\mathbf1_{\Lambda\le h}\zeta$，两侧代价为 $h\|v_k\|$ 和 $C h^{3/2+\epsilon}$。故 $c(\mu(g)W_l)$ 的二次近似误差为 $O(l^\epsilon)$ 乘上述导数和。取 $\gamma=\min(\eta,\epsilon)$ 即得 (1)。

02 薄面稿的零表情形 $A_l=0$。对一般 [03 混合质量稿][mass] 的回归测度与有号测度 $\Phi$，其末节直接给
$$
                     \int A_l\,dm=2\chi(0)\int u^2\,d\Phi(u).
$$
只是标量平均，未对不同切线的 $U$ 求和。由 (1) 对非仿射剖面，真空腿上的二阶偏离由这一标量列给完，任意两槽的传递仍未解决。

[null]: ../../20261211-ising-c4-02-entropy/beam/null.md
[rank]: ../../20261211-ising-c4-02-entropy/tile/even.md
[mass]: ../../20261211-ising-c4-03-even-channel/ray/mass.md

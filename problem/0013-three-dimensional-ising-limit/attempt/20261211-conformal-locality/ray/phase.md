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

## 固定点附近没有振幅一次项

再用 [03 固定点抛物线荷的群识别][fixed]、[03 共同带的强演算][strong]、[02 应力射线 (1)][quotient]及[记录稿 (3)–(5)](record.md)的候选前提。对任意偶 Schwartz 窗 $\chi$ 有
$$
        c_X\!\left(Q J_\ell[M^2\chi(M)]\right)=o(W(X))
                      \qquad(W(X)\to0),                            \tag{2}
$$
这里 $W(X)$ 是记录稿的小尺度包络。换单位可用于 $A_l$，即从 $X$ 换到 $\sigma_{\log l} X$，不另加倍率。确实 $M^2 J_\ell$ 在旧单位带 $l^{-5/2}$，$Q$ 带 $l^2$，首项系数换单位再带 $l^{1/2}$。

取 $X_i\to X$ 且 $0<W(X_i)\to0$。先令 $\chi$ 的余弦时间支在 $[0,R]$。记录稿与[导数稿 (2)](slope.md)使 $J_{\ell,i}[M_i^2\chi]/W(X_i)$ 在真长度 $\le R$ 内强趋一枚波 $v$，由固定点上的初级标量生成，允许为零。乘 $Q_i$ 仍强收敛，因在该段上可换成有界连续演算。

固定点上，所有上述初级标量的单点态张成的闭子空间与张量 $T$ 的单点态正交，因共形二点将两点送到零及无穷后没有标量至无迹二阶的旋转交织。两组空间均约化共形群。具体可先取正热时一点波，在 03 固定点稿的同一复配置管内用与磁点态的配对。插入的初级换元由[固定点稿](near.md)给出，正热时给配置的全纯邻域。故小群元搬动一枚这样的点波仍在同族闭张成内，复参数的向量值由实开片延拓，取一固定小盒的点已张成同一空间。再沿群相乘即可。因此两组空间都约化真实 $b(Y^2+Q)$。同时约化外变量的 Weyl 酉，故在内部各自约化 $Q$，由固定外波张量或将 $b(Y^2+Q)$ 除 $b$ 后减 $Y^2$ 得到。于是 $Qv$ 与所有质量紧窗下的 $U_X$ 正交。

最后取固定非负连续平台 $\psi(M/u)$，在 $[0,u]$ 为一，支在 $[0,2u]$。用 $\psi U_i/\langle U_i,\psi U_i\rangle$ 配归一后的输入 $Q_i v_i$，与首项系数相差至多 $C_R u^\eta$，由全偶余幂。固定 $u$ 时分母有下盖，分子按应力射线稿传至 $U_X$ 的一份倍数，故配对趋零。再送 $u$ 至零。一般 $\chi$ 在余弦时间分片，记录稿 (3) 的质量增长界按 $W$ 归一后仍一致，每片的 $c(Q\cdot)$ 至多花长度的 $5/2$ 次幂乘普通范数，故尾部可和，得 (2)。此处没有得到 $O(W^2)$。

[fixed]: ../../20261211-ising-c4-03-even-channel/ray/fixed.md
[strong]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[null]: ../../20261211-ising-c4-02-entropy/beam/null.md
[rank]: ../../20261211-ising-c4-02-entropy/tile/even.md
[mass]: ../../20261211-ising-c4-03-even-channel/ray/mass.md

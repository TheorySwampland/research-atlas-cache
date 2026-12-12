# 应力角波上的正弦变换

沿用[真长度截断 (1)–(11)](shift.md)的全部输入，特别是 $Cd=0$、位置三阶矩和 $e$ 的自旋半阶。内积右线性。这一推导在 $e\notin\operatorname{Dom} S$ 时也给出自旋截断后的弱极限。

## 结论

记 $\mathcal S$ 为归一正弦酉变换。在质量表示中先按重数向量逐点配对，再作正弦变换，得
$$
           (W_R^* v)(\lambda)
                    =\mathcal S[\langle S e_R,v(m)\rangle](\lambda).
$$
固定 $p>0$，写 $D_\lambda=\lambda\partial_\lambda$。取光滑函数 $h$ 在小正长度上为零、在大长度上为常数。则
$$
   \boxed{\qquad
   W_R^*\!\left[h(\lambda)Z_p\right]
          \longrightarrow 2ip\sigma\,h(\lambda)e^{-p\lambda}
                    \qquad \text{于 }\mathcal D'(0,\infty).
       \qquad}                                                       \tag{1}
$$
对 $p<0$ 将指数换为 $e^{-|p|\lambda}$。特别是极限在这一组测试上与径向乘子相容。若 $Cv_1\in L^2$，则对于 $h\in C_c^\infty(0,\infty)$，
$$
  \boxed{\qquad W_R^*\!\left[h(\lambda)Cv_p\right]\longrightarrow 0
              \qquad\text{于 }\mathcal D'(0,\infty).\qquad}           \tag{2}
$$
(2) 允许在真长度局部检验[带号消项 (2)](shift.md)的对应方向。未据此断言任意乘子的作用可以通过自旋截断，或 $C$ 与 $S$ 在整个空间对易。

## 第一步

先取 $p=1$，$h(\lambda)=H(\lambda^2)$，$H$ 如截断稿。对 $a\in C_c^\infty(0,\infty)$ 实，配截断稿 (4)，得到
$$
 \begin{split}
  \langle a d,J H(X_R)Z_1\rangle={}&
      2i\langle a d,(H(X_R)-X_R H'(X_R))Z_1\rangle\\
    &+\langle H'(X_R)a d,J X_R Z_1\rangle
          -\tfrac12\langle a d,H''(X_R)B_R Z_1\rangle .
 \end{split}
$$
由该稿 (6)，末项趋零，中项可把 $H'(X_R)$ 换为 $H'(\kappa)$，误差 $o(1)$。此处在 (6) 左边多乘 $a\lambda/\sigma$，这是固定光滑长度紧带乘子，在质量型域有界。末项的绝对值使用该稿 (6) 第二项的证明，多一份有界长度因子亦可。对中项使用该稿 (10)，并将 $H'(\lambda^2)=h'(\lambda)/(2\lambda)$ 代回，得到
$$
 \begin{aligned}
  \lim_{R\to\infty}\langle a d,J H(X_R)Z_1\rangle
   &= 2i\sigma\int_0^\infty a(\lambda)
        \big((1+\lambda^{-1})h(\lambda)-h'(\lambda)\big)
                                                    e^{-\lambda}d\lambda\\
   &=2i\sigma\int_0^\infty (a'+a/\lambda)h e^{-\lambda}d\lambda .
 \end{aligned}                                                       \tag{3}
$$

还需
$$
  \|J H(X_R)Z_1\|_{\mathcal V^*}\le C_H\sqrt R,\qquad
  \|(H(X_R)-H(\kappa))Z_1\|_{\mathcal V}\le C_H R^{-1/2}.             \tag{4}
$$
首式用截断稿 (4)。中项 $H'(X_R)$ 在 $\mathcal V$ 上一致有界，因为乘子和角速度平方 $|H''(X_R)|^2\operatorname{Var}_\omega(g_R')$ 都有一致上盖，后者用 $|g_R'|^2\le4g_R$。质量型域的乘子界由[07 链式稿 (5) 后的估计](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)给出。末项在底空间至多 $C_H(1+\sqrt R)$，因为 $H''(X_R)$ 的支撑上 $Q_R$ 有界且
$\|Q_R^{1/2}Z_1\|=O(R^{-1/2})$，再用 $\lvert G(g_R')\rvert\le2\sqrt{X_R}$，所有项在小长度上消失。

次式由[调和能量 (1)](../../20261211-ising-c4-02-entropy/harmonic.md)的乘子链式得出。确实 $Z_1$ 的质量图平方恰用 $\mathsf M^2+1$，对实乘子差应用该稿 (4) 的短源逼近，乘子在小正长度上一致为零，短源最终直接消失。相应方差为
$$
              \operatorname{Var}_\omega
                 (H'(X_R)g_R'(x)-2x H'(\lambda^2)).
$$
这与截断稿 (6) 第一项的论证相同，先对两份平台再去一份半径。在 $H'$ 所测固定长度带及稍大带上，该方差至多 $C_H\mathbb E_\omega[x^2\mathbf1_{|x|>R}]$，用截断稿在 (7) 后的 $\Delta$ 估计。更大长度上若有贡献，$X_R$ 在固定紧带内，故 $X_R\le\lambda^2/2$，方差至多 $C_H X_R\le C_H\Delta$。因此仍由同一右侧控制。对 $Z_1$ 积分用真实位置尾即得 (4)。

## 去掉正弦原函数的自由项

取任意实 $b\in C_c^\infty(0,\infty)$，令
$$
                     a(\lambda)=\lambda^{-1}\int_0^\lambda t b(t)dt .
$$
则 $a'+a/\lambda=b$，$a$ 在大端允许一项 $c/\lambda$。对于这样的 $a$，(3) 仍成立。事实上在 (3) 左端的测试中，可减去取值为 $c/\lambda$ 于 $\lambda\ge\delta/2$ 的函数，近零光滑切去。这里 $h$ 在 $[0,\delta]$ 上为零。所减的配对按[短长度测试](shift.md#短长度的测试)恰为零，因为在 $\lambda\ge\delta/2$ 上此测试乘 $d$ 等于 $c J_t H_0(\epsilon m)/\sigma$。在 (3) 最后一行也不改变积分。余下的测试光滑紧支，可用 (3)。

又 $a d\in\mathcal V$，由[三半阶约化](../ward/trace.md)及 $\int(|a'|^2+2|a|^2/\lambda^2)d\lambda<\infty$，且 $\mathcal S b=m\mathcal H a$。后一式先对紧带用三半阶核求导，再由双端截断在质量型图中恢复。按截断稿 (11)，(4) 使 (3) 左端可以换成
$$
            \langle e_R \mathcal H a,J h Z_1\rangle
                         =\langle b,W_R^*(h Z_1)\rangle.
$$
故得 (1) 在 $p=1$ 的版本。这里若只对 $a$ 光滑紧支使用 (3)，则 $b$ 被迫满足 $\int t b(t)dt=0$，将会留下正比于 $\lambda$ 的未定分布。短长度测试正好消去这一项。

$W_R^*$ 与伸缩交织，质量侧为 $f(m)\mapsto\sqrt p f(pm)$，长度侧为 $g(\lambda)\mapsto p^{-1/2}g(\lambda/p)$。由 $Z_p(\lambda)=p Z_1(p\lambda)$，在 (1) 同时缩放位置窗和测试即可恢复正参数。反射把 $S e_R$ 变成 $-S e_R$，故有负参数版。

## 第二步

取上述 $h$，令 $\tilde h(\lambda)=2h'(\lambda)/\lambda$。由[联络二阶域 (6)](../ward/trace.md#余向量的零端)及 $Cd=0$，
$$
  (\mathsf M^2+p^2)h Z_p
    =-h'' Z_p-2(h'/\lambda)D_\lambda Z_p
                       +i\,\tilde h\, C v_p .                       \tag{5}
$$
该算子式最初用于正长度紧带上的 $h$。在大端截断后，$Z_p,D_\lambda Z_p$ 有指数长度尾，$C v_p$ 可由 $C v_1$ 伸缩及反射，故可用闭图解除截断。

为对 $D_\lambda Z_p$ 取极限，只需 $W_R^*$ 与对数伸缩交织，因而在可微向量上与 $D_\lambda$ 交换。用乘法法则，在 (1) 中取紧带乘子 $k$，则
$$
      W_R^*(k D_\lambda Z_p)
              \longrightarrow k D_\lambda (2ip\sigma e^{-|p|\lambda})
$$
于分布，先给 $kZ_p$ 求导再扣去 $D_\lambda k$ 项。另一方面 $\mathcal S$ 交织 $m^2$ 与开半轴 $-\partial_\lambda^2$，所以 (5) 在 $W_R^*$ 后左端的极限是 $(-\partial_\lambda^2+p^2)(2ip\sigma h e^{-|p|\lambda})$。右边前两项的极限正好相同。于是 $W_R^*(\tilde h C v_p)\to0$，任意开轴光滑紧带都可以写为 $\tilde h$，得 (2)。

**附加正则性。** 若还知 $e\in\operatorname{Dom} S$，则 $W_R^*$ 在算子范数中收敛到 $\mathcal S(Se)^*$，以上分布收敛都是底空间强收敛。特别由 (1) 可将该有界算子在长度紧带上限制到 $Z_p$ 的所有角向值线性张成。在任意一枚正长度点，取不同正、负 $p$ 就遍历同一组角波 $Z_{\pm 1}(s)$ 的非零标量倍，$s>0$。这些波在开轴上有连续版本，因局部 Euler 导数二次可积。取有理 $p$ 的共同满测集及光滑紧带局域化，即得一枚固定角向量 $w$，满足
$$
     (w,Z_{\pm1}(\lambda))=\pm 2i\sigma e^{-\lambda},
                   \qquad \|w\|\le\|Se\| .
$$
具体对任意有限有理参数组合，先比较两侧乘紧带后的范数，再作局部化得到逐点界。在一个共同合格的 $\lambda$ 上用 $p\lambda$ 的稠密性扩展，最后取线性泛函的 Riesz 表示。由 (2) 可同时要求 $w$ 正交于 $C v_{\pm1}$ 的几乎处处本质值。对这最后一句，用 $W^*$ 在长度乘子包络中对前一角空间逐点为同一泛函的结论。将 $C v_{\pm1}(\lambda)$ 分解为其在该空间的投影和正交补，任意有限个有理伸缩的线性组合在 (2) 下像为零。对几乎每个 $\lambda$ 及每个有理组合同时用算子范数局域化，得到相应的范数不等式。可再以 $p$ 的任意光滑紧支系数平均 $C v_p$，伸缩卷积给连续角值且仍由 (2) 消去。取可数近似单位以及对数坐标的 Lebesgue 点，所得泛函可在二组角向量的共同闭包用同一上界延拓。

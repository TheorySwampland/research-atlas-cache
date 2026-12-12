# 远参考波在变动切线的局部弱极限

Lacia，t16x。采用[固定交空间 (1)](escape.md)、[高斯逼近 (1)](gaussian.md)、[推进极限 (1)](../mellin/ray.md)、02 [真长度无正原子][slope]及相应候选前提。沿用第一稿的最小磁权及无穷多阶全一假设。外变量用高斯稿坐标，$Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$，$\mathcal B_L$ 是全部方向 $Q_n\le L$ 的交空间，$P$ 是其谱上端算子。去掉真空。$E_A$ 在下文表示条件 $A$ 的正交谱投影。

## 全部共同谱带

给定 $L>0$、外矩形 $K_0$ 如高斯稿、$0<u\le2$，对每个 $\epsilon>0$，存在 $s>\delta,C<\infty$ 使对所有磁翻号奇内部波 $w$ 有
$$
   \boxed{\quad
    \sup_{\|\psi\|\le1,\ \operatorname{supp}\psi\subset K_0}
         \|E_{P\le L}(\psi\otimes w)\|
       \le\epsilon\|(1+\Lambda)^{-u}w\|+ C\|M^s w\| .
          \quad}                                                    \tag{1}
$$
这里是全部 $X\in\operatorname{supp}\pi$ 下的一致上盖，可取充分靠近 $\delta$ 的任一固定 $s>\delta$。先将 $w$ 换为 $e^{-M^2}w$，因为 $|1-e^{-M^2}|\le M^s$ 对 $0<s\le2$ 成立。拿 $v\in\mathcal B_L$ 的翻号奇单位球测试，高斯稿 (1) 把外收缩 $A_\psi v$ 一致换成 $\mathcal D_{2(N+1),N}$ 中的向量，保留翻号奇，误差可在 $(1+\Lambda)^u$ 图中小于 $\epsilon/2$。固定 $N$ 后对新测试用固定交空间稿 (1) 即得。

特别对 t16w [远参考列][far]，$b_i$ 及任意固定阶伸缩导数均使 (1) 左边在 $L^2(\pi)$ 中趋零。用 [两向预算 (1)][budget] 的同一外波，有
$$
   \boxed{\qquad
       \|E_{P\le L}\,\varphi(E)b_i\|\to0
          \qquad(\varphi\in C_c^\infty(0,\infty)).
             \qquad}                                                \tag{2}
$$
这里 $E=b+(k^2+M^2)/(4b)$，$E_0=b+k^2/(4b)$。确实 $\varphi(E)-\varphi(E_0)$ 作用后普通范数至多 $C_s\|M^s b_i\|$，$\delta<s<1/2$，由预算稿 (1) 的积分。$b\ge a>0$ 用 (1)，余下 $b<a$ 注意 $E_{P\le L}\le E_{Q\le L}\le E_{\Lambda\le\sqrt{L/b}}$，故平方范数至多
$$
 C\|(1+\Lambda)^{-u}b_i\|^2
       \int_0^a (1+\sqrt{L/b})^{2u}b^{-1/2}\,db
$$
用 $\delta<u<1/2$ 即可。这里 $b_i$ 在外变量上取常值，已乘相应外窗才是普通物理向量。由 12 [两向预算 (1)–(2)][triangle]，预算稿 (2) 若有非零配对，反向预算必发散，毋须先知偏心纵站。

## 局部弱极限

现在取变动切线 $X_i\to X$，$X_i\in\operatorname{supp}\pi$。只要求翻号奇的内部列 $w_i$ 满足
$$
       \|(1+\Lambda)^{-u}w_i\|\le1,\qquad
                \|M^{s_a}w_i\|\to0\quad(a=1,2,\dots),
                 \qquad s_a\downarrow\delta,\ s_a>\delta .          \tag{3}
$$
对任意固定外波 $\psi\in L^2(db\,dk/b)$ 及 $R>0$，
$$
  \boxed{\qquad
       \psi\otimes E_{\Lambda\le R}w_i
                   \rightharpoonup0
            \quad\text{在共同面测试的强收敛副本上}.
       \qquad}                                                      \tag{4}
$$
即对任意物理强收敛测试 $z_i\to z$ 有内积趋零。将 $E_{\Lambda\le R}$ 换作紧支有界长度窗也成立，允许不连续点为可数个正数。对更一般的窗 $g$ 若 $(1+\lambda)^u|g(\lambda)|\to0$ 于无穷，先用 (3) 截尾。结论也适用于固定超滤下的强收敛和零极限。

说明长度窗的传递。由推进稿 (1) 的证明，$Q_i\to Q$ 强预解。$b$ 和 $bY$ 是固定平移及零旋转的生成元，亦强预解。三者强对易，在 $b>0$ 上由 $\Lambda^2=Q/b-(bY)^2/b^2$ 恢复内部长度。取联合连续窗，再撤 $b=0$ 附近及无穷的截断，得物理强测试上的长度有界连续演算。由 02 的无正原子和联合谱的弱收敛，允许上述不连续点。真空可在开始处去掉，因为真空投影本身强连续。

证明 (4)。只需取 $\psi$ 支在固定外矩形 $K_0$，其中 $b\ge b_0>0$。将长度窗移到 $z_i$ 上得强列 $z'_i$，支在 $\Lambda\le R$。先以 $z''_i=E_{Q_i\le T} z'_i$ 逼近，误差至多
$$
       \|\psi\|(1+R)^u\|z'_i-z''_i\|.
$$
用到了 $Q_i$ 保持长度支撑。固定 $T>0$ 有强收敛且 $T$ 可足够大，因为 $Q$ 在正轴无原子。接着令
$$
     y_i(t)=E_{P_i(t)\le T} z'_i,\qquad
       P_i(t)=e^{-t} U_{i,t}P_i U_{i,t}^*,\quad t\ge0 ,
$$
$U_{i,t}$ 为朝本轴的推进。推进稿 (1) 及光向荷的换向尺度给出
$$
 \begin{gathered}
       E_{P_i(t)\le T}\le E_{Q_i\le T},\qquad
       E_{P_i(t)\le T}\le E_{P_i\le e^{2t}T},\\
        \lim_{t\to\infty}\limsup_i\|y_i(t)-z''_i\|=0 .              \tag{5}
 \end{gathered}
$$
最后一式直接由该稿允许 $t_i\to\infty$ 的强收敛及反选列得到，无须固定 $t$ 时 $P_i(t)$ 跨切线连续。两项都在 $Q_i\le T$，故在与 $\psi\otimes w_i$ 配对时，两者的误差至多
$$
       \|\psi\|(1+\sqrt{T/b_0})^u\|y_i(t)-z''_i\|.
$$
固定 $T$ 后可将这个代价任意减小，**不随 $t$ 增长**。最后每个固定 $T,t$ 的 $y_i(t)$ 与 $\psi\otimes w_i$ 的配对由 (1)、(3) 趋零。这证明 (4)。全过程没有在一个锐截断后保留另一方向的锐支撑，所用的是 (5) 的包含。

## 逐纤维和余项

远参考列在直积分上的应用可如此读取。取 $w_i=D^k b_i$ 及 $\delta<u<1/2$，令 $B_i(X)=\|(1+\Lambda)^{-u}w_{i,X}\|$。则 $\int B_i^2\,d\pi$ 有界。在 $B_i\ne0$ 的纤维用 $w_{i,X}/B_i(X)$，每个 (3) 末项的平方在 $B_i^2d\pi$ 下积分趋零。若某固定 $R,\psi$ 及一族有界物理测试 $z_{i,X}$，沿任意 $i_l\to\infty$、$X_l\to X$ 有强收敛子列，则
$$
 \int\big|\langle z_{i,X},
                  \psi\otimes E_{\Lambda\le R}w_{i,X}\rangle\big|^2
                                                d\pi(X)\to0 .       \tag{6}
$$
取可测测试即可。若否，在改权下以固定正测度配对有非零下界，逐项令前 $a_i\to\infty$ 个归一误差同时消失，取坏纤维与强收敛子列，违背 (4)。对 $g(\Lambda)$ 可作相同替换。

(4) 只排除了真空的**强副本**。若另满足 08 [抛物线稿 (1)、(6)][tight] 的能量紧、单轴抛物线紧以及开角无横向逃逸条件，则由该稿真空中心结论，整份真空中心投影都为零。未证明这些附加条件对所有远参考切片成立，尤其不能据 (4) 直接排除局部正规而全局奇异的方向。

[slope]: ../../20261211-ising-c4-02-entropy/front/slope.md
[far]: ../../20261211-conformal-locality/marginal/far.md
[budget]: ../../20261211-conformal-locality/marginal/budget.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md

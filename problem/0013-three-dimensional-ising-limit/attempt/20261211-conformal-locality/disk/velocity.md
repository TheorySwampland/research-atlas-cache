# 共同上谱的推进速度与单轴差

Lacia。采用[射线的绝对差 (1)](ray.md)、02 [全向速度 (1)–(2)][velocity]、[换动量和磁单位 (4)][diameter]、12 [单向锐带 (1)][sharp]及[三角式 (1)–(2)][triangle]。各向光荷和共同上谱 $P$ 使用射线稿的常数。仍只取题定实际切线。本页将 02 [谱族 (1)、(5)][flag] 中的一组联合投影损失换成一份普通向量的推进积分。实际的余量上盖尚缺。

## 观察方向

令 $U_s=e^{isK}$ 为 $U_s A U_s^*=e^s A,\ U_s B U_s^*=e^{-s}B$ 的推进。在非真空物理空间上定义
$$
       P(s)=e^{-s}U_s P U_s^*,\qquad
       D=i[K,\log P],\qquad
       M_{u,l}=\mathbf1_{A\le u}\wedge\mathbf1_{B\le l}.
$$
这里 $D$ 按 02 速度稿取，$|D|\le1$ 且与 $P$ 强对易。对任意 $s\ge0$，
$$
 \boxed{\begin{aligned}
    &M_{u,l}\ \le\ \mathbf1_{P(s)\le u+e^{-2s}l},\\
    &\mathbf1_{P(s)\le u}\ \le\ M_{u,e^{2s}u}
                                  \ \le\ \mathbf1_{A\le u},\\
    &\mathbf1_{P(s)\le u}\ \uparrow\ \mathbf1_{A\le u}
                                       \quad(s\to\infty,\ u>0).
 \end{aligned}}                                                      \tag{1}
$$
第一行先对向量作 $U_s^*$，两端预算变为 $e^s u,e^{-s}l$，用三角式。第二行直接由定义。递增由任意正推进 $t$ 把原共同带至多放大 $e^t$，可对各旋量方向单独用 Lorentz 变换的伸缩因子再取交。极限用第一行和 12 单向锐带，先令 $u'<u$，对固定 $l$ 收下 $M_{u',l}$，再穷尽。

若 $\langle v,Pv\rangle<\infty$，则
$$
 \boxed{\quad
    \langle v,(P(s)-A)v\rangle
       =\int_s^\infty e^{-t}
               \|(1-D)^{1/2}\sqrt P\,U_t^*v\|^2dt .
       \quad}                                                        \tag{2}
$$
确实在 $y=\log P$ 上对光滑谱窗 $f$ 有 $i[K,f(y)]=Df'(y)$，由速度稿的平移式或 Fourier 积分。先把 $e^y$ 乘以光滑窗截在 $[-j,j]$ 且留固定宽边，函数及导数上盖 $C e^y$。在有限推进段上 $U_t^*v$ 的 $P$ 期望至多 $e^{|t|}\langle v,Pv\rangle$。因此对两端期望和积分都可支配收敛，得有限区间的差。末端由 (1) 和谱尾支配取极限。

例如 $S,l>0$，$l\ge S$，在 (1) 取 $s=\frac12\log(l/S)$，立得
$$
      \int_0^S\|(\mathbf1_{A\le u}-M_{u,l})v\|^2du
                           \le \langle v,(P(s)-A)v\rangle .          \tag{3}
$$
(2) 对所有 $v$ 给有限正尾，单有尾积分收敛并未给速度。

## 磁热波

取 $\eta=\eta_1=e^{-a-b}\Phi_X$，写
$$
        p_X(t)=\|\sqrt P\,U_t^*\eta\|^2,\qquad
        a_X=\langle\eta,A\eta\rangle,\qquad
        j_X(t)=p_X(t)-p_X'(t).
$$
$p_X$ 是偶函数，因 $\eta$ 在空间转动下不变，且 $P$ 与转动强对易。由 (2)，$j_X(t)=\|(1-D)^{1/2}\sqrt P U_t^*\eta\|^2$。$p_X(t)$ 连续可微可先用 $\sqrt P$ 图内的强连续性。对这枚波也可取二阶导数。具体地，每一有限实区间中，谱带 $P>R$ 的尾由热磁点共同谱上盖及有限推进为 $O(e^{-cR})$。$t\mapsto U_t^*\eta=e^{-e^ta-e^{-t}b}\Phi_X$ 在小复带内普通范数有界全纯，逐尾投影用矩形两常数定理，在更小带内仍有指数尾。因而可在 $\sqrt P$ 图求导。

固定 $t\ge0$，$Y=X_{e^t}=\sigma_t X$，则
$$
 \boxed{\quad
      \int_t^\infty e^{-s}j_X(s)\,ds
       = e^{-t} p_X(t)-a_X
       = K_X(e^t) L_{Y,P}(e^{-2t}).
       \quad}                                                        \tag{4}
$$
按物理单位换元将 $X$ 的动量乘 $e^t$ 后，$U_t^*\eta$ 变成 $\sqrt{K_X(e^t)}\,e^{-a-e^{-2t}b}\Phi_Y$，而 $P$ 变成 $e^t P_Y$。同一式用于 $e^{-t}U_t A U_t^*=A$ 就是 (4)。没有在不同切线间把共同上谱取强极限。

由全体实际切线族在 $\sigma_t$ 下为双射，若一条 $Y$ 非固定，则在所有充分大的 $t$，用 $X=Y_{e^{-t}}$ 都有
$$
          \int_t^\infty e^{-s}j_X(s)\,ds
                           \ge c_Y K_X(e^t)\ge c'_Y e^{-2\beta t}. \tag{5}
$$
反之如能在任一无界的时间列上取得全族一致的 $o(K_X(e^t))$，逐条用[射线判据](ray.md)后接 02 [全部格距][family] 得到完整 C。例如统一 $j_X(t)=O(e^{-\gamma t})$，$\gamma>2\beta-1$，即足够。这里 $2\beta-1<1/2$。单条 $X$ 在正无穷的损失只检验它放大后的轨道，(5) 不能把 $X$ 和 $Y$ 对调。

## 一个只需下盖的二阶式

令
$$
      b_X(t)=p_X''(t)+\coth t\,p_X'(t)-2p_X(t),\qquad t>0.
$$
这是双曲观察方向上的径向 Laplace 算子减二。若对全部实际切线、$t\ge1$ 有
$$
           b_X(t)\ge -C e^{-\gamma t},\qquad
                        2\beta-1<\gamma\le1,                       \tag{6}
$$
则得 C。事实上
$$
      j_X'+2j_X=(\coth t-1)p_X'-b_X .
$$
$|p_X'|\le p_X\le Ce^t$，故 (6) 使 $0\le j_X(t)\le C'e^{-\gamma t}$。若能直接给 $p_X(t)\le 2a_X\cosh t$ 也足够，按 (4) 左边即至多 $a_X e^{-2t}$。后一个上盖在固定点块由 $P\le A+B$ 成立。一般的谱投影上确界不等于算子和，此页不预设 (6)。

[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[diameter]: ../../20261211-ising-c4-02-entropy/vertex/diameter.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[flag]: ../../20261211-ising-c4-02-entropy/vertex/flag.md
[family]: ../../20261211-ising-c4-02-entropy/glancing/family.md

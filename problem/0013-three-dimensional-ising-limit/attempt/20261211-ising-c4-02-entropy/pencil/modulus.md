# 角边缘密度的伸缩连续模

ising-02，Lacia。用[角边缘密度 (1)–(2)](density.md)的模型、归一化和候选前提，另用本端[收缩角窗 (4)](../review/window.md#真实的平滑增量)。通常允许 $Cd\ne0$ 和不变测度质量无穷。设 $d\rho(y)=r(y)dy$，$\rho$ 为 $d$ 方向的无量纲位置边缘律。

## 结论

在实轴上置
$$
       f_k(x)=e^{(k+1/2)x}r(e^x),\qquad k=1,2 .
$$
则两函数均在 $L^2(dx)$，$0<|t|\le1/2$ 时
$$
   \boxed{\quad
     \|f_k(\cdot+t)-f_k\|_2
                    \lesssim |t|^{1/2}\log(2/|t|) .
          \quad}                                                    \tag{1}
$$
特别 $f_k\in H^s(\mathbb R)$ 对每个 $s<1/2$ 成立，且 $\|f_k\|_{L^p(dx)}\lesssim p^2$ 对全部 $2\le p<\infty$ 成立。

另设 $Cd=0$，并在[物理三半阶约化](scalar.md)下质量常向量 $e$ 有 $\sum_j |j|\|\Pi_j e\|^2<\infty$，$\Pi_j$ 为自旋 $j$ 的投影。这一附加条件可由 [08 三阶矩稿](../../20261211-ising-c4-08-even-spectrum/crest/moment.md)的相应输入给出。此时
$$
    \boxed{\begin{aligned}
       \|f_k(\cdot+2t)-2f_k(\cdot+t)+f_k\|_2
                    &\lesssim |t|\log(2/|t|),\\
       \|f_k(\cdot+t)-f_k\|_\infty
                    &\lesssim |t|^{1/2}\log(2/|t|) .
    \end{aligned}}                                                 \tag{2}
$$
第二行取有界连续代表，$r$ 因而有离零连续代表。下文常数允许依赖模型。上述结论不用于逐条件位置概率。

## 导数波的相位

记 $Y_p=\mathscr R(p)N_p$，$A=\partial_pY_p|_{p=1}$，$L_1=\mathscr R(1)A$。物理质量取 $m$，角速度取
$$
      K=2m|S|/(1+m^2),\qquad
      \mathscr R(1)=e^{-i\theta(m) S}\mathfrak r,
            \qquad \theta(m)=2\arctan m .
$$
在物理质量空间和合成三半阶频率空间都用
$$
       (U_t b)(m)=e^{t/2}b(e^t m),\qquad
               \|b\|_{\mathcal V}^2=\int (1+m^2)\|b(m)\|^2dm .
$$
这是底空间酉，质量平方项乘 $e^{-2t}$。由[导数图解析性](../infinite/speed.md)与伸缩换元，$\|(U_t-I)A\|_{\mathcal V}\lesssim |t|$。对二幂 $R\ge1$，令 $P_R=\mathbf1_{R\le K<2R}$。有
$$
             \|P_R A\|_{\mathcal V}
                       \lesssim R^{-1/2}\log(2R) .                 \tag{3}
$$
确实取[收缩窗 (4)](../review/window.md#真实的平滑增量)中 $v=R$，将物理质量改写成 $R m$。两分量 $((M/(R p))Y_{R p},Y_{R p})$ 变为 $((m/p)Y_p,Y_p)$，积分多出 $R$，固定离零角窗 $1\le |L_R|<2$ 正好是 $P_R$。在 $p=1$ 用零阶和一阶估计消去 $1/p$ 的微分项，得 (3)。

记 $\mathscr R_t(m)=\mathscr R(1)(e^t m)$。在每一行上，$\partial_t\theta(e^t m)=2e^tm/(1+e^{2t}m^2)$，其绝对值和下一阶导数绝对值在 $|t|\le1$ 受 $C K/|j|$ 控制，$j=0$ 时该行的相位不动。因此 $\mathscr R_t-\mathscr R_0$ 在 $P_R$ 上的范数至多 $C\min(1,|t|R)$，在 $K<1$ 上至多 $C|t|$。由 (3) 的平方和得
$$
   \|(U_t-I)L_1\|_{\mathcal V}^2
      \lesssim t^2+\sum_R \min(1,|t|R)^2 R^{-1}\log^2(2R)
      \lesssim |t|\log^2(2/|t|).                                   \tag{4}
$$
这里 $\mathscr R_0$ 表示 $t=0$ 的倍率，物理动量仍是一。

## 图投影与附加自旋矩

记 $J$ 为合成频率到物理空间的 $d\mathcal H$ 嵌入，$P$ 为由物理图空间到合成图空间的图伴随。由[合成投影](density.md#质量图中的合成投影)有 $P L_1=\ell$、$J U_t=U_t J$，且 $J$ 是图等距。图伴随虽未必交织，但
$$
          \|P U_t-U_t P\|_{\mathcal V\to\mathcal V}\lesssim |t|.
$$
事实上 $b-JPb$ 与 $J$ 的像在图内积中正交。将该量与 $J z$ 同时作用 $U_t$，图配对只增加 $e^{-2t}-1$ 倍的质量项。取 $U_t z$ 遍历图单位球即得所述估计。因此 (4) 对 $\ell$ 也成立。

在 (2) 的附加前提下，$\ell(m)=\langle e,L_1(m)\rangle$。作二次差时，将 $U_{2t}A,U_t A$ 都换成 $A$ 的图误差至多 $C|t|$。余下 $\mathscr R_{2t}-2\mathscr R_t+\mathscr R_0$ 在 $P_R$ 上的范数至多 $C\min(1,|t|R)^2$，在 $K<1$ 上至多 $Ct^2$。每个 $m$ 上 $\sum_R R\|P_R(m)e\|^2\le \sum_j |j|\|\Pi_j e\|^2$。故对投影后的二幂和用带 $R$ 的 Cauchy，得
$$
 \begin{split}
    \|(U_t-I)^2\ell\|_{\mathcal V}^2
         &\lesssim t^2+\sum_R R^{-1}\min(1,|t|R)^4
                                      \|P_R A\|_{\mathcal V}^2\\
         &\lesssim t^2\log^2(2/|t|).
 \end{split}                                                       \tag{5}
$$
这一步需要 $e$ 在实际质量自旋表示中的常方向，不能只用一般联络下的合成投影。

## 到角边缘的传递

取[边缘稿 (2)](density.md#质量图中的合成投影)中 $n,h$，
$$
          -m n'=2\ell-(3-2h)n+h
                =\mathcal H[-\sqrt{\pi/2}\,\phi'] ,
            \qquad \phi(\lambda)=\int e^{i\lambda y}d\rho(y).
$$
$n,m n'$ 已在合成质量图中，故 $(3-2h)n,h$ 的一阶及二阶伸缩差均为 $O(|t|)$。于是 $-mn'$ 的伸缩差有 (4) 与适用时 (5) 的模。由 $\mathcal H U_t=U_{-t}\mathcal H$，$\phi'$ 在 $1-\partial_\lambda^2+2/\lambda^2$ 的型域中有同样的模。这同时控制 $\phi'$ 及 $\phi''$ 在底空间的伸缩差，因为对长度微分仅多出 $e^t$ 倍率，在二次差中改回一的代价也是 $O(|t|)$。利用奇偶性延至全实轴。Fourier 变换同样反转伸缩，由 Plancherel 得 $yr(y),y^2r(y)$ 的底空间估计。取正轴，$y=e^x$，乘 $e^{x/2}$ 后成为 (1) 及 (2) 首行。

最后，在 $x$ 上作 Fourier 变换，取 $t=2^{-j}$，在频率 $2^j\le|\xi|<2^{j+1}$ 上 $|e^{it\xi}-1|$ 一致离零。相应频段的二次范数至多 $C(1+j)2^{-j/2}$，有 (2) 首行时至多 $C(1+j)2^{-j}$。前者直接给 $H^s$，每个频段用 Fourier 反演的无穷范数上盖和二次范数插值得 $L^p$ 上盖 $C(1+j)2^{-j/p}$，求和给 $Cp^2$。后者给一致收敛的连续代表，平移差的无穷范数按频段至多 $C\min(1,2^j|t|)(1+j)2^{-j/2}$，求和即为 (2) 末行。低频 $|\xi|<1$ 均按二次范数直接控制。

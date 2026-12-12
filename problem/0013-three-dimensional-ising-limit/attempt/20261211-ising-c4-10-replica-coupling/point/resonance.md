# 最低幂与高出正偶数的角根

ising-max-10，Lacia。使用 [周期极点 (1)–(5)](pole.md)、[两端标签 (1)](end.md)（3a1cff82）、[第二个标签 (1)–(4)](edge.md)（0971355a）、[全部整圈 (1)](circuit.md)及其候选输入。另用 06 [短长度 (1)](../../20261211-c4-06-exterior-response/disk/short.md)（blob 78a1551c）和 02 [磁权 (1)](../../20261211-ising-c4-02-entropy/weight.md)（c1e41e0a）。工作在给定 $d=1/2+\delta$ 的一份极端磁权上，$n<\infty$。这里极端指在同一个紧不变集、同一个 $d$ 的加权概率凸集中为极点。故中心的伸缩不变有界函数几乎处处常数，否则对不变水平集作条件化即分解该权。这个假设不要求磁权本身平移不变。

## 命题

$P_0(z)=z^2 I+2z C_0+A_0$ 在整个 $n$ 维磁角张成上用，不先压到 $V_\infty$。则
$$
 \boxed{\quad
     \det P_0\big(i(1+\delta+2j)\big)\ne0\quad(j=0,1,\ldots)
       \quad\Longrightarrow\quad
       K|_Y\text{ 在 }1\text{ 的代数重数为一} .\quad}                  \tag{1}
$$
进而该前提下不能有 $k=2$。即使不加高根前提，只要 $k=2$，$K|_Y$ 在特征值 $1$ 处的**几何**重数也至少是二。这后一条不要求磁权极端。$k$ 为预解逆矩阵系数秩。

## 有限模谱时的低质量上盖

在质量表示取共同磁波 $\Phi(m)=m^{d-1}e$，略去共同正常数。记
$$
         h_X(L)=\|\mathbf1_{M\le L}\Phi_X\|.
$$
与短长度稿的 $h_X$ 一致到两侧共同常数，$h_X(1)$ 有一致正上下界。则对磁权几乎处处的 $X$，有
$$
                h_X(L)\le C_\pi L^\delta,\qquad L>0.               \tag{2}
$$
确实，增广整锥模酉在内部质量坐标上作
$v(m)\mapsto e^{s/2} A_s v(e^s m)$，$A_s=e^{isB}$，同时它逐切线作用。故
$$
     e^{-\delta s}h_X(e^s)
         =\|(\mathbf1_{m\le1}m^{d-1} A_s e)_X\|.
$$
在左端截断的磁波上用模酉即可，不直接作用于无限范数的 $\Phi$。右边内部向量是有限指数和。取有限个固定 $s$ 使系数矩阵可逆，将各向量用这些读数恢复。在这有限个固定尺度上，逐切线的右端范数由共同滑动幂界控制。于是对所有有理 $s$ 有共同上盖，按左端的单调性推广。这里没有要求 $B$ 本身逐切线作用。

## 负端首项的维数

取周期极点稿里的 $W(qP)(p)f$，$f$ 内紧光滑，记所得内部波为 $u$。真长度有固定上界，静止自旋为零。由 06 短长度 (1) 逐切线读取，用 (2) 积分，有 $a\in L^2(\pi)$ 使
$$
         \|\mathbf1_{M\le L}(u-a\Phi)\|
               =O_u(L^{\delta+\eta})\qquad(L\downarrow0),          \tag{3}
$$
其中 $a$ 以中心乘法作用，$\eta>0$。确实短长度半径固定后系数的上盖至多为 $C\|u_X\|$，由低质量配对极限可测。

因 (2)–(3)，在 $d\ell$ 规范，$u$ 负端 Frobenius 展开的非零指数实部至少为 $\delta$，等于 $\delta$ 时无对数项。这个结论只需在每个固定宽度的平移窗上取二次范数，有限个不同振荡在固定窗的 Gram 矩阵正定。因此同一结论适用于分布核本身，否则用一枚内紧窗保留相应首项即可。

只考察复指数恰为 $\delta$ 的系数。按几何伸缩 $\mathscr G_s$ 作
$e^{-\delta s}\mathbf1_{M\le1}\mathscr G_s u$，在 $d\ell$ 规范对应 $e^{-\delta s} u(\ell+s)$ 截在 $\ell\le0$。令 $s\to-\infty$ 作长段平均，只有该系数乘 $e^{\delta\ell}$ 留下。由有限展开的负端余幂，在二次空间中强收敛。按 (3)，同样的平均与下式之差趋零，
$$
                \mathbf1_{M\le1}(a\circ\sigma_s)\Phi .
$$
这里用 $\mathscr G_s\Phi=e^{\delta s}\Phi$ 和几何伸缩对中心的作用。因 $h_X(1)$ 的两侧常界，平均系数在 $L^2(\pi)$ 强收敛。其极限伸缩不变，确实单项范数对充分负的 $s$ 一致有界，改变有限长度的两端不影响平均，各固定平移在 $L^2(\pi)$ 上有界。由极端性，极限常数。故 $\delta$ 首系数只能在磁直线。

在周期极点稿的记号下，这证明 $N(z)^\top=q(z)U(z)^\top$ 在 $z=-i\delta$ 至多有简单极点，其留数像在 $\mathbb C e$。因为卷积窗可将该点的单列 Fourier 系数取成任意值。没有将同一实部的其它振荡一同算为常标签。

## 没有高根时

由[预解秩 (3)](../orbit/inverse.md) 的乘积式，若 (1) 左端成立，$\Psi(i\delta)$ 可逆。因
$\Psi(z)P(z)=P_\infty\Psi(z)$，有理投影在 $i\delta$ 正则，故在 $-i\delta$ 也正则。可选 $q$ 在这两点均非零。于是 $U(z)^\top$ 在 $-i\delta$ 至多有秩一简单极点。

但两端标签稿的最后一式等价于
$$
    U(z)^\top=c(z)(\alpha X-1)
          (\alpha X K-I)^{-1}D_+G^{-1}P_\infty\Psi(-z),
            \qquad X=e^{\pi z},\quad\alpha=e^{i\pi\delta}.
$$
此处 $c(z)(\alpha X-1)$ 在 $-i\delta$ 正则非零。故 $(\alpha X K-I)^{-1}D_+$ 也至多有秩一简单极点。$Y$ 由 $D_+$ 和 $K D_+$ 的像张满，因两端标签 (1) 第三行有非零的 $D_-$ 系数。于是整份预解有同一极点阶和留数像上盖，第二组列可用
$$
    (\alpha X K-I)^{-1} K D_+
            =(\alpha X)^{-1}(I+(\alpha X K-I)^{-1})D_+ .
$$
结合 $Ke=e$ 得 (1)。

## 秩二时的一枚左特征行

假定 $k=2$。若 $e$ 的谱只在零，则已有 $n=1$，不可能。取第二个标签稿的 $w,b$，$Cw=e+b(w-e)$。在 $V_\infty$ 上令
$$
               z=G^{-1}v+b Gv,\qquad D_+z=D_-z=e+b w .
$$
等式由 $D_-Gv=e$、$D_-G^{-1}v=Cw$ 得到。令 $\ell$ 为由 $D_+\bar z=D_-\bar z$ 作左槽的线性行。则
$$
       \ell D_+=z^\top G,\qquad
       \ell D_-=z^\top G^{-1},\qquad
                          \ell K=\ell .
$$
最后一式在 $D_-$ 上由两端标签 (1) 立得。又有
$$
     Q(X)=X^{-1}(X D_+^*-\alpha D_-^*)
                           (X D_+-\bar\alpha D_-)
$$
按 Laurent 恒等式读，所以 $Q(\bar\alpha)z=0$，即 $z^\top Q(\alpha)=0$。代入两端标签 (1) 的 $K D_+$ 式即得其余部分。特别对任一非零剩余频率，
$$
             \ell e_\lambda=(b+x_\lambda)p_\lambda\ne0,
             \qquad x_\lambda=e^{-2\pi\lambda},
             \quad p_\lambda=\|e_\lambda\|^2 .                       \tag{4}
$$
这是因为 $D_+\bar z=\bar b(e+b w)=\bar b e+w$，且 $w$ 在该谱点的分量为 $x_\lambda e_\lambda$。

若 $K|_Y$ 在特征值 $1$ 处几何重数为一，则它的多项式代数含非零秩一算子 $e\ell$。确实先以多项式投到该广义特征空间，再取唯一 Jordan 块的最高非零幂，像为右特征线，行空间为左特征线。即使 $\ell e=0$ 也可用。取最大剩余频率 $\lambda>0$，由[第二个标签稿 (3) 的证明](edge.md#用极端和频消去)，$\mathcal B(e_\lambda,e_\lambda)=0$。故全部整圈 (1) 给 $e_\lambda^\top e\,\ell e_\lambda=0$，但 $e_\lambda^\top e=p_\lambda$，与 (4) 矛盾。证几何重数下界。

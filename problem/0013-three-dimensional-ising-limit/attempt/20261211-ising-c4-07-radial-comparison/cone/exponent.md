# 一次上盖下由局域导数到向内酉群

这是独立引理。令 $\mathcal N$ 为 von Neumann 代数，$\Omega$ 是循环分离单位向量。$b,Q$ 为强交换非负自伴算子，$b\Omega=0$，$0\le Q\le b$，且
$$
                 e^{itb}\mathcal N e^{-itb}\subset\mathcal N
                                         \qquad(t\ge0).
$$
称算子光滑，若对 $b$ 平移的共轭作用有所有阶范数导数。记 $\mathcal D=\bigcap_j\operatorname{Dom}b^j$。假设对所有光滑 $A\in\mathcal N,\ B\in\mathcal N'$ 有
$$
                    QAB\Omega=AQB\Omega+BQA\Omega .                \tag{1}
$$
则
$$
             \boxed{\quad
                e^{itQ}\mathcal N e^{-itQ}\subset\mathcal N
                                         \qquad(t\ge0).
                    \quad}                                         \tag{2}
$$
只给推进高次幂上盖的局域荷不能直接使用本引理。证明在[奇次荷的弱式](../chart/leibniz.md#有界楔算子)与 [08 的有界端点弧延拓](../../20261211-ising-c4-08-even-spectrum/ward/semigroup.md#固定端点的积分延拓)基础上补出任意阶对易子和对角线向外的延拓。

## 所有阶的弱局域性

光滑算子保持 $\mathcal D$，且在每个 $b^j$ 图上有界，由对易展开即可。$Q$ 把 $b^{j+1}$ 图有界送到 $b^j$ 图。记 $T_0=A$，
$$
                   T_{n+1}=[Q,T_n]\quad\text{在 }\mathcal D .
$$
每个 $T_n$ 把 $b^{n+j}$ 图有界送到 $b^j$ 图，形式伴随由 $(-1)^n\operatorname{ad}_Q^n(A^*)$ 给出，故可闭。要证
$$
                   [T_n,B]=0\quad\text{在 }\mathcal D
                                  \quad(n\ge0).                    \tag{3}
$$

$n=1$ 时，(1) 给 $T_1 B\Omega=B T_1\Omega$，并可将 $B$ 换成 $BC$，$C\in\mathcal N'$ 也光滑。因此 (3) 在 $C\Omega$ 上成立。这些向量在每个 $b^j$ 图中稠密。确实先取 $\mathcal N'\Omega$ 的 Hilbert 空间逼近，再用 $b$ 的负时间光滑紧支卷积，固定核把原范数有界送到任一图范数，最后让卷积核趋于单位即可。由图连续性得到 $n=1$。

对光滑 $B$ 和 $\xi,\eta\in\mathcal D$，刚证得的式子可写成
$$
 \begin{aligned}
   0={}&\langle Q\xi,A B\eta\rangle
          -\langle\xi,AQ B\eta\rangle\\
      &-\langle Q B^*\xi,A\eta\rangle
          +\langle B^*\xi,A Q\eta\rangle .                         \tag{4}
 \end{aligned}
$$
已把 $Q$ 移离 $A$，所以对任意有界 $A\in\mathcal N$ 成立，只须用正时间小卷积强逼近。

若已知 (3) 对 $T_n$ 成立，则其在 $\mathcal D$ 上的闭包从属于 $\mathcal N$。事实上 $\mathcal D$ 在每个光滑的右侧酉及其逆下不变，故闭图被相应的两个对角酉保持。右侧光滑酉强星生成 $\mathcal N'$，可先对有界自伴元作负时间小卷积再取指数。因而闭图投影与右侧所有对角酉对易，即得从属性。将闭包作极分解 $U|T|$，则 $U|T|\mathbf1_{[0,L]}(|T|)$ 属于 $\mathcal N$，在 $\mathcal D$ 上逐向量收敛到 $T_n$。以此代入 (4) 的 $A$，四处输入都在 $\mathcal D$，可直接令 $L\to\infty$。所得即 (3) 的下一阶。归纳完成。

## 在对角线处所有阶导数消失

置 $P=b-Q\ge0$，
$$
          U(x,y)=\exp(i xQ+i yP),\qquad
          F(x,y)=\langle\xi,[U(x,y)A U(-x,-y),B]\eta\rangle ,
$$
$A,B$ 仍光滑，$\xi,\eta$ 取 $b$ 有界谱带的任意向量。$F$ 在实平面光滑，由 $\mathcal D$ 及上述图上盖。对每个 $t\ge0$，
$$
               \partial_x^j F(t,t)=
                       i^j\langle\xi,[\operatorname{ad}_Q^j
                       (e^{itb}Ae^{-itb}),B]\eta\rangle=0 .
$$
确实正向 $b$ 平移后仍在 $\mathcal N$ 且光滑。沿对角线再求导，得所有混合导数也在正半对角线上为零。没有用形式 Taylor 级数的收敛。

## 固定端点的弧

任取 $x_*,y_*>0$，取 $0<a<\min(x_*,y_*)$、$d>\max(x_*,y_*)$。由 [08 弧延拓](../../20261211-ising-c4-08-even-spectrum/ward/semigroup.md#固定端点的积分延拓)，以
$$
 \begin{gathered}
    s_*=(x_*-a)/(d-a),\qquad t_*=(y_*-a)/(d-a),\\
    \lambda=s_*(1-t_*)/\big(t_*(1-s_*)\big),\quad
    h(s)=s/(\lambda+(1-\lambda)s),\\
    \gamma_r(s)=\big(a+(d-a)s,\,
                  a+(d-a)((1-r)s+r h(s))\big)
 \end{gathered}
$$
给出的任一多项式矩
$$
                     \int_0^1 p(s) F(\gamma_r(s))\,ds
$$
在 $[0,1]$ 的某复邻域全纯。为核对，构成 $F$ 的两个矩阵元分别延拓到两个虚坐标同负及同正的管内。紧谱测试端的指数在紧集上一致有界，未截断的中间端用 $Q,P\ge0$。对实 $r$ 可将两积分中 $s$ 的路径各自移到 $s=u\pm i\epsilon u(1-u)$，符号对应可用的半管。因 $\Im h(s)=\lambda\Im s/|\lambda+(1-\lambda)s|^2$ 且 $h(s)-s=O(u(1-u))$，对 $[0,1]$ 的同一复邻域仍在相应开管，端点不变，故有全纯延拓。

在 $r=0$，原实路径上可在积分内按实参数任意阶求导，因实参数函数光滑且区间紧。上节给所有这些导数为零。因此全纯性使矩在 $r=1$ 也为零。多项式稠密给 $F(\gamma_1(s_*))=F(x_*,y_*)=0$。用紧谱向量稠密和两侧光滑逼近，得所有正 $(x,y)$ 的向内性，再由强连续性取 $y=0$，即 (2)。

# 同时翻转的有限对偶与单层正流的集中

## 有限对偶

设 $P^+\succeq P^-$、$Q^+\succeq Q^-$ 分别是两套有限自旋上的随机序，记 $\pi^\pm=P^\pm\otimes Q^\pm$。取两层间任意不交的匹配点对 $i,j(i)$，权 $a_i\ge0$。对有序的两套双层配置 $x\ge y$，定义
$$
 C(x,y)=\sum_i a_i\mathbf1\{x_i=x_{j(i)}=+,\ y_i=y_{j(i)}=-\}.
$$
在以 $\pi^+,\pi^-$ 为边际的全部有序耦合中，
$$
      \boxed{\quad \max E C(X,Y)=
                  \inf_\Phi (E_{\pi^+}\Phi-E_{\pi^-}\Phi).\quad}     \tag{1}
$$
右边只需以下两个局部约束。

* $\Phi$ 对每个自旋非减。
* 每个点对在其余所有自旋任意固定时，从 $--$ 到 $++$ 的函数增量至少为 $a_i$。

确实，允许在每条 $x>y$ 上放非负流，只要求散度为 $\pi^+-\pi^-$。有序耦合给出这种流。反过来，有限无环图上的任意这种流都能分解为从正散度到负散度的路径流。一条路径可直接改到起终点，因为 $C(x,z)\ge C(x,y)+C(y,z)$。把公共质量放在对角线得合法有序耦合，费用只增不减。有限线性规划的对偶是 $\Phi(x)-\Phi(y)\ge C(x,y)$ 于所有 $x>y$。正向显然，反向把同时变化的匹配对先逐对翻转，再调余下的单点，就得到上述局部约束与全部约束的等价性。

## 单层正流无法在典型配置承担固定比例的梯度

以下使用[全尺度输入](../higher/bootstrap.md)、[奇投影](../higher/signed.md)及[严格磁响应差](../transport/rigidity.md)。取临界三维原格零场自由态，在一个固定有界物理开盒 $D$ 中考虑格距 $R^{-1}$。写
$$
      X_R(f)=\frac1{R^3g_R}\sum_i f(i/R)\sigma_i,\qquad
      D_i^R F=R^3 g_R\frac{F(\sigma^{i+})-F(\sigma^{i-})}{2},
      \qquad g_R=G(Re_1)^{1/2}.
$$
任一非负 $f\in C_c^\infty(D)$ 均存在只读 $D$ 内格点的**递增函数** $F_R$，同时满足
$$
       E F_R^2\longrightarrow0,\qquad
       R^{-3}\sum_i E|D_i^R F_R-f(i/R)|^2\longrightarrow0.          \tag{2}
$$
梯度处处非负。后式给出典型梯度逼近，允许在非常稀有的配置上几乎为零。

特别地，若对所有内区函数有正流表示
$$
     \mathcal B_R(F)=R^{-3}\sum_{i\in RD} E[W_i D_i^R F],
            \qquad W_i\ge0,\qquad
            |\mathcal B_R(F)|\le C \|F\|_2 ,                        \tag{3}
$$
则对每个内紧盒 $D'\Subset D$ 和每个 $c>0$，
$$
            R^{-3}\sum_{i\in RD'}\Pr(W_i\ge c)\longrightarrow0.     \tag{4}
$$
在 (2) 取 $f\ge1$ 于 $D'$，凡 $D_i^R F_R\ge1/2$ 时该站贡献至少为 $E[W_i\mathbf1_{D_i^R F_R\ge1/2}]/2$，坏集的平均概率趋零，即得 (4)。若 $\mathcal B_R(F)=\operatorname{Cov}(X_R(u),F)$ 且 $u$ 为非负有界体窗，(3) 的有界性由二点行和给出。以未归一总磁化及半差梯度表出的原流权 $w_i$ 在此正好是 $W_i=w_i/(R^3g_R^2)$。这包括[热浴正核](../scale/gradient.md)积分到无穷后产生的正流，表示可先在有限自由大盒中取。

若 $D$ 内边际对原格有统一双向密度界，(2) 及 (4) 不变。更一般地，若这些密度在某个 $L^p$ 一致有界，$p>1$，(4) 也成立。下节所用有限阶逼近可使第一式在每个固定 $L^q$ 中成立，后一式给出的坏集概率用 Hölder 换律即可。尤其允许在远处固定任意有号图样，以及在统一指数矩范围内的正负磁窗倾斜。也可把一整族这样的正流连同参数一起积分，只须 (3) 右端对积分后的输出成立，且坏集概率在相同混合下消失。

## 正梯度的放大

先在任一磁场切线 $X$ 上做。对于磁柱函数 $F(X)=\Phi(X(f_1),\ldots,X(f_k))$，$f_i\in C_c^\infty(D)$ 非负，$\Phi$ 单调且一、二阶导数有界，定义
$$
            D_z F=\sum_i (\partial_i\Phi) f_i(z).
$$
允许 $\Phi$ 线性增长。令 $\rho$ 为紧支光滑非负磨光核，$M_s(z)=X(\rho_s(z-\cdot))$，$A_s=E|M_s(0)|$，$U_s=M_s/A_s$。对 $L(u)=\sin(\tau u)$，$\tau>0$ 固定足够小。[局部复原 (2)–(3)](../transport/rigidity.md)给系数 $c_s$ 和固定 $d_*>0$ 使
$$
     c_s-B_s\ge d_*,\qquad B_s=E L'(U_s(0)),\qquad
      A_s\int f(z)L(U_s(z))\,dz-c_s X(f)\longrightarrow0            \tag{5}
$$
于 $L^2$，沿固定的二幂 $s\downarrow0$ 即可。该收敛也在每个固定 $L^q$ 中成立。为说明后一句，第二项有一致全阶矩，第一项本身的绝对值上盖 $C_f A_s$ 随 $s$ 增大，需要另外的矩控制。可在原格应用下述正负项分解。若 $F$ 对自旋的半差绝对值至多 $b_i\ge0$ 且 $F$ 为奇函数，则 $B=\sum_i b_i\sigma_i$ 满足 $B\pm F$ 递增。对 $F$ 在正负域分别取截断幂并用 FKG，有
$$
                 E|F|^{2m}\le E|B|^{2m}.
$$
确实，$F$ 不一定单调，但 $G=(B+F)/2$ 与 $H=(B-F)/2$ 都是递增奇函数且和为 $B$。对每个混合项 $E G^j H^{2m-j}$，两指数为偶时非负，均为奇时由 FKG 和奇对称性亦非负。比较 $(G-H)^{2m}$ 与 $(G+H)^{2m}$ 的展开即得。此推导可直接在切线上用非负测试的 FKG 作相同展开。对 (5) 的第一项取 $B=\tau X(|f|*\check\rho_s)$ 即可，二点行和和 Wick 给一致全阶矩。

固定很小 $\epsilon>0$，改用单调函数 $J(u)=u-\epsilon L(u)$。将 $X(f_i)$ 替换为
$$
        T_s(f_i)=\int f_i(z)\frac{A_s J(U_s(z))}{1-\epsilon c_s}\,dz .
$$
这在各个固定 $L^q$ 里趋于 $X(f_i)$，故新函数 $F_s=\Phi(T_s(f_1),\ldots,T_s(f_k))$ 逼近原 $F$。梯度的局部乘数为
$$
      p_s(z)=\frac{1-\epsilon L'(U_s(z))}{1-\epsilon c_s},\qquad
      m_s=E p_s(z)=\frac{1-\epsilon B_s}{1-\epsilon c_s}
                   \ge1+c\epsilon,\qquad
      E p_s^2\le m_s^2(1+C\epsilon^2).
$$
它处处为正。于是对本页固定的目标 $f$，有
$$
 \begin{aligned}
    E\int f(z)D_z F_s\,dz
       &=m_s E\int f(z)D_z F\,dz+o(1),\\
    E\int |D_z F_s|^2\,dz
       &\le m_s^2(1+C\epsilon^2) E\int |D_z F|^2\,dz+o(1).
 \end{aligned}                                                       \tag{6}
$$
第一式把卷积移给 $f$，第二式用卷积的 $L^2$ 收缩。两式中均可把 $\partial\Phi$ 的输入换回原线性窗。对固定光滑函数乘以 $p_s$ 或 $p_s^2$ 的空间积分，用[偶混合](even.md)与支配收敛，减去其均值后在 $L^2$ 中趋零，所以不要求这些乘数与 $F$ 独立。固定 $s$ 后用带正求积权的有限 Riemann 和同时逼近 $F_s,D F_s$，便又得到同一类单调柱函数。保持支撑在 $D$ 只须每一步选择足够小的 $s$。

从 $F=X(f)$ 起步，做 $n$ 步，取 $\epsilon=n^{-2/3}$。每步把新柱函数除以相应 $m_s$。每次都可先固定前面的全部选择，再使这一步的逼近误差在 (6) 和所需的各个固定 $L^q$ 中小于 $n^{-3}$。所得 $F^{(n)}$ 满足
$$
 \begin{aligned}
     \|F^{(n)}\|_q &\le (1+c\epsilon)^{-n}\|X(f)\|_q+O(n^{-2}),\\
     E\int f D F^{(n)} &=\|f\|_2^2+O(n^{-2}),\\
     E\int |D F^{(n)}|^2 &\le (1+C\epsilon^2)^n
                                        (\|f\|_2^2+O(n^{-2})).
 \end{aligned}
$$
由 $n\epsilon\to\infty$、$n\epsilon^2\to0$ 得到切线版的 (2)。这与[平面低梯度逼近](speed.md)的方向不同，这里保持了非负梯度，并使它逼近指定的正测试。

## 回到原格

对每个固定的柱函数，直接把切线读数换回原格 $X_R$。由有界二阶导数，归一半差与在真实自旋处计算的 $D_{i/R} F$ 之差一致为 $O_F((R^3g_R)^{-1})$。一阶导数有界，格点黎曼和和联合收敛传递两项梯度积分。磁窗共同全阶矩给所需范数收敛。若原格上两项误差之和的下确界不能沿全列趋零，就在坏列中取一枚切线，先固定足够大的 $n$，再送 $R\to\infty$ 得到矛盾。可对所需的有限个 $q$ 一起做或对角化到所有固定 $q$。因而 (2) 成立。

(4) 只限制以每一层单独构造的正流。式 (1) 仍允许两层的流在整个双层配置上共同选择，尤其允许把费用放到两层都很稀有的地方。

# 原网单原子生成消灭与完整转移

采用[纯有限原子上的生成场](../commutator/generator.md)、[全空间能量提升 (7)](lift.md)及[逐原子有理相位 (1)](../global/inner.md)的候选前提。仍假定纯单原子层 $\mathcal H_1$ 非零。这里 $\mathcal H_1$ 不含真空，唯一原子位置为 $y$，光向动量为 $l=b>0$。写
$$
          \mathcal X=\mathcal H_1\cap\operatorname{Dom} b^{-1/2},
                 \qquad \mathcal Y=\operatorname{Dom}\sqrt b .
$$
两者取各自的图范数。$\mathcal Y$ 在**原 Hilbert 空间** $\mathcal H$ 中定义，允许任意非原子和无限计数部分。$\mathcal K_1$ 为单原子标准实子空间。

## 从半轴到所有单原子波

存在唯一连续实线性映射
$$
     \xi\in\mathcal X\ \longmapsto\
                           W_\xi\in\mathcal B(\mathcal Y,\mathcal H)
$$
在 $\mathcal K_1\cap\mathcal X$ 上等于从属提升 $\widetilde T_\xi$，并满足
$$
 \boxed{\begin{aligned}
      W_\xi\Omega&=\xi,\qquad W_\xi\text{ 在 }\mathcal Y\text{ 上对称},\\
      e^{itb}W_\xi e^{-itb}&=W_{e^{itb}\xi}\qquad (t\in\mathbb R),\\
      \|W_\xi u\|^2&\le 2\|\xi\|^2\|u\|^2
                     +4\|b^{-1/2}\xi\|^2\|\sqrt{L_I}u\|^2
                 \qquad(\xi\text{ 支在 }y\in I).
 \end{aligned}}                                                     \tag{1}
$$
这里 $L_I=\sum_{y\in I}l_y$，$l_y=b p(\{y\})$ 用加回质心后的概率 $p$。对任意 $\xi$ 可取全轴 $I$，再用 $L_I\le b$。对任意 $s$，若 $e^{isb}\xi\in\mathcal K_1$，有
$$
             W_\xi=e^{-isb}\widetilde T_{e^{isb}\xi}e^{isb}
                                \quad\text{于 }\mathcal Y .          \tag{2}
$$
只在这种可平移入标准实子空间的情形声明它在该平移楔内有已知的自伴从属延拓。

为证，先在 $\mathcal K_1\cap\mathcal X$ 上用[提升界 (7)](lift.md#单原子场)。实线性来自图上唯一性，对 $\mathcal N'$ 的 $b$ 光滑算子 $C$ 有
$\widetilde T_\xi C\Omega=C\xi$，此类向量图稠密。对 $t\ge0$，$\operatorname{Ad} e^{itb}$ 将该提升送到从属于 $\mathcal N$ 的算子，有真空向量 $e^{itb}\xi$，这向量仍在 $\mathcal K_1$。最后一条可在有限层以自伴谱截断作用于真空并取极限看出，因为 $e^{itb}$ 在约化楔向内。用图上唯一性得正向协变。于是先用 (2) 定义在递增并 $\bigcup_{s\ge0}e^{-isb}(\mathcal K_1\cap\mathcal X)$ 上，定义与 $s$ 无关，给出实线性、对称性和 (1) 的全轴界。

这个并在 $\mathcal X$ 以**实**线性拓扑稠密。事实上 $\mathcal K_1\cap\mathcal X$ 的复张成已在该图中稠密。用乘子
$$
         F_\epsilon=1-\int_0^\infty
                           \epsilon e^{-\epsilon t} e^{itb}dt
                     =\frac{-ib}{\epsilon-ib}
$$
将 $\mathcal H_1$ 有界送入 $\mathcal X$ 并保持 $\mathcal K_1$，再送 $\epsilon\downarrow0$ 即知。若 $z\in\mathcal X$ 对上述并实正交，对每个 $\xi\in\mathcal K_1\cap\mathcal X$ 有 $\Re\langle z,e^{itb}\xi\rangle_{\mathcal X}=0$ 对全部实 $t$ 成立，因正时间保持该实子空间。这个矩阵元是严格正半轴上有限复测度的 Fourier 变换。加上共轭为零，且正负支撑不交，故矩阵元为零，$z=0$。由此完成延拓。若需保持位置支撑 $I$，单原子的位置投影保持 $\mathcal K_1$，因为与模群和模共轭交换，见[最高项 (3)](../commutator/highest.md#结合律及模共轭)。因此上述并与逼近可限制在该投影内，给出 (1) 最后一行。

## 完整剖面与有理相位

若 $V$ 是保真空向内酉，与 $b$、纯有限原子投影及单原子投影交换，则
$$
                         V W_\xi V^*= W_{V\xi}.                     \tag{3}
$$
确实从属提升的共轭在同一楔内，真空向量属于 $\mathcal K_1\cap\mathcal X$，由与上段相同的约化和图上唯一性得到该实子空间的 (3)。用 (2) 及稠密性即得全部 $\mathcal X$。因 $V$ 在 $\mathcal X$ 上满射，其逆也满足 (3)，这里无需其逆向内。

特别 $V$ 可取非负 Borel 剖面的 $e^{iH_f}$，$H_f=b p(f)$，或 $e^{iL_f}$，$L_f=\sum f(y)l_y$，还可用[主端有理相位](../global/inner.md)。各式先适用于有界非负剖面，再分解实窗，并在共同谱上按有界收敛取极限。于是一切 $e^{i(H_f-L_f)}$ 均与 $W_\xi$ 交换。这里说交换均在 $\mathcal Y$ 上，所有这些酉保持该域。

记 $Q_j(f)=\sum_y f(y)l_y^j$。由 (3) 对每个正奇数 $j$ 及有界 Borel 实窗 $f$ 还有
$$
           e^{itQ_j(f)}W_\xi e^{-itQ_j(f)}
                         =W_{\exp(it f(y) l^j)\xi}
                         \qquad(t\in\mathbb R).                    \tag{4}
$$
对 $j=1$ 已有。对指标窗 $I$，由 $B_c(x)=(1+icx)/(1-icx)$ 的相位 $2\arctan(cx)$ 作归纳。扣除低于 $j$ 的各奇次相位后，乘整数幂，令 $c\downarrow0$，使首项系数趋于 $t$。每个固定谱点有 $\sum l_y\le b<\infty$，Taylor 余项受 $O_{j,t}(c^2 b^{j+2})$ 控制。故在 $\mathcal X$ 和 $\mathcal Y$ 的图中都有强收敛。这里使用了 (3) 对逆的结论，未把 $e^{itQ_j}$ 本身认作向内。最后由简单函数逼近窗给一般式。

## 生成消灭

令
$$
        A^+(\xi)=\tfrac12(W_\xi-iW_{i\xi}),\qquad
        A^-(\xi)=\tfrac12(W_\xi+iW_{i\xi}).
$$
前者对 $\xi$ 复线性，后者共轭线性。两者均为 $\mathcal Y\to\mathcal H$ 的有界算子，满足
$$
 \boxed{\begin{aligned}
      A^+(\xi)\Omega&=\xi,\qquad A^-(\xi)\Omega=0,\\
      \langle v,A^+(\xi)u\rangle
           &=\langle A^-(\xi)v,u\rangle\qquad(u,v\in\mathcal Y),\\
      V A^\pm(\xi)V^*&=A^\pm(V\xi)
                \qquad\text{对 (3)、(4) 中的各酉}.
 \end{aligned}}                                                     \tag{5}
$$
这些由实线性和对称性直接给出，尚不需要对一般 $\xi$ 的自伴性。

对所有有界实 Borel $F(y,l)$ 若 $|F(y,l)|\le C l$，写
$$
              Z_F=\sum_{y:l_y>0}F(y,l_y).
$$
则 (5) 中也可用 $V=e^{iZ_F}$，在 $\mathcal H_1$ 上作用为乘 $e^{iF(y,l)}$。先对 $F=f(y)l\,G(l^2)$，$G$ 为有界连续函数，在 $l\le R$ 一致多项式逼近 $G(l^2)$。在 $b\le R$ 上指数相位的误差受 $C R$ 乘一致误差控制，送 $R\to\infty$ 后酉在各图中强收敛。再用有界点态收敛和单调类，从乘积函数得 $F(y,l)/l$ 的全部有界 Borel 函数。特别可同时读每个位置和任意远离零的动量窗中的原子数，取 $F=t\mathbf1_D$，$D\subset\mathbb R\times[\epsilon,\infty)$，$\epsilon>0$。

写 $N_D=\#\{y:(y,l_y)\in D\}$。若 $\xi$ 支在 $D$，则
$$
       \mathbf1_{\{N_D=k\}}A^\pm(\xi)u
                      = A^\pm(\xi)\mathbf1_{\{N_D=k\mp1\}}u .       \tag{6}
$$
负计数投影为零。若 $\xi$ 支在 $D$ 外，则右侧指标仍为 $k$。这是把 (5) 在 $t\in[0,2\pi]$ 上积分。允许一般无限原子输入，因为 $D$ 离开零质量，计数逐点有限。任意多个这样的集合可以同时指定。因此在原子**位置及质量**的整数值计数测度上，$A^+$ 精确加一枚，$A^-$ 精确减一枚。在任何有限位置与质量分割下，这句话指各个投影的等式 (6)。所有分割合在一起还排除同位置的质量更换，因为位置相同且质量不同的两个点可由这种计数分开。非原子部分的所有谱投影均保持不变，因 (3) 后的差酉交换。没有用一般算子的点态积分核。

## 有界带与可迭代性

若 $\xi$ 支在 $\delta\le l\le R$，输入 $u$ 支在 $r\le b\le s<\infty$，则
$$
 \begin{aligned}
       A^+(\xi)u&\text{ 支在 }r+\delta\le b\le s+R,\\
       A^-(\xi)u&\text{ 支在 }r-R\le b\le s-\delta .
 \end{aligned}                                                      \tag{7}
$$
可直接由 (5) 对 $e^{itb}$ 的谱加法得到。具体在 $e^{itb} A^\pm(\xi)u=A^\pm(e^{itb}\xi)e^{itb}u$ 两端以 $t$ 的 Schwartz 核积分。在右边先把两输入的 $b$ 谱各以窄带分段，段内相位以中心值替代，图范数误差受段宽乘 $|t|$ 及输入范数控制，仍可积。逐对中心频率在相应和或差区间内，故 Fourier 变换支在区间外的核消去该输出。取极限即得。对 $L_I$ 同理。因此在有界带向量上可迭代任意有限次这样的生成消灭。

若 $b\xi\in\mathcal X$，则 $W_\xi$ 在 $\operatorname{Dom}b$ 上本质自伴。事实上 (1) 给 $i[b,W_\xi]=W_{i b\xi}$ 在 $\operatorname{Dom} b$ 上的型等式。取 $R_\epsilon=(1+\epsilon b)^{-1}$，则预解交换子
$$
       [R_\epsilon,W_\xi]
                       =-\epsilon R_\epsilon[b,W_\xi]R_\epsilon
$$
自 $\operatorname{Dom}b$ 延拓为范数 $O_\xi(\sqrt\epsilon)$ 的有界算子，由 (1) 可知。若 $W_\xi^*z=\pm iz$，把预解式在对称域上配对，得 $\|(W_\xi\mp i)R_\epsilon z\|\le C_\xi\sqrt\epsilon\|z\|$，故 $z=0$。有定义的 (2) 中自伴延拓于此条件下即为闭包。没有证明相反两楔的场对于相同 $\xi$ 的延拓必定相同。

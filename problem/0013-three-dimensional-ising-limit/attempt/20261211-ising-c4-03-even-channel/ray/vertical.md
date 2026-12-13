# 一份小差下的参数竖线与局部零阶项

ising-max-03，Lacia。采用[反向支撑 (2)–(4)](reverse.md)的模型、版本与候选前提，另用 t16w [图传递 (1)、(4)–(5)][transfer]的两条上盖和[两字符 (4)](subtract.md)。这里只假设 $\Delta^-_{X_i}(s_i)/b_i\to0$，正参数 $s_i$ 留在紧段。仍有 $P(X_i)\le K\sqrt{b_i}$，$b_i>0$。**不假设** $\Delta^+_{X_i}(s_i)/b_i\to0$。取[相对比较 (3)](relative.md)及[双差下盖 (3)](lower.md) 的强极限 $J_*,Z_*$，后二者的构造没有用两差的小量。

## 整条竖线

写 $H_i=M_i^2,\ \mathcal V_i=\operatorname{Dom}M_i$，在本页令 $a_i=a_{X_i}(1)$ 为单份剪切的预解值，等于 02 记号的两倍。定义
$$
 \begin{aligned}
    D_i(p)&=\frac{C_{p,i}-a_i e^{-p\Lambda_i}\zeta_i}{\sqrt{b_i}},\\
    T_i(p)&=\frac{ J_{t,i}[p/(M^2+p^2)]-a_i e^{-p\Lambda_i}\zeta_i}
                    {\sqrt{b_i}}
             = D_i(p)-\frac12 J_i\frac{p}{M^2+p^2},
                   \qquad J_i=\frac{J_{\ell,X_i}}{\sqrt{b_i}} .
 \end{aligned}
$$
$J_{t,i}$ 未除迹幅。沿子列或同一自由超滤子，$T_i(p)$ 在右半面有弱极限 $T(p)$，允许固定阶导数。在每条固定竖线有
$$
 \boxed{\quad \sup_i\|T_i(d+iy)\|\le C_d(1+|y|),\qquad
       \lim_{|y|\to\infty}\frac{\|T(d+iy)\|}{|y|}=0
                            \quad(d>0).\quad}                       \tag{1}
$$
小量是先取极限再上竖线，不断言算子范数的同样小量。

为证，固定 $0<s<d$。t16w 图传递及本端包络给 $\|D_i(s)\|_{\mathcal V_i}\le C_s$。令 $S_i=(H_i+s^2)D_i(s)/s$ 在 $\mathcal V_i^*$ 上取弱极限 $S$，即先读 $(1+H_i)^{-1/2}S_i$ 在物理强副本上的弱极限。因
$$
       D_i(p)=p(H_i+p^2)^{-1}e^{-(p-s)\Lambda_i}S_i ,
             \qquad \Re p>s ,
$$
得到
$$
                D(p)=p(H+p^2)^{-1}e^{-(p-s)\Lambda}S .             \tag{2}
$$
说明传图。先取实 $p>s$，对普通强测试 $u_i\to u$，$v_i=(H_i+p^2)^{-1}u_i$ 连同 $H_i v_i$ 强收敛。由[变动共同带首节](../layer/transfer.md) 长度演算强传，且对 $f=e^{-(p-s)\lambda}$，
$$
      \|M_i f(\Lambda_i)v_i\|^2
          =\Re\langle H_i v_i,f(\Lambda_i)^2 v_i\rangle
                                      +\|f'(\Lambda_i)v_i\|^2 .
$$
零长度按 02 无原子候选去掉。故右侧范数传至目标值，用紧质量测试和范数相等得到 $f(\Lambda_i)v_i$ 强传一次图。这给 (2) 的实参数配对。复参数及导数由 t16w 图传递的局部一致上盖及全纯唯一性得到。可在可数个 $s\downarrow0$ 上预先同时取极限，重叠处一致。

对 $p=d+iy$，$R=(H+\bar p^2)^{-1}$，谱演算给 $\|R\|\le C_d/(1+|y|),\ \|MR\|\le C_d$。故 $e^{-(\bar p-s)\Lambda}R$ 从普通空间到一次图范数至多 $C_{d,s}$，因指数乘子的一阶导数只需乘普通的 $O_d((1+|y|)^{-1})$ 范数。原列同界。取伴随即给 $D_i(p)/p$ 普通范数有界。而目标的 $S$ 在 $\mathcal V^*$ 可用普通向量逼近，对普通向量用 $\|R\|=O_d(1/|y|)$。因此 $D(p)/p\to0$。迹窗的极限是 $J_*[p/(M^2+p^2)]$，当 $|y|\ge 1+d$，其范数至多 $C_d(1+|y|)^{1/2+\delta}$，由相对比较 (3) 在 $M\le2|y|$ 用分式一致有界，在其余部分用 $C_d |y|/M^2$，原列亦同。$\delta<1/2$，给出 (1)。

## 测试窗及局部性

在 $r\ge0$ 取闭半轴光滑紧窗 $g$，定义
$$
         T_i[g]=
          \frac{\gamma J_{t,i}\mathcal C g-a_i g(\Lambda_i)\zeta_i}
               {\sqrt{b_i}},\qquad \gamma=\sqrt{\pi/2}.
$$
对 $e^{dr}g(r)$ 取任意光滑紧延拓，沿 $\Re p=d$ 作 Fourier 反演。由 (1) 积分，$T_i[g]$ 弱趋 $T[g]$，在每个固定支撑段上有固定有限阶的分布上盖。可只取全实轴上的光滑紧窗再限制到非负半轴，此时不需要选择延拓。对 $g=e^{-pr}$ 也有 $T[g]=T(p)$，先以 $0<d<\Re p$ 作平滑负端延拓，用 (1) 和 $e^{dr}g$ 的 Schwartz 尾逼近。所有弱收敛可与任意普通强测试列配对。

若 $g$ 支在 $[0,r]$，则在 $\Lambda>r$ 有
$$
                        T[g]=Z_*\int_0^\infty g .                   \tag{3}
$$
原列在该带上就有等式，用 02 正长度 (1) 的余弦平台和 $\gamma(\mathcal C g)(0)=\int g$。若 $g$ 在零端无偶延拓，可先在零端删宽 $\epsilon$ 的片，对每个固定 $i$ 以变差及一次范数取极限，删片质量窗上盖 $C\min(\epsilon,1/M)$。取强测试和正门槛投影传递给 (3)。

若 $h$ 内紧支在 $(r,\infty)$，由[反向支撑 (2)–(4)](reverse.md)中**负字符**的结论，$\gamma J_{w,i}\mathcal S h$ 在 $\Lambda_i\le r$ 的范数是 $o(\sqrt{b_i})$。用该稿 (4) 的测试移一次 $\mathcal J_i$，故
$$
                       \mathbf1_{\Lambda<r} T[h']=0.                \tag{4}
$$
减去的 $\zeta_i$ 项在原列该带恒零。这里只用了小的正弦差。

取消 (4) 的积分零限制。取 $\psi\in C_c^\infty(1,2)$，$\int\psi=1$，$\psi_L(r)=\psi(r/L)/L$，$L\ge2$。有
$$
                 \sup_i\|T_i[\psi_L]\|\le C L^{-1/2+\delta}.        \tag{5}
$$
确实按质量尺度 $1/L$ 换成单位，单条未除迹幅的两项都乘 $L^{-1/2}$。先用换算后中心的剪切预解值取代 $a_i$，按 t16w 图传递及 (1) 的竖线上盖证明，未除迹幅的普通窗差至多为该中心 $P$ 的常数倍。这里 (1) 的迹项直接用 02 的逐质量包络，$M\asymp u$ 费用至多 $C\sqrt u\langle u\rangle_\delta P$，无需新中心也满足记录条件。该 $P$ 及 $|a_{X_i}(1/L)-a_i|$ 都至多 $C L^\delta P(X_i)$，由[两项扣除 (2) 前](profile.md)。故换回即得 (5)。从任一外窗减其积分乘 $\psi_L$，用 (4) 后送 $L\to\infty$，得
$$
                   \mathbf1_{\Lambda<r} T[g]=0
                                \quad(g\in C_c^\infty(r,\infty)).
                                                                    \tag{6}
$$

## 竖线小量去掉所有正阶导数

在任一正紧长度带 $I$，定义
$$
           A[g]=\mathbf1_I(\Lambda)
                    \left(T[g]- Z_*\int_0^\Lambda g(r)\,dr\right) .
$$
由 (3)、(6)，若 $g$ 在某一开区间为零，$A[g]$ 在该区间的长度投影为零。故它是局部的，且无限长的窗可先截到 $I$ 稍大的邻域。取稍大的固定内紧带，设在那里分布阶为 $k$，即范数由 $C^k$ 范数控制。存在支持在 $I$ 内的普通向量 $A_j$ 使
$$
              A[g]=\sum_{j=0}^k g^{(j)}(\Lambda) A_j .              \tag{7}
$$
具体将 $1,r,\ldots,r^k$ 乘共同平台，由这些测试像按三角式解出 $A_j$。在宽 $h$ 小段上以中心 Taylor 多项式代替一般输入，余项乘稍大段截断后 $C^k$ 范数 $O_g(h)$。局部性使小段误差范数至多 $C_g h$，平方和趋零。多项式各导数在小段内逼近对应导数，故得 (7)。整个过程只用正交长度投影，未假设导数对应的向量有角图。

代 $g=e^{-pr}$，按上面的长端逼近，得
$$
   \mathbf1_I(\Lambda)
      \left(T(p)-\frac{1-e^{-p\Lambda}}p Z_*\right)
                          =e^{-p\Lambda}\sum_{j=0}^k(-p)^j A_j .
$$
沿任意固定竖线左端是 $o(|p|)$，右端的虚相位酉，实指数在 $I$ 有正下盖。故 $j\ge1$ 的 $A_j$ 全为零。各带相容，记剩余局部向量为 $A$。结论为
$$
       \boxed{\quad
                T(p)=\frac{1-e^{-p\Lambda}}p Z_*+e^{-p\Lambda} A
                           \quad(\Re p>0,\ \Lambda>0).
       \quad}                                                       \tag{8}
$$

[transfer]: ../../20261211-conformal-locality/ray/transfer.md

## 单独一份正弦差的量级

仍以[双差下盖 (1)–(2)](lower.md) 的同一测度范围和参数范围，有
$$
 \boxed{\begin{aligned}
       P(X)\le K\sqrt{b(X)},\quad p\in I
              &\ \Longrightarrow\
                    c_{I,K}b(X)\le\Delta^-_X(p)\le C_{I,K} b(X),\\
         0<\int b\,dm<\infty
              &\ \Longrightarrow\
                 c\int b\,dm\le\int\Delta^-_X(p)dm
                              \le C\int b\,dm\qquad(p>0) .
 \end{aligned}}                                                     \tag{9}
$$
第二行要求伸缩不变，未要求回归端点平衡。确实在前述反设列，固定 $p>\sup_i s_i$。如双差下盖稿 (6) 前，在 $\mathcal D_{p,i}=\Lambda_i^2-\partial_p^2$ 的括号内删掉 $e^{-p\Lambda_i}(-a_i\zeta_i+W_i)$。除以 $\sqrt{b_i}$ 后，余下的正字符为
$$
         \frac{F(p\Lambda_i)}p\frac{Z_{X_i}}{\sqrt{b_i}}-T_i(p),
           \qquad F(x)=1-(1+x)e^{-x}.
$$
由 (8) 其在每个正紧长度带上连同前两阶导数弱趋 $-e^{-p\Lambda}(\Lambda Z_*+A)$。负字符按反向支撑稿 (2) 的负号行强趋零。于是作用 $\mathcal D_{p,i}$ 后仍然弱趋零，因长度投影和带上有界的 $\Lambda_i^2$ 对强测试传递。换轴侧已知有强极限，故目标中得到双差下盖稿 (6) 的整份等式。该稿 (7)–(8) 在目标上重证能量的步骤可直接使用，不必假设本页弱极限继承图范数。所得严格正积分矛盾排除反设。其余选集和上盖同该稿。

特别对本端 [Green 公式 (2)](green.md) 的回归测度，
$$
    -\int\Re\left\langle W,\frac{1-e^{-\Lambda}}{\Lambda^2}
                               \mathscr R(1)\nu(1)Z\right\rangle_X dm
                             \asymp \int b\,dm .
$$
这是有方向的严格下盖。尚无独立的反向符号，也未由此完成 C。

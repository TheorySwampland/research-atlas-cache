# 横向原子的删除算子紧性

接[单频消去 (1)–(7)](erasure.md)，固定一条实际切线、同一候选输入及其适用扇区。$A$ 是右楔 $\mathcal M$ 或对楔 $\mathcal M'$ 的有界元，$F$ 是有界开区间，$R_F=\mathbf1_{\{b p(F)=0\}}$。固定紧集 $K\subset F$。光向动量为 $b$，法向为 $a$，横向为 $k$，$2ab=k^2+M^2$。用横向位置算子 $Y=i\partial_k$。对函数 $h$，写
$$
               L_h=\sum_{y:l_y>0} h(y)l_y,\qquad
               L_{h,\chi}=\sum_{y:l_y>0}h(y)l_y\chi(l_y),
                     \qquad l_y=b p(\{y\}).
$$
以下 $L_h$ 只计原子，$H_h=b p(h)$ 计入整份能量。所有位置测试在未指定处补零。

## 结论

若 $A$ 对时空平移范数连续，且 $\psi\in\operatorname{Dom}((1+b)(1+k^2)^{1/2})$，则
$$
  \boxed{\qquad h\longmapsto R_F A L_h\psi
                     \text{ 是 }L^2(K,dy)\longrightarrow\mathcal H
                                \text{ 的紧算子} .\qquad}           \tag{1}
$$
另一版本不要求 $A$ 或 $\psi$ 有任何正则性。设 $\psi$ 的谱支撑在 $F$ 内恰有一枚原子的事件上，$y_F$ 是该原子的位置。则
$$
  \boxed{\quad h\longmapsto R_F A h(y_F)\psi
                      \text{ 是 }L^\infty(F)\longrightarrow\mathcal H
                                \text{ 的紧算子} .\quad}           \tag{2}
$$
更确切地，$h_i$ 有界且弱星趋零时，(2) 的像在范数中趋零。$F$ 内可另有漫散质量。同期 07 的[逐格同点收缩 (1)](../../20261211-ising-c4-07-radial-comparison/chart/pinch.md)由标记表示得到无二次对角余项。下文用全部横频共享的一枚乘子，得到任意有界弱星零调制的消去，允许不作细格平均。$R_F$ 的定义比仅删去 $F$ 内原子更强。

## 一次读出全部横频

在 $b>0$ 上把共同谱写为 $(b,Y,\omega)$，其中 $\omega$ 为内部位置概率 $\rho$ 的谱参数，实际位置为 $Y+x$，$x$ 按 $\rho$ 分布。允许重数。记 $\|\psi\|_{(1)}=\|(1+b)(1+k^2)^{1/2}\psi\|$。则
$$
 \|L_{h,\chi}\psi\|+\|\sqrt{H_{|h|^2}}\,\psi\|
                    \le C(1+\|\chi\|_\infty)\|h\|_2\|\psi\|_{(1)} . \tag{3}
$$
首项平方由 $\|\chi\|_\infty^2 b^2 p(|h|^2)$ 的期望上盖。对每个 $b,\omega$ 先取 $\|\psi(b,Y,\omega)\|$ 关于 $Y$ 的上确界，再用 $\int p(|h|^2)dY=\|h\|_2^2$，最后用一维 Sobolev 不等式。次项同理。这个证明也允许在首项的求和中保留任意可测的原子子集。在一份固定 $\psi$ 上，若被保留的子集只依赖 $b,\omega$，且其总权逐点趋零，则 (3) 首项的算子范数趋零。事实上用 Cauchy 在首项的平方上盖中多保留一次总权即可。

令
$$
       D_0=1+a+k^2,\qquad T=(1+k^2)D_0^{-1}.
$$
取 $\chi\in C_c((0,\infty))$，令 $\phi\in C([0,1])$ 满足
$$
        \phi\left(\frac{2l}{1+2l}\right)=\chi(l)
               \quad(l>0),\qquad\phi(0)=\phi(1)=0 .
$$
若 $h_j$ 在 $L^2(K)$ 弱趋零，则
$$
          \|\phi(T)L_{h_j}\psi-L_{h_j,\chi}\psi\|\longrightarrow0 ,
          \qquad
          \|\mathbf1_{|k|\le R} L_{h_j}\psi\|\longrightarrow0
                       \quad(R<\infty).                             \tag{4}
$$
本式只需 $\|\psi\|_{(1)}<\infty$。有限次额外的 $b$ 正幂权可在 $\psi$ 上支付。

证明。按[分位数标记](../../20261211-ising-c4-07-radial-comparison/chart/odd.md#高频选择单点质量)将原子无重复地列出，先保留有限份，误差由 (3) 末句控制。固定一份标记，内位置为 $x$，可在其成功集上将 $x$ 写成某一分位数光滑平均算子 $J$ 的值。把 $l=b\rho(\{x\})$ 及成功集指示函数吸收入输入，记得到的外横频波为 $w(b,k_0)$，取值于内部 Hilbert 空间。由于 $l\le b$ 且乘子与 $k_0$ 对易，有
$$
              \int \|w(\cdot,k_0)\|_{L^2(db/b;\mathcal K)}\,dk_0
                                  \le C\|\psi\|_{(1)} .
$$
该原子一项的横频波是
$$
       \int \widehat h_j(k-k_0)\ e^{i(k-k_0)J}w(b,k_0)\,
                                         \frac{dk_0}{2\pi} .
$$
可从光滑 $h$ 先证，再按 (3) 及此积分的 Minkowski 上盖传到 $L^2$。

对固定 $k_0$ 令 $q=k-k_0$。把 $\phi(T)$ 在 $k=q+k_0$ 所得算子记为 $\phi(T_{q+k_0})$。由 02 的[强预解极限 (2)–(3)](../../20261211-ising-c4-02-entropy/review/rank.md)，
$$
   \big\|(\phi(T_{q+k_0})e^{iqJ}-e^{iqJ}\chi(l))w(\cdot,k_0)\big\|
                       \longrightarrow0\qquad(|q|\to\infty).
$$
确实固定 $b>0$ 后，$a/(1+k^2)$ 在这份共轭下的预解极限是 $1/(2l)$ 对应的预解，因为 $k/q\to1$。函数演算后可按 $b$ 支配收敛。上式范数一致被 $2\|\chi\|_\infty\|w(\cdot,k_0)\|$ 控制。将此误差乘 $\widehat h_j(q)$，先在 $q$ 上取二次范数。对固定紧段，$\widehat h_j(q)$ 逐点趋零并一致有界，因 $K$ 有限测度。段外用 $\|\widehat h_j\|_2\le C$ 和上述高频极限。最后对 $k_0$ 用 Minkowski 和支配收敛，得 (4) 首式。次式只保留 $|q+k_0|\le R$ 即可。

## 穿过平滑算子

以下 $C$ 可为平移范数光滑的有界算子，或为固定的
$$
            C_\epsilon=\rho_0(H_g/\epsilon),\qquad
                 \rho_0\in C_c^\infty,\quad g\in C_c^\infty ,
$$
$g$ 实。第二种情形只在 $b$ 的有界带使用。对有界向量列 $w_j$，若 $\|\mathbf1_{|k|\le R}w_j\|\to0$ 对每个 $R$ 成立，则
$$
           \|[\phi(T),C]w_j\|\longrightarrow0,\qquad
           \|\mathbf1_{|k|\le R} C w_j\|\longrightarrow0 .          \tag{5}
$$
第二种 $C$ 还需 $w_j$ 的 $b$ 尾一致可忽略。证明时先在所需带上工作。$[k,C]$ 有界，故次式由两段有距的 $k$ 谱间估计得到，也可先按横向平移作紧频卷积，逼近后转移支在固定紧带。对 $C_\epsilon$，横移只更换 $g$ 的自变量，在 $b$ 有界带利用 $\rho_0$ 的 Fourier 展开即可。

为证首式，用下列型估计。任一种 $C$ 均满足
$$
       |\langle u,[a,C]v\rangle|
            \le C_0\big(\|u\|\|D_0^{1/2}v\|
                          +\|D_0^{1/2}u\|\|v\|\big).
$$
对 $w_j$ 先切到 $|k|\ge R$，将 $C_\epsilon$ 按横向平移作宽 $L$ 的紧转移光滑卷积 $C_{\epsilon,L}$，固定 $L$ 后 $R\to\infty$，再送 $L\to\infty$。卷积仍有上述法向型界，因平移与 $a,D_0$ 对易。$C_\epsilon$ 的型界由[单频稿 (4)](erasure.md#频率读出原子权)中酉共轭二次型展开及 $\rho_0$ 的 Fourier 积分得到。将输入横频分成 $[r,r+1)$，$|r|\ge R-1$，每段输出限于宽 $2L+1$ 的扩大段。在这两段分别可将 $T$ 换成
$$
                  T_r=(1+r^2)(1+r^2+a)^{-1}
$$
而误差算子范数至多 $C_L/(1+|r|)$，由标量函数直接比较。两边一同换成 $T_r$ 后，预解差的两端各有 $(1+r^2+a)^{-1}$，按上面的型界得交换子块范数 $O_L((1+|r|)^{-1})$。这里两端横频已在扩大段，所以 $D_0$ 与 $1+r^2+a$ 可比。输出扩大段重数只依赖 $L$，对所有输入段平方求和即可。多项式及统一逼近给 $\phi(T)$ 的 (5)。这个频带论证也适用于第一类 $C$，可以完全避免在全空间使用未带权的型交换子。

## 相反的两个时间

先令 $A\in\mathcal M,\ B\in\mathcal M'$ 均平移光滑。设 $h_j$ 弱趋零，先逐个取有界函数，或按 (3) 逼近。另取实光滑紧支 $0\le r\le1$ 支在 $F$，$V=e^{itH_r}$，固定 $t\ge0$。取 $g$ 支在 $F$，$0\le g\le1$，在 $K\cup\operatorname{supp}r$ 上恒一，$\rho_0(0)=1$。在[单频稿 (5)](erasure.md)中用 $L_{h_j}$，仍可左乘 $C_\epsilon$。需要的两个误差为
$$
 \begin{aligned}
    \|C_\epsilon(V^*-1) B V L_{h_j} A\Omega\|&\le C_t\epsilon\|h_j\|_2,\\
    \|C_\epsilon L_{h_j} B V A\Omega\|&\le C_t\sqrt\epsilon\,\|h_j\|_2 .
 \end{aligned}
$$
第一式由 (3) 与 $H_r\le H_g$。第二式用 $|L_{h_j}|^2\le H_g H_{|h_j|^2}$，再用 (3) 于固定向量 $B V A\Omega$，它在 $\|\cdot\|_{(1)}$ 的域内。事实上 $A,B$ 平移光滑，$V$ 与 $b$ 交换且 $[k,V]$ 在 $b$ 有界带的上盖至多 $C b$，故在上述真空波上保有需要的全部图权。

左乘 $\phi(T)$，按 (4)–(5) 依次穿过 $C_\epsilon$ 和 $A,B$。如[单频稿 (6)](erasure.md)，对 $V$ 只用它与 $L_{h_j}$ 对易，将 $V$ 放回固定输入，无需把 $\phi(T)$ 移过 $V$。所用序列的 $b$ 尾在 (3) 中多付一次 $b$ 即可。最后乘 $R_F$，先 $j\to\infty$ 再 $\epsilon\downarrow0$，得
$$
      R_F\big(A L_{h_j,\chi}e^{-itH_r}B\Omega+
                       B L_{h_j,\chi}e^{itH_r}A\Omega\big)=o(1).
                                                                    \tag{6}
$$

## 从局部位移到标签相位

在 $K$ 上取宽度不超过 $\delta$ 的有限 Borel 分格 $J$。每格选实光滑 $r_J$，在该格恒一，在该格的 $\delta$ 邻域外为零，取值在 $[0,1]$，支在 $F$。在 (6) 分别用 $h_j\mathbf1_J$ 和 $r_J$，把全部格相加，再把被标记原子上的 $H_{r_J}$ 换成 $l_y$。此处需要对 $j$ 一致的误差，不能直接以 $\|h_j\|_\infty$ 作上界。逐个原子有
$$
        0\le H_{r_J}-l_y\le
              b\,\rho\big(\{x':0<|x'-x|\le 3\delta\}\big),
                    \qquad y=Y+x\in J .
$$
右端只依赖内部参数与 $b$，逐原子趋零。故相位差可由二与上式右端乘 $t$ 的较小值控制。用 (3) 的证明，把该差的平方按 $\rho$ 在各原子上取加权和，逐 $b,\omega$ 趋零，以四支配。再乘 $(1+b)^2\sup_Y\|\psi(b,Y,\omega)\|^2$ 积分，$\psi=A\Omega,B\Omega$ 时均可积。由 $\|h_j\|_2$ 一致有界，得所需的一致误差。因此 (6) 给出单频稿 (7) 的相位式，依独立的 $t$ 与零时间在标记 $\chi$ 上作相减、除去正弦，得
$$
                     R_F A L_{h_j,\chi}B\Omega=o(1).
$$
用 (3) 末句令 $\chi$ 一致有界地趋于一。$B\Omega$ 的 $\|\cdot\|_{(1)}$ 图稠密性如单频稿所述。对 $A$ 在算子范数中作平移光滑逼近即可，必要时先把楔微移入自身。由 Hilbert 空间的弱零列判据证 (1)。交换两侧的证明相同。

## 弱星调制

若 $h_j$ 在 $L^\infty(F)$ 有界且弱星趋零，则对每个 $K\Subset F$，$h_j\mathbf1_K$ 在 $L^2(K)$ 弱趋零。因此 (1) 适用。先在 $B\Omega$ 上用[单频稿末节](erasure.md#算子范围)的有限差分估计，它对任意上确界有界的横调制一致，故 $A$ 只须有界。$K$ 递增穷尽 $F$ 时，误差可由 $\sup_j\|h_j\|_\infty$ 及 $b p(F\setminus K)$ 作用在 $B\Omega$ 上的范数控制。再用 $b$ 图稠密性，即得全部 $\psi\in\operatorname{Dom}b$ 上 $R_F A L_{h_j}\psi\to0$。在唯一原子的事件上先限制 $b$ 有界、$l_{y_F}$ 离零再除以它，最后解除截断即得 (2) 所述的强收敛。$L^\infty(F)$ 的单位球在弱星拓扑紧且可度量，故像相对紧。

# 高频调制后不能删去一枚横向原子

固定一条实际磁切线，记 $\mathcal M$ 为右楔代数，$\mathcal M'$ 为对楔。采用[支撑代数](algebra.md)、07 的[原子向内性 (1)](../../20261211-ising-c4-07-radial-comparison/global/sparse.md)、[奇次荷 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/chart/odd.md)及 02 的[分位数型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/rank.md)的候选前提。若输入仅掌握翻号偶标准表示，结论相应限制于该表示。不需单原子层消失，不用任何原子计数的奇偶作用，也不要求光向能量纯原子。

令 $H_g=b p(g)$，$p$ 为加回质心的横向位置概率。对于谱点的各原子，记 $l_y=b p(\{y\})$，在真空上均为零。对有界开区间 $F$ 写
$$
      R_F=\mathbf1_{\{H_{\mathbf1_F}=0\}},\qquad
      L_f(q)=\sum_{y:l_y>0}e^{iqy} f(y) l_y .
$$
故 $R_F$ 要求 $F$ 内连漫散质量也没有。$A$ 暂取在 $\mathcal M$ 或 $\mathcal M'$ 中，且对两种平移 $a,b$ 均范数光滑。只需一阶交换子有界及下文的图配对。

## 结论

对有界 Borel 函数 $f$ 支在 $F$，每个 $\psi\in\operatorname{Dom}b$，
$$
               \boxed{\quad
                    \|R_F A L_f(q)\psi\|\longrightarrow0
                                         \qquad(|q|\to\infty).
                       \quad}                                      \tag{1}
$$
特别地，若 $\psi$ 支在 $F$ 内恰有一枚原子的谱事件上，记该原子位置为 $y_F$，则无需 $\psi$ 的任何图域前提，
$$
                  \|R_F A e^{iq y_F}\psi\|\longrightarrow0 .         \tag{2}
$$
这里 $F$ 以外的原子个数、位置及能量任意，$F$ 中还允许有非原子质量。只要采用全网的原子向内性，上述两条对同一侧全部有界算子也成立，证明见末节。$q$ 不作平均。

## 频率读出原子权

对 $\chi\in C_c((0,\infty))$，定义
$$
 L_{f,\chi}(q)=\sum_y e^{iqy} f(y) l_y\chi(l_y),\qquad
          \varphi(s)=\chi(1/(2s)),\quad \varphi(0)=0 .
$$
则对任一固定 $\psi\in\operatorname{Dom}b$，
$$
         \|\varphi(a/q^2)L_f(q)\psi-L_{f,\chi}(q)\psi\|\to0 .       \tag{3}
$$
这是[奇次荷稿 (3)](../../20261211-ising-c4-07-radial-comparison/chart/odd.md#高频选择单点质量)的连续函数版本。以一份内部分位窗标记一枚原子，内位置为 $x$，谱权为 $w$。两频率的共轭在该标记成功集上的预解极限，把 $a/q^2$ 换成 $(1+1/w-1)/(2b)=1/(2l_y)$，其中 $y=Y+x$。先用预解多项式再一致逼近可取任意 $\varphi\in C_0([0,\infty))$。可数标记按第一次成功编号，截在有限份标记，余项由剩余 $l_y$ 的总和作用在 $\psi$ 上的范数支付，因 $\sum l_y\le b$，一致于 $q$。故有 (3)。

对平移光滑 $A$ 有 $\|[\varphi(a/q^2),A]\|\to0$，先对 $(1+a/q^2)^{-1}$ 用预解式，再用一致逼近。对固定 $g$ 非负光滑紧支，$\epsilon>0$，$\rho\in C_c^\infty(\mathbb R)$，还用到
$$
       [\varphi(a/q^2),\rho(H_g/\epsilon)]\longrightarrow0
                 \quad\text{在每个 }b\le C\text{ 带的算子范数中}.   \tag{4}
$$
确实按[零面磁点稿的型界](../shellflux/point.md#剖面保持的域)，
$$
  \left|\|\sqrt a\,e^{itH_g}\xi\|-\|\sqrt a\,\xi\|\right|
                        \le |t|\sqrt{C/2}\,\|g'\|_\infty\|\xi\|
                   \qquad(b\le C).
$$
将二次型作差，夹上 $(1+a/q^2)^{-1/2}$ 后除以 $q^2$，所得范数为 $O_{C,t,g}(|q|^{-1})$。预解式相减可把同一上盖传给两个预解的差。多项式逼近、$\rho$ 的 Fourier 积分即得 (4)。对于 $A L_f(q)\psi$ 及下文使用的同型族，(4) 的带限制可解除到逐向量误差。先取 $\psi\in\operatorname{Dom} b^2$，则 $\|b A L_f(q)\psi\|$ 一致有界，$e^{itH_h}$ 与 $b$ 对易。最后按 $\operatorname{Dom}b$ 逼近。没有把 (4) 用于不连续的 $R_F$。

## 对楔的两个符号

取 $A\in\mathcal M,\ B\in\mathcal M'$，两者先都平移光滑。先设 $f$ 支在一枚紧集 $K\subset F$，取非负 Borel $h\le1$ 亦支在 $K$。对 $t\ge0$ 令 $V=e^{itH_h}$。先用 $L=L_{\widetilde f}(0)$，$\widetilde f$ 非负，支在 $K$。由 $e^{is L}$ 在 $s\ge0$ 向内，
$$
              A V^* e^{-isL} B\Omega
                       =V^* e^{-isL} B V e^{isL} A\Omega .
$$
事实上把等式两边左乘 $V e^{isL}$，即共轭后的右楔算子与 $B$ 对易。在 $s=0$ 取右导数，利用上盖 $L\le\|\widetilde f\|_\infty b$ 和 $B$ 保持 $b$ 图，再线性组合，得到对 $L=L_f(q)$，
$$
        A V^* L B\Omega+V^* B V L A\Omega
                                   = V^* L B V A\Omega .           \tag{5}
$$
有意让 $V$ 用整份横能量，$L$ 只调制原子。

取 $0\le g\le1$ 光滑紧支于 $F$，在 $K$ 恒一。令 $C_\epsilon=\rho(H_g/\epsilon)$，$\rho(0)=1$，$\rho$ 实光滑紧支。因 $H_h\le H_g$ 且 $|L|\le\|f\|_\infty H_g$，有
$$
        \|C_\epsilon(V^*-1)\|\le C_t\epsilon,\qquad
        \|C_\epsilon L\|\le C_f\epsilon .
$$
在 (5) 左乘 $C_\epsilon$，故
$$
   \|C_\epsilon (A V^* L_f(q)B\Omega+B V L_f(q) A\Omega)\|
                                             \le C_{A,B,t,f}\epsilon .
$$
再左乘 $\varphi(a/q^2)$。先在固定 $\epsilon$ 用 (4) 移过 $C_\epsilon$，再移过 $A$ 或 $B$，借 $V$ 与 $L_f(q)$ 对易，把 $V^*$ 或 $V$ 留在输入波上，用 (3) 作用在固定输入 $V^*B\Omega,V A\Omega$。最后左乘 $R_F$，因 $R_F C_\epsilon=R_F$，令 $|q|\to\infty$ 后送 $\epsilon\downarrow0$，得到
$$
 \boxed{\quad
   \left\|R_F\big(A L_{f,\chi}(q)e^{-itH_h}B\Omega+
                     B L_{f,\chi}(q)e^{itH_h}A\Omega\big)\right\|
                         \longrightarrow0 .
 \quad}                                                             \tag{6}
$$
若先将 $C_\epsilon$ 换成 $R_F$ 再传递频率窗，缺少相应的算子范数对易估计。

## 只移动被标记的一点

选定 $t\ge0$。将 $K$ 分成有限个越来越细的 Borel 小格 $J$，在 (6) 分别取 $f\mathbf1_J$ 和 $h=\mathbf1_J$，对格求和。每个固定分割都是有限和，可先令 $|q|\to\infty$。另一方面，对每个出现的原子 $y$，其所在格的整份动量 $H_{\mathbf1_J}$ 逐点趋于 $l_y$，取嵌套分割即可。把每个相位换成 $e^{\pm it l_y}$ 的误差对 $q$ 一致趋零。确实将和中所有项取绝对值，逐谱点由 $2\|f\|_\infty\|\chi\|_\infty\sum l_y\le Cb$ 支配，作用在 $A\Omega,B\Omega$ 上均可过范数极限。故
$$
      R_F\big(A L_{f,e^{-it l}\chi}(q) B\Omega+
                   B L_{f,e^{it l}\chi}(q) A\Omega\big)=o(1).
                                                                    \tag{7}
$$
同式取 $t=0$，将 $\chi(l)$ 换为 $e^{it l}\chi(l)$。两式相减得到
$$
               R_F A L_{f,\sin(t l)\chi}(q)B\Omega=o(1).
$$
任取紧支于 $(0,\infty)$ 的连续标记，选 $t>0$ 小到正弦在其支撑严格为正，再作除法。故 $R_F A L_{f,\chi}(q) B\Omega=o(1)$ 对全部上述标记成立。以 $\chi$ 一致有界逼近一，再将 $K$ 递增到 $F$，误差仍由 $b$ 支配，且一致于 $q$。因而得到 (1) 于 $\psi=B\Omega$。

这些 $B\Omega$ 在 $\operatorname{Dom} b$ 图中稠密。先在更小平移楔中用循环性，再对任意固定小的时空光滑卷积，卷积从 Hilbert 空间有界到该图，最后用近似单位即可。故 (1) 对每份 $\psi$ 成立。对楔版本交换两侧并将位移符号同时反过来即可。在 (2) 中先限 $b$ 有界、$l_{y_F}$ 离零后将输入除以 $l_{y_F}$，再用普通范数解除两截断。

## 算子范围

对任意 $A\in\mathcal M$，取平移光滑的 $A_j\in\mathcal M$ 强趋于 $A$，$\|A_j\|\le\|A\|$。例如先向内小移再作平移卷积。置 $T=A-A_j$。固定 $B\in\mathcal M'$ 平移光滑，取非负 $\widetilde f$ 支在 $F$，$\|\widetilde f\|_\infty\le1$，$L=L_{\widetilde f}(0)$。对 $s>0$ 有精确式
$$
      R_F T (e^{-isL}-1) B\Omega
                       =R_F B(e^{isL}-1)T\Omega .
$$
这就是 (5) 前的未求导式取 $V=1$，左乘 $R_F$ 并减去零位移。只将左端作一阶 Taylor 近似，右端用酉性，得
$$
       \|R_F T L B\Omega\|
          \le s\|A\|\,\|b^2 B\Omega\|
                   + 2s^{-1}\|B\|\,\|T\Omega\| .
$$
将 $e^{iqy}f(y)$ 拆成四份非负函数的线性组合，故左侧换成 $\|R_F T L_f(q) B\Omega\|$ 时只需乘 $4\|f\|_\infty$。先固定 $s$ 送 $j\to\infty$，再送 $s\downarrow0$，所得误差对 $q$ 一致趋零。由已证的 (1) 应用于 $A_j$，得到任意 $A$ 的版本，先对 $B\Omega$，再用图稠密性完成。对楔同理。这一传递只用 $A_j\Omega\to A\Omega$ 和一致算子范数，不要求在调制波上直接有一致强收敛。
